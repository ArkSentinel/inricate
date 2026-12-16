---
title: Data Connection
description: Supported connectors in etl-connectors and bi-connectors, local SQLite DirectQuery, Enter Data, credential resolution, TLS, data types, exact limits, errors, and source refresh.
sidebar:
  label: Data Connection
---

Data ingestion in Decode BI is handled by `bi-connectors` (which wraps `etl-connectors` from `Engines/ETL`), local SQLite **DirectQuery** (`direct_query.rs`), and inline **Enter Data** (`entered.rs`). Ingestion runs independently of the semantic engine (Ravel) so large files can be streamed in `65,536`-row Arrow `RecordBatch`es within explicit memory budgets.

Two foundational rules govern every connector:

1. **Never guess silently:** A column containing mixed numbers and text is rejected as a data defect rather than coerced into nulls or strings.
2. **Never materialize unnecessarily:** Previews read bounded windows (`preview_*`), and full loads check declared/estimated dimensions against `MemoryBudget` / `EtlMemoryBudget` before materializing.

---

## 1. Connector Inventory (All 13 `etl-connectors` + Decode BI Surfaces)

`etl_connectors::ConnectorRegistry::with_builtins` registers **13 built-in connector kinds** (`Engines/ETL/crates/etl-connectors/src/registry.rs`). Not all 13 are exposed in every Decode BI UI or CLI surface; the table below documents the exact exposure across `etl-connectors`, `bi-connectors` / `prisma-cli`, and the macOS `ImportSheetController`.

| Kind | `etl-connectors` Registry | `bi-connectors` / `prisma-cli` | macOS UI Surface | Notes |
|---|---|---|---|---|
| `csv` | Yes | Yes (`read_csv_arrow`, `prisma-cli import csv`) | `ImportSheetController` (`CSV`) | RFC 4180 delimited text |
| `tsv` | Yes | Yes (`read_tsv_arrow` via `etl_connectors`) | `CSV` (delimiter config) | Tab-separated text |
| `xlsx` | Yes | Yes (`read_xlsx_arrow`) | `ImportSheetController` (`Excel`) | Requires explicit sheet name |
| `parquet` | Yes | Yes (`read_parquet_arrow`, `prisma-cli import parquet`) | `ImportSheetController` (`Parquet`) | Arrow 59 / Parquet 59 (snappy, gzip, brotli, lz4, zstd) |
| `sqlite` | Yes | Yes (`read_sqlite_arrow`) | `ImportSheetController` (`SQLite`) | `SQLITE_OPEN_READ_ONLY`, requires table/view name |
| `json` | Yes | Yes (`read_json_arrow`, `prisma-cli import json`) | Via connection/CLI | Flat NDJSON; nested `Struct`/`List`/`Map` rejected |
| `folder` | Yes | Yes (`read_folder_arrow`) | Via connection/API | Scans `.parquet`/`.csv` deterministically, adds `__source_file`, rejects escaping symlinks |
| `arrow-ipc` | Yes | Via `etl-connectors` (`ArrowIpcConnector`) | Not in `ImportSheetController` | Supports `format`: `file` or `stream` |
| `http` | Yes | Via `etl-connectors` (`HttpConnector`) | `SourceSettingsSheet` / connection | Pull-driven NDJSON or `json-array`, RFC 8288 `Link` pagination |
| `postgres` | Yes | Via `etl-connectors` (`PostgresConnector`) | `SourceSettingsSheet` / connection | Read-only, `rustls` TLS required |
| `mysql` | Yes | Via `etl-connectors` (`MySqlConnector`) | `SourceSettingsSheet` / connection | Read-only, TLS identity verification enforced |
| `mariadb` | Yes | Via `etl-connectors` (`MySqlConnector`) | `SourceSettingsSheet` / connection | Shares MySQL protocol connector with enforced TLS |
| `sqlserver` | Yes | Via `etl-connectors` (`SqlServerConnector`) | `SourceSettingsSheet` / connection | Read-only `tiberius`, `EncryptionLevel::Required`, requires table object |

In addition to the 13 `etl-connectors`, Decode BI implements two specialized local ingestion modules in `bi-connectors`:

- **Local SQLite DirectQuery** (`crates/bi-connectors/src/direct_query.rs`) — exposed in macOS under **Data > DirectQuery...** (`DirectQuerySheet.swift`).
- **Enter Data** (`crates/bi-connectors/src/entered.rs`) — exposed in macOS under **File > Enter Data...** (`EnterDataSheet.swift`).

---

## 2. Local SQLite DirectQuery (`direct_query.rs`)

V1.0 supports live/DirectQuery execution exclusively against a **local SQLite database**, querying one table at a time in strict read-only mode.

- **Read-only enforcement:** Opens the database with `file:...?mode=ro` URI and verifies `PRAGMA query_only`. Also validates file identity and table schema fingerprint before each streamed window.
- **AST-parsed SQL grammar:** Statements are parsed into a strict `DirectQueryPlan` AST rather than filtered by keyword blocklists:
  ```text
  select_stmt := SELECT projection FROM table_ref [WHERE expr] [LIMIT integer]
  projection  := '*' | ident (',' ident)*
  table_ref   := ident
  expr        := term (OR term)*
  term        := factor (AND factor)*
  factor      := '(' expr ')' | comparison
  comparison  := ident cmp operand | ident IS [NOT] NULL
               | ident [NOT] IN '(' operand (',' operand)* ')'
  cmp         := '=' | '<>' | '!=' | '<' | '<=' | '>' | '>='
  operand     := '?' | '?' integer | number | string | NULL | TRUE | FALSE
  ident       := bare identifier | "double-quoted identifier"
  ```
- **Refused SQL constructs:** `JOIN`, set operators (`UNION`), CTEs (`WITH`), subqueries, function calls, DDL/DML, `ATTACH`, `PRAGMA`, `EXPLAIN`, comments, multiple statements, `OFFSET`, `GROUP BY`, `ORDER BY`, and `sqlite_*` system tables.
- **Parameter binding:** `?` and `?N` (1-based) placeholders are bound via `rusqlite` parameters (never spliced into SQL text). Mixing `?` and `?N` is rejected (`MixedParameters`).
- **Type & BLOB handling:** `BLOB` values are rendered as `0x`-prefixed lowercase hex text (unlike SQLite import, which rejects `BLOB`). Empty/all-`NULL` first windows infer column types from SQLite declared column types (`DATE` becomes text).

### DirectQuery Limits

| Limit Constant | Value | Behavior on Exceed |
|---|---|---|
| `MAX_WINDOW_ROWS` | `65,536` rows | Streamed per window |
| `MAX_WINDOW_BYTES` | `8 MiB` (`8 * 1024 * 1024`) | Refused with `DirectQueryError::WindowTooLarge` |
| `MAX_TOTAL_ROWS` | `1,000,000` rows | Refused with `DirectQueryError::RowLimitExceeded` (never silently truncated) |
| `DEFAULT_DEADLINE` | `30` seconds | Refused with `DirectQueryError::DeadlineExceeded` |
| `MAX_SQL_BYTES` | `64 KiB` (`64 * 1024`) | Refused at parse time |
| `MAX_NESTING` | `64` levels | Refused at parse time |

---

## 3. Enter Data (`entered.rs`)

Enter Data builds a typed table from a pasted or edited TSV grid without external files.

- **Supported declared types (`EnteredType`):**
  - `text` -> Arrow `Utf8` (`ColumnTypeKind::Text`)
  - `number` -> Arrow `Float64` or `Decimal128` (max scale `4`, max precision `38`) (`ColumnTypeKind::Number`)
  - `integer` -> Arrow `Int64` within exact float integer range (`±9,007,199,254,740,992` = `2^53`) (`ColumnTypeKind::Number`)
  - `date` -> Arrow `Date32` or `Date64` from ISO `YYYY-MM-DD` / date-time text (`ColumnTypeKind::Text` in model)
  - `boolean` -> Arrow `Boolean` (`ColumnTypeKind::Boolean`)
- **Formula safety:** Cells starting with `=` or `@` are never evaluated. In `text` columns they are stored literally; in any other column type they are rejected.
- **Nulls vs empty strings:** Unquoted empty cells become `NULL`; quoted `""` becomes an empty string.

### Enter Data Limits

| Limit Constant | Value | Error Variant |
|---|---|---|
| `ENTERED_MAX_ROWS` | `10,000` data rows | `EnteredDataError::TooManyRows` |
| `ENTERED_MAX_COLUMNS` | `256` columns | `EnteredDataError::TooManyColumns` |
| `ENTERED_MAX_CELL_BYTES` | `65,536` UTF-8 bytes per cell | `EnteredDataError::CellsRejected` |
| `ENTERED_MAX_TSV_BYTES` | `8 MiB` (`8 * 1024 * 1024`) total | `EnteredDataError::TsvTooLarge` |

---

## 4. Authentication, Credentials, and TLS

Connectors that access remote endpoints or databases (`http`, `postgres`, `mysql`, `mariadb`, `sqlserver`) enforce strict credential separation:

- **Opaque `credential_ref`:** `ConnectorSourceRef` carries only `id`, `kind`, `locator` (redacted in `Debug`), and an optional opaque `credential_ref`. Passwords or tokens embedded directly in connection strings or locators (such as PostgreSQL `password=...` or MySQL URL passwords/query options `?`/`#`) are explicitly rejected.
- **`CredentialResolver` & OS Keychain:** At connection time, `CredentialResolver::resolve(credential_ref)` fetches secrets into `SecretString` (which redacts its `Debug` output as `SecretString([REDACTED])`). In Decode BI, secrets are stored in the platform vault (`OsKeychainStore` using macOS `Security.framework` under `KEYCHAIN_SERVICE`) and never written into `prisma.json`, `transforms.json`, `connections.json`, or logs.
- **TLS / `rustls` enforcement:**
  - **PostgreSQL (`postgres_connector.rs`):** Enforces `SslMode::Require` using `rustls` (`config_platform_verifier` or explicit PEM/DER root certificate via `with_tls_root_cert`) with `ring` crypto provider and ALPN.
  - **MySQL / MariaDB (`mysql_connector.rs`):** Enforces `SslOpts` with `with_danger_skip_domain_validation(false)` and `with_danger_accept_invalid_certs(false)`, supporting custom `with_tls_root_cert`, and disables URL query options (`?`, `#`) so TLS settings cannot be bypassed.
  - **SQL Server (`sqlserver_connector.rs`):** Enforces `EncryptionLevel::Required` via `tiberius`.
  - **HTTP (`http_connector.rs`):** Supports bearer tokens via `CredentialResolver` or in-memory header without logging secrets.

---

## 5. Configuration Options (`ConnectorSpec`)

In `etl-connectors`, `ConnectorSpec` accepts typed `ConnectorOption` entries (`Text`, `Integer`, `Boolean`) and rejects unknown options per kind:

| Connector | Accepted `ConnectorSpec.options` | Object (`spec.object`) |
|---|---|---|
| `csv`, `tsv`, `parquet`, `json`, `folder` | None via registry (`CsvOptions`/`ParquetOptions` in direct Rust API) | Not allowed |
| `xlsx` | None via registry (`XlsxOptions` in direct Rust API) | Optional on preview, required on full read (sheet name) |
| `sqlite` | None via registry (`SqliteOptions` in direct Rust API) | Required for read (table or view name) |
| `arrow-ipc` | `format`: `"file"` (default) or `"stream"` | Not allowed |
| `http` | `credential_ref`, `format` (`"ndjson"` / `"json-array"`), `timeout_ms`, `max_response_bytes`, `max_rows`, `sample_rows`, `max_retries`, `follow_link_pagination` | Not allowed |
| `postgres` | `credential_ref` (required), `schema` (default `"public"`), `timeout_ms`, `batch_rows` | Optional (table name) |
| `mysql`, `mariadb` | `credential_ref` (required), `schema` (default `"default"`), `timeout_ms`, `batch_rows` | Optional (table name) |
| `sqlserver` | `credential_ref` (required), `schema` (default `"dbo"`), `timeout_ms`, `batch_rows` | Required (table name) |

---

## 6. Data Types and Inference

During ingestion, connectors map source values to Arrow types (`Int64`, `Float64`, `Decimal128`, `Boolean`, `Utf8`, `Timestamp`, `Duration`) and Decode BI's domain model (`ColumnTypeKind`):

| Domain `ColumnTypeKind` | Arrow Representation in Session | Notes |
|---|---|---|
| `Number` | `Float64` (or `Int64`/`Decimal128` for Enter Data) | `attach_reopened_datasets` normalizes `Int`/`UInt`/`Float` to `Float64` |
| `Text` | `Utf8` | Dates and times from CSV/XLSX/SQLite are stored as ISO-8601 `Utf8` text |
| `Boolean` | `Boolean` | `true`/`false` |
| `Unknown` | Rejected at Ravel model load | Every column must resolve to a concrete type before Ravel loads the model |

---

## 7. Exact Memory and Size Limits

### Shared Ingestion Budgets (`EtlMemoryBudget` & `bi_domain::MemoryBudget`)

| Axis | Default Ceiling | Scope |
|---|---|---|
| `max_bytes` | `512 MiB` (`536,870,912` bytes) | Per table |
| `max_session_bytes` | `1 GiB` (`1,073,741,824` bytes) | Combined across all loaded tables in session |
| `max_rows` | `1,000,000` rows | Per table |
| `max_columns` | `1,024` columns | Per table |
| `max_cells` | `8,000,000` cells (`rows * columns`) | Per table |

### Connector-Specific Limits

| Connector | Limit | Value | Purpose |
|---|---|---|---|
| **XLSX** | `MAX_XLSX_UNCOMPRESSED_BYTES` | `1 GiB` (`1,073,741,824` bytes) | Checked in ZIP central directory before parsing sheets (ZIP-bomb guard) |
| **XLSX** | `MAX_XLSX_SHEETS` | `64` sheets | Refuses oversized workbooks |
| **SQLite** | `MAX_SQLITE_TEXT_BYTES` | `512 MiB` | Caps total UTF-8 text per imported object |
| **SQLite** | `MAX_SQLITE_OBJECTS` | `1,024` tables/views | Caps schema picker listing |
| **HTTP** | Default `timeout` / `max_response_bytes` / `max_rows` | `30s` / `512 MiB` / `1,000,000` rows | `MAX_ROW_BYTES = 16 MiB`, `MAX_PAGES = 10,000`, `MAX_RETRIES = 5`, `MAX_RETRY_DELAY = 30s` |
| **PostgreSQL** | `DEFAULT_TIMEOUT` / `MAX_BATCH_ROWS` / `MAX_CELL_BYTES` | `30s` / `4,096` rows / `16 MiB` | Bounded batch streaming |
| **MySQL / MariaDB** | `DEFAULT_TIMEOUT` / `MAX_BATCH_ROWS` / `MAX_BATCH_BYTES` / `MAX_COLUMNS` | `30s` / `16,384` rows / `8 MiB` / `4,096` cols | `MAX_CELL_BYTES = 16 MiB` |
| **SQL Server** | `timeout` / `MAX_BATCH_ROWS` / `MAX_CELL_BYTES` / `MAX_SCAN_PREDICATES` | `30s` / `4,096` rows / `64 KiB` / `100` | Bounded TDS streaming |
| **Inline MCP CSV** | `MAX_INLINE_CSV_BYTES` | `1 MiB` | Applies only to inline MCP CSV payloads (disk exports are streamed) |

---

## 8. Common Errors and Source Refresh

### Common Ingestion Errors

- **`column mixes incompatible types`:** A sampled or later batch contains text in a numeric column or numbers in a text column. Fix the source data or cast explicitly in [ETL Editor](../etl-editor/).
- **`above the ... table budget` / `session budget`:** The table exceeds `1,000,000` rows, `8,000,000` cells, `512 MiB` per table, or `1 GiB` across the session. Filter or aggregate rows during preparation.
- **`SQLite column ... has unsupported type BLOB`:** Imported SQLite tables reject `BLOB` columns (use DirectQuery if hex-encoded `BLOB` inspection is needed).
- **`WAL mode ... -shm index cannot be created`:** Read-only SQLite databases in WAL mode require a writable directory for `-shm` or must be checkpointed to `journal_mode=delete`.
- **`refusing symbolic link` / `symlink escapes`:** `folder` connector rejects symlinks pointing outside the selected directory.

### Source Refresh

- **Manual refresh:** Choose **File > Refresh** in macOS or run `prisma-cli refresh <project-dir>`. Decode BI re-reads every table's recorded `TableSource`, validates schema compatibility against the published model, swaps datasets atomically via copy-on-write, and rewrites `data/*.parquet` sidecars on save.
- **Automatic page refresh (`bi-application/src/refresh.rs`, `RefreshPolicyView.swift`):** Supports per-page refresh policies with intervals from `MIN_REFRESH_INTERVAL = 60` seconds to `MAX_REFRESH_INTERVAL = 24` hours. Failed refreshes retain the existing snapshot and retry with exponential backoff (`RETRY_BASE = 1s` up to `RETRY_CAP = 60s`).
