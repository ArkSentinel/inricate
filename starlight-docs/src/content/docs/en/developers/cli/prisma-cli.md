---
title: prisma-cli Reference
description: Complete reference for all 17 prisma-cli commands, global flags, exit codes, workspace root confinement, and JSON output format.
sidebar:
  label: prisma-cli
---

`prisma-cli` (`Applications/Prisma/apps/cli/src/main.rs`, package `prisma-cli` `0.1.0`) is the headless command-line interface for Prisma BI projects. It operates exclusively over `bi_application::AppSession`, validates core commands against `prisma_command_registry()` with `Access::trusted()`, enforces project file locks, and optionally confines all file paths to a workspace root.

## Global Flags

| Flag | Value | Default | Behavior |
|---|---|---|---|
| `--json` | None | `false` | Emits structured JSON envelopes (`{"ok":true,"data":...}` on `stdout`; `{"ok":false,"error":"...","code":<2|3>}` on `stderr`) instead of plain human-readable text. |
| `--root` | `<dir>` | `None` | Canonicalizes `<dir>` and confines every project, input file, policy, spec, and output path inside it. Rejects `..` path components and any path escaping `<dir>` with exit code `2`. |

## Exit Codes

| Code | DomainError Variants | Meaning |
|---|---|---|
| `0` | N/A | Command completed successfully. |
| `2` | `DomainError::Input`, `DomainError::Semantic` | User-fixable refusal: missing arguments, unknown command, invalid JSON/schema parameter, lock held by another process, missing source file, path escaping `--root`, output file exists without `--overwrite`, failed `validate-model`, or failed `test-measures` assertion. |
| `3` | `DomainError::Execution`, `DomainError::Internal`, `DomainError::Invariant` | Internal or unexpected execution failure (I/O error, unreadable/corrupt sidecar during save, rendering failure). |

## Command Summary (17 Commands)

| Command | Registry ID | Effect | Purpose |
|---|---|---|---|
| `commands` | N/A | Read | List all 22 commands in `prisma_command_registry()` |
| `describe` | N/A | Read | Describe one registered command's schema and gates |
| `project init` | `project.init` | Write | Create a new empty Prisma project bundle |
| `project info` | `project.info` | Read | Inspect project metadata and dataset readability |
| `import` | `table.import` | Write | Import CSV, Parquet, or JSON into the model |
| `transform` | `transform.apply` | Write | Register and execute a `TransformOp` pipeline step |
| `query` | `query.evaluate` | Read / Write (if `--formula` adds a measure) | Evaluate a measure or ad-hoc DAX formula |
| `export` | `export.run` | Write | Export page, visual, or table to PDF, PNG, XLSX, PPTX, or CSV |
| `refresh` | `source.refresh` | Write | Reload every table from its recorded source |
| `export-obid` | N/A | Write | Export project to a `.obid` archive (draft format) |
| `import-obid` | N/A | Write | Import a `.obid` archive into a Prisma project |
| `export-pbip` | N/A | Write | Export project as PBIP + PBIR + TMDL directory |
| `export-pbit` | N/A | Write | Export project as zero-data `.pbit` template |
| `snapshot` | N/A | Write | Commit an incremental CAS snapshot |
| `restore-snapshot` | N/A | Write | Non-destructively restore a prior CAS revision |
| `validate-model` | N/A | Read | Validate semantic model and build dependency graph |
| `test-measures` | N/A | Read | Run scalar measure assertions from a JSON spec |

---

## Command Reference

### 1. `commands`

- **Syntax**: `prisma-cli commands [--json]`
- **Arguments / Options**: None.
- **Behavior**: Calls `prisma_command_registry().to_json()`, returning `{ "count": 22, "commands": [...] }`. In text mode prints `<count> commands`.
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json commands
  ```

### 2. `describe`

- **Syntax**: `prisma-cli describe <command-id> [--json]`
- **Positional Arguments**: `<command-id>` (required) — dotted identifier such as `table.import`.
- **Behavior**: Calls `prisma_command_registry().describe(id)` and prints its parameter mini-doc, JSON Schema, `effect`, `permission`, `confirmation`, and `history` flags.
- **Errors**: Missing `<command-id>` or unknown command id returns exit code `2`.
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json describe table.import
  ```

### 3. `project init`

- **Syntax**: `prisma-cli project init <project-dir> [--name <name>] [--json] [--root <dir>]`
- **Registry ID**: `project.init` (`Effect::Write`, `Permission::Write`, `Confirmation::None`)
- **Positional Arguments**: `<project-dir>` (required) — destination directory for the project bundle.
- **Options**: `--name <name>` (optional, default `"Prisma Project"`).
- **Behavior**: Acquires a `ProjectLock`, creates a `Project::empty` with id `prisma-cli`, writes the transactional project bundle and empty transform graph, and returns `{ project_dir, name, digest }`.
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json project init ./my_proj --name "SalesDemo"
  ```

### 4. `project info`

- **Syntax**: `prisma-cli project info <project-dir> [--json] [--root <dir>]`
- **Registry ID**: `project.info` (`Effect::Read`, `Permission::Read`, `Confirmation::None`)
- **Positional Arguments**: `<project-dir>` (required).
- **Behavior**: Opens the project without aborting on unreadable datasets (`open_session_without_data`) and inspects each table's sidecar/source readability. Returns `{ id, name, tables, measures, pages, document_digest, table_status }`.
- **Restrictions**: Does not mutate the project; acquires a project lock while reading.
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json project info ./my_proj
  ```

### 5. `import`

- **Syntax**: `prisma-cli import <project-dir> <csv|parquet|json> <file> --table <name> [--json] [--root <dir>]`
- **Registry ID**: `table.import` (`Effect::Write`, `Permission::Write`, `Confirmation::None`)
- **Positional Arguments**: `<project-dir>`, `<csv|parquet|json>`, `<file>` (all required).
- **Options**: `--table <name>` (required).
- **Behavior**: Reads the source file using `MemoryBudget::default()`, derives `TableId` from `name.to_lowercase()`, records `TableSource` if absent, registers the columnar dataset in `AppSession`, writes Arrow/Parquet sidecars, and saves the bundle. Returns `{ table, rows }`.
- **Errors**: Unsupported format, missing `--table`, corrupt existing sidecars (`refuse_unrewritten_sidecars`), or path confinement failure.
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json import ./my_proj csv ./sales.csv --table Sales
  ```

### 6. `transform`

- **Syntax**: `prisma-cli transform <project-dir> <query-id> <table-id> <op-json> [--json] [--root <dir>]`
- **Registry ID**: `transform.apply` (`Effect::Write`, `Permission::Write`, `Confirmation::None`)
- **Positional Arguments**:
  - `<project-dir>`: Project directory.
  - `<query-id>`: Target transform query identifier (also becomes the output table name/id).
  - `<table-id>`: Existing source table identifier in the semantic model.
  - `<op-json>`: JSON-serialized `bi_transform::TransformOp`.
- **Behavior**: Registers existing dataset batches as Arrow sources, upserts a single-step `QueryPipeline` (`cli_step_1`) into the project's transform graph, executes `apply_transforms()`, persists raw sources under `sources/<id>.parquet` and `transforms/graph.json`, and saves the bundle. Returns `{ query_id, table, rows }`.
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json transform ./my_proj q_sales sales '{"LimitRows":{"count":2}}'
  ```

### 7. `query`

- **Syntax**: `prisma-cli query <project-dir> [--measure <name>] [--formula <dax>] [--dimension <Table[Column]>] [--json] [--root <dir>]`
- **Registry ID**: `query.evaluate` (`Effect::Read`, `Permission::Read`, `Confirmation::None`)
- **Positional Arguments**: `<project-dir>` (required).
- **Options**:
  - `--measure <name>`: Existing measure name, or name given to the ad-hoc measure when `--formula` is supplied (defaults to `"CliMeasure"` when `--formula` is used without `--measure`).
  - `--formula <dax>`: Ad-hoc DAX expression.
  - `--dimension <Table[Column]>`: Optional grouping column in `Table[Column]` syntax.
- **Behavior & Side-Effect Note**: At least one of `--measure` or `--formula` is required. When `--formula` is provided and no measure with that name exists yet, `prisma-cli` adds the measure via `Command::AddMeasure` and **saves the project** before evaluating. Returns `{ rows: [{ keys, values }] }`.
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json query ./my_proj --formula "SUM(Sales[Amount])" --measure TotalSales --dimension "Sales[Category]"
  ```

### 8. `export`

- **Syntax**: `prisma-cli export <project-dir> --out <file> [--format <pdf|vector_pdf|png|xlsx|pptx|csv>] [--page <id>] [--table <name>] [--visual <id>] [--scale <number>] [--overwrite] [--json] [--root <dir>]`
- **Registry ID**: `export.run` (`Effect::Write`, `Permission::Write`, `Confirmation::None`)
- **Options**:
  - `--out <file>` (required): Output path.
  - `--format <fmt>` (default `"pdf"`): One of `pdf`, `vector_pdf`, `png`, `xlsx`, `pptx`, `csv`.
  - `--page <id>` (default: first page in report): Target page for `pdf`, `vector_pdf`, `png`, `pptx`, or visual `xlsx`/`csv`.
  - `--table <name>`: Table name or id (supported by `csv` and `xlsx`).
  - `--visual <id>`: Visual id (supported by `csv` and `xlsx`).
  - `--scale <number>` (default `1.0`): Render scale for `pdf`, `vector_pdf`, and `png`.
  - `--overwrite` (default `false`): Replace existing destination file.
- **Restrictions**:
  - `csv` requires either `--table <name>` or `--visual <id>`.
  - `pptx` exports exactly one page (the named `--page`, or the first page).
  - `xlsx` without `--table` or `--visual` exports every complete, visible, non-slicer, non-static query visual across all pages.
  - Fails with exit code `2` if the destination exists and `--overwrite` is not set.
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json export ./my_proj --format pdf --out ./report.pdf --overwrite
  ```

### 9. `refresh`

- **Syntax**: `prisma-cli refresh <project-dir> [--json] [--root <dir>]`
- **Registry ID**: `source.refresh` (`Effect::Write`, `Permission::Write`, `Confirmation::None`)
- **Behavior**: Iterates over every table in the model, reloads its dataset from its recorded `TableSource` via `read_source_arrow`, attaches the refreshed datasets, and saves the project. Returns `{ refreshed: <count> }`.
- **Errors**: Refuses with exit code `2` if any table has no recorded `TableSource` (`table '<name>' has no source`).
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json refresh ./my_proj
  ```

### 10. `export-obid`

- **Syntax**: `prisma-cli export-obid <project-dir> --out <file.obid> [--timestamp <iso8601>] [--json] [--root <dir>]`
- **Options**: `--out <file.obid>` (required), `--timestamp <iso8601>` (default `"2026-12-06T00:00:00Z"`).
- **Behavior**: Calls `bi_project::export_project_to_obid` to write a self-contained `.obid` archive (local-only draft format; see [OBID CLI and MCP](../../obid/cli-and-mcp/)).
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json export-obid ./my_proj --out ./model.obid
  ```

### 11. `import-obid`

- **Syntax**: `prisma-cli import-obid <file.obid> --dest <dir> [--json] [--root <dir>]`
- **Positional Arguments**: `<file.obid>` (required).
- **Options**: `--dest <dir>` (required).
- **Behavior**: Calls `bi_project::import_obid_to_project` and returns `{ project, report }`.
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json import-obid ./model.obid --dest ./imported_proj
  ```

### 12. `export-pbip`

- **Syntax**: `prisma-cli export-pbip <project-dir> --out <dir> [--policy <policy.json>] [--timestamp <iso8601>] [--audit-log <file.jsonl>] [--json] [--root <dir>]`
- **Options**:
  - `--out <dir>` (required): Output directory for PBIP + PBIR + TMDL files.
  - `--policy <policy.json>` (optional): Path to a serialized `bi_project::ExportSecurityPolicy`. When provided, runs `export_pbip_restricted`.
  - `--timestamp <iso8601>` (default `"2026-12-06T00:00:00Z"`): Used with `--policy`.
  - `--audit-log <file.jsonl>` (default `<project-dir>/journal/export_audit.jsonl`): Used with `--policy`.
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json export-pbip ./my_proj --out ./pbip_out
  ```

### 13. `export-pbit`

- **Syntax**: `prisma-cli export-pbit <project-dir> --out <file.pbit> [--json] [--root <dir>]`
- **Options**: `--out <file.pbit>` (required).
- **Behavior**: Calls `bi_project::export_pbit_archive` to produce a zero-data `.pbit` template archive.
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json export-pbit ./my_proj --out ./template.pbit
  ```

### 14. `snapshot`

- **Syntax**: `prisma-cli snapshot <project-dir> [--message <text>] [--timestamp <iso8601>] [--json] [--root <dir>]`
- **Options**: `--message <text>` (default `"snapshot"`), `--timestamp <iso8601>` (default `"2026-12-06T00:00:00Z"`).
- **Behavior**: Calls `bi_project::commit_cas_snapshot` to record an incremental deduplicated Content-Addressed Storage (CAS) revision and returns the serialized revision metadata.
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json snapshot ./my_proj --message "Before model refactor"
  ```

### 15. `restore-snapshot`

- **Syntax**: `prisma-cli restore-snapshot <project-dir> --revision <id> [--timestamp <iso8601>] [--json] [--root <dir>]`
- **Options**: `--revision <id>` (required), `--timestamp <iso8601>` (default `"2026-12-06T00:00:00Z"`).
- **Behavior**: Calls `bi_project::restore_cas_revision` to non-destructively restore a prior revision as a new revision entry.
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json restore-snapshot ./my_proj --revision rev-0001
  ```

### 16. `validate-model`

- **Syntax**: `prisma-cli validate-model <project-dir> [--json] [--root <dir>]`
- **Behavior**: Opens the session, runs `bi_domain::validate_model` and `bi_domain::build_dependency_graph`. If `validation.valid` is `false`, returns a `DomainError::Semantic` error and exits with code `2`.
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json validate-model ./my_proj
  ```

### 17. `test-measures`

- **Syntax**: `prisma-cli test-measures <project-dir> --spec <assertions.json> [--json] [--root <dir>]`
- **Options**: `--spec <assertions.json>` (required) — JSON array of assertion objects:
  ```json
  [
    { "measure": "TotalSales", "expected_scalar": 175.0, "tolerance": 0.0001 }
  ]
  ```
  (`tolerance` is optional and defaults to `1e-4`).
- **Behavior**: Evaluates each measure in scalar context (`dimension: None`) and checks `|(actual - expected)| <= tolerance`. If one or more assertions fail, exits with code `2` (`DomainError::Semantic`); otherwise returns `{ passed, failed: 0, results }`.
- **Example**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json test-measures ./my_proj --spec ./assertions.json
  ```

## Related Pages

- [CLI Overview](./)
- [Command Registry](../command-registry/)
- [prisma-mcp Reference](../mcp/prisma-mcp/)
