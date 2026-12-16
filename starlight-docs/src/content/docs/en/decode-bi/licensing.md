---
title: Licensing
description: Commercial Perpetual, Academic Individual, Institutional, and Mac App Store licensing models (mas-storekit vs offline-license), offline verification, renewal, ReadAndExportOnly post-expiry access, and migration.
sidebar:
  label: Licensing
---

Decode BI licensing is implemented in `Libraries/Licensing` (`inricate-licensing`), integrated via `crates/bi-project/src/licensing.rs` and `apps/macos/Sources/Prisma/Core/LicensingModel.swift`. Licensing requires **zero network calls, zero telemetry, and zero embedded private keys**, while guaranteeing that users never lose access to their own `.prisma` projects or data exports.

> **Notice:** This document describes the technical licensing architecture and program rules implemented in `Libraries/Licensing` and `Governance/licensing/LICENSING_PROGRAM_SPEC.md`. It does not state commercial pricing or external legal contract terms.

---

## 1. Licensing Programs (`LicenseProgramKind`)

| Program | Duration | Verification Channel | Seat Policy (`SeatPolicy`) | Post-Expiry / Version Mismatch |
|---|---|---|---|---|
| **Commercial Perpetual** (`CommercialPerpetual`) | One-time acquisition, perpetual for acquired `APP_MAJOR` (`1`) | Offline `Ed25519` (`offline-license`) | `Individual` (or `OrganizationSite` for volume) | Remains active indefinitely for its covered major version |
| **Academic Individual** (`AcademicIndividual`) | Free, temporary, renewable (`PROPOSED_ACADEMIC_TERM_DAYS = 365` initial engineering default; not a final commercial commitment) | Offline `Ed25519` with `not_before_unix`, `expires_at_unix`, and SHA-256 `eligibility_hash` (no plaintext PII) | `Individual` (non-commercial academic use) | Automatically transitions to `ReadAndExportOnly` |
| **Institutional** (`Institutional`) | Temporary term with `expires_at_unix` | Offline `Ed25519` with `organization_id` and `seat_policy` | `TeachingLab { max_seats }`, `Department { max_seats }`, or `OrganizationSite { max_seats }` | Automatically transitions to `ReadAndExportOnly` |
| **Mac App Store** (`MacAppStore`) | Governed by App Store transaction receipt | Apple **StoreKit 2** (`mas-storekit`) in Swift shell | App Store / Apple Business or School Manager | StoreKit 2 entitlement rules + local read/export access |

---

## 2. Distribution Channels: `offline-license` vs. `mas-storekit`

`inricate-licensing` enforces a strict compile-time separation between direct/enterprise builds and Mac App Store builds (`Libraries/Licensing/src/lib.rs`, `Cargo.toml`):

- **Direct & Enterprise Builds (`--features offline-license`, default):**
  - Verifies signed JSON license payloads locally using **Ed25519** (`ed25519-dalek`) against embedded public keys (`PublicKeyEntry` / `key_id`).
  - Accepts `DistributionChannel::DirectOffline` and `DistributionChannel::EnterpriseVolume`.
  - Rejects `DistributionChannel::MacAppStore` payloads (`channel_allows_offline_verification` returns `false`).
- **Mac App Store Builds (`--features mas-storekit`):**
  - Disables offline Ed25519 verification at compile time: calling `verify_offline_license` returns `LicenseError::DisabledInStoreKit`.
  - Delegates cryptographic JWS receipt verification exclusively to Apple's **StoreKit 2** framework in the native Swift shell (`LicensingModel.swift`).
  - `evaluate_storekit_state` maps StoreKit 2 lifecycle states (`Verified`, `Restored`, `OfflineCached`, `Unverified`, `Revoked`, `Refunded`) into `StoreKitEntitlementDecision`.

---

## 3. Activation and Offline Mode

### Offline Ed25519 Verification (`ExtendedProductLicense`, v3)

- **Deterministic canonical signing:** The Ed25519 signature covers a length-prefixed canonical string (`canonical_message()`) binding `format_version` (`3`), `product_id` (`"prisma"`), `license_id`, `customer_hash` (SHA-256 hash—no plaintext PII), `program`, `edition`, `entitlements`, `channel`, `max_major_version`, `issued_at`, `not_before_unix`, `expires_at_unix`, `eligibility_hash`, `organization_id`, `seat_policy`, `clock_skew_tolerance_secs`, and `key_id`.
- **Size guard:** Inputs exceeding `MAX_LICENSE_JSON_BYTES` are rejected before parsing.
- **Clock skew tolerance:** Temporary licenses apply `DEFAULT_CLOCK_SKEW_TOLERANCE_SECS = 300` (5 minutes) at `not_before_unix` and `expires_at_unix` boundaries to prevent false rejections from minor local clock drift.
- **Zero internet requirement:** Once a signed license JSON file is present locally, verification works indefinitely in air-gapped or offline environments.

### StoreKit 2 Offline Cache

In `mas-storekit` builds, previously verified transactions can be evaluated in `StoreKitTransactionState::OfflineCached` (`offline_cached: true`), allowing offline launch without an active App Store connection until revoked or refunded.

---

## 4. Expiration, Renewal, and `ReadAndExportOnly` Mode (`LIC-03`)

Decode BI enforces an invariant **post-expiry data-access guarantee**:

> **Never Locked Out of Your Data:** When a temporary academic or institutional license expires—or when a perpetual license is used against a newer `APP_MAJOR` than `max_major_version`—`evaluate_license_access` transitions the session to `LicenseAccessMode::ReadAndExportOnly`.

In `ReadAndExportOnly` mode (`LicenseAccessEvaluation`):

| Capability Flag | Value | User Impact |
|---|---|---|
| `can_open_projects` | `true` (always) | Open any existing `.prisma` project directory or archive |
| `can_view` | `true` (always) | View all tables, data grids, semantic models, and report pages |
| `can_export_user_data` | `true` (always) | Export tables and reports to CSV, XLSX, PNG, PDF, Vector PDF, PPTX, OBID, PBIP, or TMDL |
| `can_author_commercial` / `can_author_academic` | `false` | Commercial or academic authoring restrictions apply until renewed or upgraded |
| `can_renew` | `true` for Academic/Institutional | Indicates whether the license program supports renewal |

---

## 5. License Migration and Access Recovery

### Seamless Migration (`AcademicIndividual -> CommercialPerpetual`)

`.prisma` project directories and archives **do not embed license locks or academic watermarks**. `validate_license_migration` (`Libraries/Licensing/src/program.rs`) verifies clean transitions (such as `AcademicIndividual` to `CommercialPerpetual`) without converting, migrating, or modifying user project files.

### Access Recovery

- **Direct / Offline builds:** Re-import your signed JSON license artifact; no server re-activation handshake is required.
- **Mac App Store builds:** Use StoreKit 2 transaction restoration (`AppStore.sync()` -> `StoreKitTransactionState::Restored`). Note that `Revoked` or `Refunded` states withdraw StoreKit authoring entitlements while local projects remain readable on disk.

---

## 6. Software Rights and Third-Party Attributions

- **First-party code:** Proprietary (`LicenseRef-Prisma-Commercial` / `LicenseRef-Inricate-Commercial` in `Cargo.toml` and `Standards/licences.md`), with `publish = false`.
- **Third-party dependencies:** Governed by the SPDX allowlist in `Standards/licences.md` (including `MIT`, `Apache-2.0`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC`, `Zlib`, `Unicode-3.0`, `OFL-1.1`, and unmodified `MPL-2.0`).
- **Privacy:** License payloads store only SHA-256 hashes (`customer_hash`, `eligibility_hash`) and capability metadata—never plaintext personal names or identity documents.
