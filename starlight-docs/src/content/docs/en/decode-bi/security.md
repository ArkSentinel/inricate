---
title: Security and Privacy
description: How Decode BI protects your data — local-first privacy, credentials in the macOS Keychain or Windows Credential Manager, encrypted and signed project containers, restricted exports, audit trail and honest limits on macOS and Windows.
sidebar:
  label: Security and Privacy
  order: 12
---

Decode BI is designed to keep your data on your device (Mac or Windows PC). There is no account, no cloud backend, no telemetry and no tracking. This page explains what is stored where, how to protect a project with a password and a signature, and what the app does not protect against. Most menu labels and screenshots describe the macOS app; Windows differences are noted below and in [Platforms and Windows Installation](../platforms/).

## Privacy by design

| Question | Answer |
|---|---|
| Does Decode BI collect usage data or telemetry? | No |
| Does it require an account or sign-in? | No |
| Does it upload my data? | No. Data leaves your device only if you configure a network source (HTTP/API, PostgreSQL, MySQL, SQL Server) or enable your own AI provider in **Settings > AI** |
| What does the AI provider send? | Only when enabled: the unanswered question text (without quoted literals) and schema field names, never row values |
| Does it check for updates on its own? | The store builds have no built-in updater or update checker; updates come through the Mac App Store or Microsoft Store respectively |
| Does it use cookies or advertising identifiers? | No |
| Where are my projects? | In the folders you choose on your device |
| Where are settings stored? | Locally on this device, separate from projects (sandbox container and `NSUserDefaults` on macOS; `%APPDATA%\DecodeBI` on Windows) |

When you use a remote database or web source, the query or request is sent to the server you configured, using the credentials you saved. That connection is between your device and your server.

## Credentials and platform credential stores

- Passwords for databases, API keys and saved container passwords are stored in the platform credential store: the **macOS Keychain** on macOS and **Windows Credential Manager** on Windows (service `com.inricate.decode-bi`). They are never stored in `prisma.json`, `transforms.json`, logs or exported connection files.
- Manage source credentials in **Data > Data Source Settings…**: **Set or Replace Credential**, **Remove Credential**. The status shows **Credential set**, **No credential** or **Credential missing**.
- Connection strings must not contain embedded passwords; Decode BI rejects them so secrets cannot leak into project files.
- When you export a connection file (**Export Connection…**), you choose **Export With Reference** or **Export Without Reference**; a connection file never contains the secret itself.
- Remote database connections require TLS.

## Encrypt and sign a project

Choose **File > Document Security & Signatures…** to open the security window with three tabs: **Encrypt & Seal**, **Rotate Password** and **Signatures**.

### Seal an encrypted container

1. Open the project you want to protect and choose **File > Document Security & Signatures…**.
2. On the **Encrypt & Seal** tab, type a **Password** and **Confirm Password**. Optionally tick **Save password to macOS Keychain** (macOS).
3. Click **Seal Encrypted Project…** and choose where to save the encrypted container.
4. To reopen it later, use **File > Open Encrypted Project…** and enter the password (or let the Keychain provide it).

The container is protected with AES-256-GCM authenticated encryption; the key is derived from your password with Argon2id. Keep the password safe: there is no recovery backdoor and no cloud escrow.

### Change the password

On the **Rotate Password** tab, enter the **Old Password** and **New Password**, confirm, and click **Rotate Password**. The contents are not re-encrypted; only the key that wraps the document key is replaced.

### Sign and verify

On the **Signatures** tab you can add a detached Ed25519 signature over the sealed container:

1. Fill in **Signer ID**, **Display Name**, **Role** and the **Ed25519 Key (hex)** (private key, kept only in memory for the operation).
2. Click **Sign Container**.
3. To check a container, provide the public key and click **Verify Signatures**. The result lists each signer and whether its signature is valid.

Signatures prove that the file bytes have not changed since signing and that the signer holds the private key. They are **not** legally qualified electronic signatures and carry no legal certification.

### Lost password

If you forget the container password and it was not saved in your credential store, **the encrypted container cannot be recovered**. Keep an unencrypted backup of important projects if you might forget the password. The encryption and signature format is platform-independent; the macOS dialog labels and Keychain option shown above describe the macOS app, and Windows dialog parity is pending the Microsoft Store release.

## Restricted exports and sensitivity

- **Sensitivity labels** — label tables, columns or resources as **Public**, **Internal**, **Confidential** or **Highly confidential** in **Column properties** or in **Governance > DLP / Sensitivity**.
- **Export confirmation** — exporting a project that contains **Confidential** or higher content opens a **Sensitive export** dialog. Confirming with **Export anyway** records the confirmation in the audit log; exported copies are no longer controlled by the app.
- **Restricted exports** — an export security policy can hide tables and columns (OLS) and filter rows by role (RLS) when exporting tabular data or restricted TMDL/PBIP directories. Allowed and denied restricted exports are appended to the project audit log.
- **Local roles and RLS preview** — see [Governance for Users](../governance/) for local roles, tenant policy preview and `View as Role`.

## Integrity and recovery

- Projects are saved transactionally with a manifest of SHA-256 checksums. An interrupted save is rolled back to the previous consistent state on the next open.
- The last valid backups of the project document are kept and used automatically if the main document cannot be read.
- A project saved by a newer version of Decode BI is refused instead of opened with possible data loss.
- Archive imports validate paths and reject symbolic links, oversized entries and decompression bombs.

## What is not protected

| Protected | Not protected |
|---|---|
| Offline reading or tampering with sealed project files | Malware, administrator/root or local admin access, or memory inspection on an unlocked device |
| Credentials leaking into project, template or export files | A compromised or unlocked platform credential store session (macOS Keychain or Windows Credential Manager) |
| Reordered, truncated or forged encrypted chunks | Weak passwords guessed offline by an attacker |
| Changing or tampering with a signed container | Legal non-repudiation or qualified electronic signature claims |
| Unauthorised columns or rows in restricted exports | Query-time multi-user security inside an unsealed project (local roles are a preview) |

## Technical note (for developers)

Sealed containers use chunked AES-256-GCM with canonical authenticated data binding each chunk to the document, manifest hash and index; passwords derive a key-encryption key with Argon2id (64 MiB, 3 passes, random 16-byte salt); the document key is wrapped by the password-derived key or the platform credential store (macOS Keychain on macOS; Windows Credential Manager on Windows). Manifests record SHA-256 digests and optional multi-signer Ed25519 signatures. Project archives enforce path-traversal, symlink, 8 GiB total/2 GiB entry and 100:1 compression-ratio guards. Credentials live in the platform credential store and are never written to project files.

## Next steps

- [Governance for Users](../governance/)
- [Projects and Files](../projects/)
- [Versions and History](../versioning/)
- [Settings](../settings/)
- [Platforms and Windows Installation](../platforms/)
