---
title: Document Security
description: Encrypted .prisma containers (AES-256-GCM chunked with canonical AAD), Argon2id password protection, OS Keychain DEK wrapping, Ed25519 cryptographic signatures, SHA-256 integrity, RLS/OLS restricted export, audit logs, and local threat model limits.
sidebar:
  label: Document Security
---

Decode BI implements a local-first document security architecture shared across Inricate applications via `Libraries/Security/crates/inricate-security` (`secure_doc.rs`, `credentials.rs`, `archive.rs`, `policy.rs`) and `crates/bi-project` (`secure_container.rs`, `credentials.rs`, `export_policy.rs`). All cryptographic operations rely exclusively on audited RustCrypto crates—never custom primitives.

---

## 1. Encrypted `.prisma` Containers (`DOC-01`)

When you seal a project via **File > Document Security...** (`DocumentSecuritySheet` in macOS) or `bi_project::export_encrypted_prisma_archive`, Decode BI packages the project directory (excluding transient `journal/` and `staging/` folders) into a ZIP stream and wraps it inside an authenticated `EncryptedDocumentContainer`:

- **Cipher:** Chunked **AES-256-GCM** (`aes-gcm`) authenticated encryption.
- **Chunk sizing:** Default plaintext chunk size `DEFAULT_CHUNK_SIZE = 64 KiB` (`65,536` bytes), hard upper bound `MAX_CHUNK_SIZE = 4 MiB`, and strict stream ceiling `MAX_CHUNKS_PER_STREAM = 1,000,000,000` to guarantee zero nonce wrap.
- **Collision-free nonces:** Each document/seal generates a fresh 32-byte Data Encryption Key (`DEK`, held in `zeroize::Zeroizing`) and a random 12-byte `base_nonce`. Each chunk `i` derives a unique per-chunk nonce deterministically from `base_nonce` and `i`.
- **Canonical AAD binding:** Every chunk passes canonical Associated Authenticated Data (AAD) bound to `(format_version, document_id, manifest_sha256, chunk_index, is_final)`. Reordering, truncating, or transplanting chunks between documents fails AEAD authentication immediately.
- **File permissions:** Encrypted containers and temporary plaintext ZIP buffers during decryption are created atomically with `0600` POSIX permissions on Unix.

---

## 2. Passwords and Key Derivation (`DOC-02`)

Passwords never encrypt payload chunks directly; instead, they derive a Key-Encryption Key (KEK) that wraps the document's `DEK`:

- **KDF:** **Argon2id** (`argon2` crate) with a random 16-byte salt per document.
- **Production profile (`Argon2Profile::standard()`):**
  - Memory cost: `65,536 KiB` (**64 MiB**)
  - Time cost (iterations): `3` passes
  - Parallelism: `1` lane
- **Zero-re-encryption password rotation:** Changing a container password (`rotate_encrypted_prisma_password` / **Rotate Password** tab) unwraps the `DEK` with the old KEK and re-wraps it with the new Argon2id KEK without decrypting or re-encrypting the payload chunks.

---

## 3. OS Keychain Integration and Credential Hygiene (`DOC-02`, `P5-WP03`)

Source credentials (database passwords, API tokens) and optional container passphrases are kept strictly outside project files:

- **Invariant `credentials_embedded = false`:** `SecureManifest::canonical_bytes` with `require_share_safe = true` rejects any manifest that attempts to mark `credentials_embedded = true`.
- **OS Keychain (`OsKeychainStore` & `PrismaKeychain`):** On macOS, `Security.framework` stores secrets under `KEYCHAIN_SERVICE` (and `com.inricate.prisma.document` in the macOS shell) indexed by opaque account/reference identifiers.
- **DEK Keychain wrapping:** `wrap_encrypted_prisma_for_keychain` allows re-wrapping an encrypted `.prisma` container's `DEK` for local Keychain unlock without embedding the password in the file.
- **Verified revocation (`CredentialVault::revoke`):** Deleting a credential reads back from the Keychain to confirm absence; if the entry persists, revocation fails closed with `CredentialError::RevokeFailed`.

---

## 4. Ed25519 Cryptographic Signatures (`DOC-03`)

Decode BI supports multi-signer detached **Ed25519** (`ed25519-dalek`) signatures over the canonical `SecureManifest` bytes (`sign_encrypted_prisma_container`, `verify_encrypted_prisma_signatures`):

- **Multi-signer header:** Up to `MAX_SIGNERS = 64` independent signers (`signer_id`, `display_label`, `role`, `pubkey_hex`, `signed_at`, `signature_hex`). Verification (`SignatureReport`) reports per-signer validity and fails if any signature or manifest entry is altered.
- **Per-revision CAS signatures (`VER-04`):** Individual CAS revisions can also be signed in `history/signatures.json` via `sign_cas_revision` and verified via `verify_cas_revision_signatures`.

> **Mandatory Legal Distinction (`SignatureLegalStatus`):** Every signature carries the explicit type `SignatureLegalStatus::CryptographicOnlyNotLegallyQualified`. These Ed25519 signatures verify **technical byte integrity and possession of the signing key**; they are **NOT** legally qualified electronic signatures (such as eIDAS QES / Qualified Trust Service Provider signatures) and carry no external legal certification.

---

## 5. Integrity Verification and Archive Hardening

### Manifest Integrity (`SHA-256`)

- **Encrypted containers (`SecureManifest`):** Records `format_version`, `document_id`, `app_id`, `schema_version`, `created_at`, `self_contained`, `credentials_embedded = false`, and sorted `ManifestEntryDigest` items (`path`, `size_bytes`, `sha256_hex`) up to `MAX_MANIFEST_ENTRIES = 50,000` and `MAX_MANIFEST_JSON_BYTES = 16 MiB`.
- **Transactional v4 directories (`ProjectManifestV4`):** `manifest.json` records `generation`, optional `engine_commit`, and a `checksums` map (`relative_path -> sha256_hex`) verified on open.

### Hostile Archive Protections (`bi-project::container` & `inricate-security::archive`)

Before any byte is extracted from `.prisma` or `.prismat` archives, a central-directory pre-validation pass enforces:

| Guard | Limit / Rule |
|---|---|
| Path traversal & absolute paths | Rejects `..`, leading `/`, leading `\`, and non-normal path components |
| Symbolic links | Rejects any symlink in project directories or archives |
| Total uncompressed archive size | `MAX_ARCHIVE_BYTES = 8 GiB` |
| Single entry uncompressed size | `MAX_ENTRY_BYTES = 2 GiB` |
| Decompression ratio (ZIP bomb) | `MAX_COMPRESSION_RATIO = 100.0` |

---

## 6. Restricted Exports (RLS/OLS) and Audit Logs (`DOC-05`)

`bi_project::export_policy` enforces `ExportSecurityPolicy` on tabular exports (`filter_and_redact_table_export`) and PBIP/TMDL exports (`export_pbip_restricted`):

- **Object-Level Security (OLS):** `hidden_tables` blocks entire tables (denying export if targeted or omitting from restricted PBIP/TMDL metadata); `hidden_columns` strips restricted columns from headers, rows, and `.tmdl` files.
- **Row-Level Security (RLS):** `row_filters` filters exported rows so only rows matching `(column_name, allowed_value)` rules for `role_name` are emitted.
- **CLI usage:**
  ```bash
  prisma-cli export-pbip ./sales_demo --out ./restricted_pbip \
    --policy ./policy.json \
    --audit-log ./sales_demo/journal/export_audit.jsonl
  ```
- **Audit trail (`ExportAuditEntry`):** Every allowed or denied restricted export appends a JSON line to the audit log recording `timestamp`, `role_name`, `target`, `format`, `allowed`, `rows_exported`, and `redacted_columns`.

---

## 7. Recovery, Threat Model, and Local Security Limitations

### Recovery

- **Project crash recovery:** Handled via `staging/gen-<N>` and `journal/backup-<counter>.json` (see [Versioning & History](../versioning/)).
- **Lost encryption password:** Because Decode BI uses local-first Argon2id + AES-256-GCM with **no cloud escrow or backdoor keys**, if a container password is forgotten and no copy exists in your OS Keychain, **the encrypted container cannot be recovered**.

### Threat Model and Explicit Limitations

| Protected Against | NOT Protected Against (Local Limitations) |
|---|---|
| Offline reading/tampering of `.prisma` files at rest | Malware, root/administrator access, or memory inspection on an unlocked host |
| Credential leakage inside shared `.prisma`, `.prismat`, `.obid`, or logs | Compromised OS Keychain session while user is logged in |
| Chunk reordering, truncation, or ZIP-bomb / path-traversal attacks | Brute-forcing weak user-chosen passwords offline |
| Unauthorized columns/rows in `DOC-05` restricted exports | Query-time interactive RLS inside unsealed local sessions (Post-V1 `MOD-04`) |
| Tampering of signed manifests (`Ed25519`) | Legal non-repudiation / eIDAS QES claims (`CryptographicOnlyNotLegallyQualified`) |
