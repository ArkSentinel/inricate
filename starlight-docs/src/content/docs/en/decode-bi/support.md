---
title: Support and Troubleshooting
description: FAQ, troubleshooting, error classes, document recovery, redacted diagnostics and support bundles (inricate-observability), performance tips, known limitations, and V1.0 release notes.
sidebar:
  label: Support
---

This guide covers error diagnosis, document recovery, privacy-preserving support bundles (`inricate-observability`), performance tuning, known V1.0 limitations, and release notes anchored to the V1.0 build (`SOURCE_VERSIONS.json`).

---

## 1. Error Taxonomy and Messages (`DomainError`)

Every user-facing error in Decode BI maps to one of four classes (`crates/bi-domain/src/error.rs`, ADR 0004):

| Class | Meaning | State Impact | CLI Exit Code |
|---|---|---|---|
| `input` | Invalid file, unsupported type, budget exceeded, or lock held | Previous document state intact | `2` |
| `semantic` | Invalid DAX formula, unknown table/column/measure, or model cycle | Model unchanged | `2` |
| `execution` | Missing file, OS permission error, timeout, or cancelled operation | Document unchanged | `3` |
| `internal` | Internal invariant violation with a `support_id` | Reported with `support_id` for bug reports | `3` |

---

## 2. Diagnostics and Support Bundle (`inricate-observability`)

When reporting an issue, Decode BI can generate a deterministic, redacted **Support Bundle** ZIP file (`Help > Create Support Bundle...` in macOS, `Core.supportBundle`, `Libraries/Security/crates/inricate-observability/src/bundle.rs`).

### Privacy Guarantee

By construction, the support bundle **never includes** cell values, DAX formulas, filter values, display table names, or unredacted absolute paths. Paths are redacted via `inricate_observability::redact` (`~` or `...`), and table names are represented by internal identifiers.

### Support Bundle Contents (Exactly 6 Entries, Capped at `MAX_BYTES = 1 MiB`)

| Entry | Contents |
|---|---|
| `versions.json` | Application version, FFI ABI version, project schema version, Ravel engine commit, OS, and architecture (`arm64` / `x86_64`) |
| `manifest.json` | Redacted structural shape of the open project (`support_shape`) |
| `log.txt` | Newest `LOG_LINES = 200` lines from `prisma.log`, already redacted |
| `pilot.json` | Performance/pilot summary (samples, medians, failures) |
| `summary.txt` | Table/row counts, count of unreadable sources, last error class |
| `README.txt` | Explanation of what is and is not included in the bundle |

### Local Log Environment Variables

- `PRISMA_LOG_LEVEL`: `info` (default; records start/end of `open`, `import`, `refresh`, `save`, `export`) or `error` (failures only).
- `PRISMA_LOG_DIR`: Overrides the default platform log directory (useful for isolated debugging or CI).

---

## 3. Troubleshooting and Document Recovery

### macOS Gatekeeper Refuses First Launch

- **Cause:** `tooling/package-macos.sh` signs `Decode BI.app` ad hoc (`codesign -s -`) without Apple Developer ID notarization.
- **Resolution:** Open **System Settings > Privacy & Security**, scroll to the `Decode BI.app` notice, and click **Open Anyway**.

### Project Lock Held (`journal/project.lock`)

- **Cause:** Another Decode BI window or `prisma-cli` process currently holds the advisory lock on the project directory.
- **Resolution:** Close the other process. If the previous process crashed, the OS kernel releases `flock` automatically; if a stale lock issue persists on a network/external filesystem, verify no process is running before reopening.

### Corrupted `prisma.json` or Interrupted Save

- **Recovery behavior:** On open, `bi-project` automatically restores any pending `.rollback` from an interrupted transactional save, purges orphaned `staging/gen-*` folders, and falls back to the newest valid rotating backup (`journal/backup-<counter>.json`, up to `BACKUPS_KEPT = 3`) if `prisma.json` cannot be parsed.
- **Future schema refusal:** If a project reports a higher `schema_version` than the running build (`> 4`), Decode BI refuses to open it rather than risking silent data loss. Upgrade Decode BI to open it.

### Unreadable External Sources on Reopen

- If a source CSV/XLSX/SQLite file was moved or deleted, Decode BI still opens the project using embedded `data/*.parquet` sidecars (if present) or marks missing tables as unavailable while keeping the remaining tables queryable (`prisma-cli project info <dir>` shows per-table `readable` status and `reason`).

### Forgotten Encryption Password

- Encrypted `.prisma` containers derive keys locally via Argon2id (64 MiB). If the password is lost and not saved in your OS Keychain, decryption is impossible by design.

---

## 4. Performance Tips

- **Stay within ingestion budgets:** Default `MemoryBudget` caps tables at `1,000,000` rows, `8,000,000` cells, and `512 MiB` per table (`1 GiB` per session). Filter unused rows/columns early in [ETL Editor](../etl-editor/) and uncheck **Load to model** on intermediate staging queries.
- **Use Parquet / Arrow IPC for large local files:** Parquet reads column subsets directly in `65,536`-row Arrow batches without CSV/XLSX text parsing overhead.
- **Inspect query timings:** Open **View > Performance Analyzer** (`PerformanceAnalyzerView.swift`) in macOS to inspect per-visual query latency, and check `compile_ms` / `exec_ms` / `has_blocking_operator` in `DataPrepSheet` previews.
- **Avoid unnecessary blocking transforms during preview:** `SortRows`, `Distinct`, `Join`, and `GroupAggregate` materialize input batches (`OperatorStreamingClass::Blocking` / `SortDependent` / `GlobalAggregate`).

---

## 5. Frequently Asked Questions (FAQ)

- **Does Decode BI send any data or telemetry over the network?**
  No. All data processing, DAX evaluation, rendering, encryption, and license verification are 100% local. Network traffic occurs only if you explicitly configure an `http`, `postgres`, `mysql`, `mariadb`, or `sqlserver` source.
- **Can I open `.pbix` files directly?**
  No. `.pbix` import is not implemented in V1.0. Export models to `PBIP`/`TMDL`, `model.bim`, or raw CSV/Parquet first. See [Interoperability](../interoperability/).
- **Why does `ModelDefinitionView` say read-only?**
  `ModelDefinitionView` inspects your model and Ravel TMDL metadata safely without claiming unsupported arbitrary TMDL text editing. Edit tables, measures, and relationships via the sidebar sheets or `prisma-cli`.
- **Where are my database passwords stored?**
  Only in your OS Keychain (`OsKeychainStore` / macOS `Security.framework`). Never inside `.prisma`, `.prismat`, `.obid`, or logs.

---

## 6. Known V1.0 Limitations

1. **macOS-only active desktop UI:** Windows/Linux (`bi-ui` Iced) and iPadOS are frozen; `prisma-cli` and `prisma-mcp` provide headless cross-platform execution.
2. **Ad-hoc macOS signing:** `Decode BI.app` / `Decode BI.dmg` require one-time Gatekeeper approval via **Open Anyway** until Developer ID notarization is configured.
3. **No `.pbix` or Power Query M import:** `REQ-INT-04` and `REQ-INT-05` remain unimplemented (`RESEARCH`).
4. **ETL UI subset:** `DataPrepSheet` exposes 6 of 37 `TransformOp` variants; `TransformStep.enabled` is not yet toggleable in the macOS UI.
5. **PBIR & PBIT import scope:** PBIR visual import falls back to `VisualKind::Table`; PBIT import reads `DataModelSchema` (BIM) only.
6. **Semantic modeling Post-V1 gaps (`MOD-02..05`):** `1:1` and `N:N` relationships, interactive query-time RLS/OLS, field parameters, and Prisma-side authoring of calculated columns/tables and calculation groups are Post-V1.
7. **Vector PDF non-ASCII glyphs:** Vector PDF uses WinAnsi encoding with `/ToUnicode` CMap; glyphs outside WinAnsi have recorded limitations.

---

## 7. V1.0 Release Notes (Anchored to `SOURCE_VERSIONS.json`)

- **Core & Engine:** Decode BI `0.1.0` (`6cd68d9f71`) paired with Ravel (`09597e6a1a`, `bi-ravel-adapter` `ENGINE_COMMIT = e0daed0e47`) and ETL (`936787940e`), running on Rust `1.90+` (edition `2024`), `arrow = "59"`, `parquet = "59"`, and `datafusion = "55"`.
- **macOS Native Shell (`apps/macos`):** 5-view `ViewRailController` (Report, Data, Model, DAX Query, Model Definition), native Measure/Quick Measure/Relationship/What-If/Drill Hierarchy/Data Prep/DirectQuery/Enter Data sheets, cross-selection, slicers, bookmarks, and workspace layout profiles.
- **Document Security & Versioning:** AES-256-GCM chunked `.prisma` encryption with Argon2id (64 MiB), OS Keychain DEK wrapping, multi-signer Ed25519 signatures, RLS/OLS restricted export (`ExportSecurityPolicy`) with audit logging, `PersistedHistoryV1` (64 frames), incremental CAS snapshots, semantic diff, local branches, and transactional `manifest.json` v4 crash recovery.
- **Interoperability & Automation:** `.prismat` portable templates, `.obid` (`0.1.0-draft`) import/export, TMDL/`model.bim`/PBIP/PBIT interchange, `prisma-cli` (`validate-model`, `test-measures`, `snapshot`, `restore-snapshot`, `export-pbip`, `export-pbit`, `export-obid`, `import-obid`, `export` PNG/PDF/Vector PDF/XLSX/PPTX/CSV), and `prisma-mcp`.
