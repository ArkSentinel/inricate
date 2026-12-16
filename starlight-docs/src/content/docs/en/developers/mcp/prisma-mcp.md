---
title: prisma-mcp Tool Reference
description: Complete reference for all 11 prisma-mcp tools, JSON-RPC methods, input/output schemas, policy gates, and implementation notes.
sidebar:
  label: prisma-mcp
---

`prisma-mcp` (`Applications/Prisma/apps/mcp/src/main.rs`) exposes 11 tools over newline-delimited JSON-RPC 2.0 on `stdin`/`stdout`. All tools are backed by `prisma_command_registry()` for parameter validation and access-gate enforcement.

## CLI Invocation

```bash
./Applications/Prisma/target/debug/prisma-mcp --enable [--read-write] [--audit-log <path>] [--root <dir>]
```

| Flag | Default | Description |
|---|---|---|
| `--enable` | Off (exits `2` if omitted) | Required opt-in flag to start the stdio loop. |
| `--read-write` | Off (`McpPolicy::ReadOnly`) | Enables `McpPolicy::ReadWrite`. |
| `--audit-log <path>` | `journal/mcp-audit.jsonl` | Append-only JSONL audit file path. |
| `--root <dir>` | None (unconfined) | Canonical root directory confining `project_dir`, `path`, and `out`. |

## JSON-RPC Methods and Error Codes

| Method | Description |
|---|---|
| `initialize` | Returns `{ protocolVersion: "2024-11-05", serverInfo: { name: "prisma-mcp", version: "0.1.0" }, policy: "read_only" \| "read_write" }`. |
| `tools/list` | Returns `{ tools: [...] }` for the 11 exposed tools, including `name`, `access`, `commandId`, `description`, `inputSchema`, `readOnlyHint`, and `confirmation`. |
| `tools/call` | Dispatches `{ name, arguments }` through policy checks, `prisma_command_registry().validate()`, path confinement, execution, and audit logging. |

| Error Code | Constant | Condition |
|---|---|---|
| `-32001` | `ERR_POLICY_DENIED` | Mutation attempted under `McpPolicy::ReadOnly` (including `export_csv` with `out`), or insufficient permission/confirmation. |
| `-32601` | — | Unknown JSON-RPC `method`. |
| `-32602` | `ERR_INVALID_PARAMS` | Unknown tool name, missing/unknown/invalid parameter, workspace root escape, or `DomainError` during execution. |
| `-32700` | `ERR_PARSE` | Invalid JSON request, line exceeding `4 MiB`, or invalid UTF-8. |

## Tool Matrix (11 Tools)

| Tool Name | Accepted Alias | Command ID | Access | `McpPolicy::ReadOnly` |
|---|---|---|---|---|
| `project_info` | `project.info` | `project.info` | Read | Allowed |
| `query_model` | `query.evaluate` | `query.evaluate` | Read | Allowed |
| `export_csv` | `export.csv` | `export.csv` | Read (inline) / Write (with `out`) | Inline allowed; `out` denied (`-32001`) |
| `import_csv` | `table.import` | `table.import` | Write | Denied (`-32001`) |
| `import_json` | `table.import` | `table.import` | Write | Denied (`-32001`) |
| `add_measure` | `measure.add` | `measure.add` | Write | Denied (`-32001`) |
| `snapshot` | `project.snapshot` | `project.snapshot` | Write | Denied (`-32001`) |
| `restore_snapshot` | `project.restore_snapshot` | `project.restore_snapshot` | Write | Denied (`-32001`) |
| `export_obid` | `interop.export_obid` | `interop.export_obid` | Write | Denied (`-32001`) |
| `export_pbip` | `interop.export_pbip` | `interop.export_pbip` | Write | Denied (`-32001`) |
| `export_pbit` | `interop.export_pbit` | `interop.export_pbit` | Write | Denied (`-32001`) |

---

## Tool Specifications

### 1. `project_info`

- **Access**: `read` (`readOnlyHint: true`)
- **Input Schema**:
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir"],
    "properties": {
      "project_dir": { "type": "string" }
    }
  }
  ```
- **Output**: `{ "id", "name", "tables", "measures", "pages", "document_digest", "table_status": [{ "table", "source", "sidecar", "readable", "reason"? }] }`.
- **Behavior**: Opens the project without failing on unreadable datasets, reporting per-table readability diagnostics in `table_status`.

### 2. `query_model`

- **Access**: `read` (`readOnlyHint: true`)
- **Input Schema** (published by `query.evaluate`):
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir"],
    "properties": {
      "project_dir": { "type": "string" },
      "measure": { "type": "string" },
      "formula": { "type": "string" },
      "dimension": { "type": "string" }
    }
  }
  ```
- **Output**: `{ "rows": [{ "values": ["<string>", ...] }] }`.
- **Current Handler Limitation (`measure`-only)**: Although `tools/list` exposes the shared `query.evaluate` schema (`measure?`, `formula?`, `dimension?`), `prisma-mcp`'s `dispatch_tool` handler currently reads **only `measure`** (returning `-32602` `"missing \`measure\`"` if omitted) and evaluates a scalar query (`dimension: None`). Ad-hoc `formula` and grouped `dimension` execution are supported in `prisma-cli query`, not yet in `prisma-mcp`.

### 3. `export_csv`

- **Access**: `read; write when \`out\` is supplied` (`readOnlyHint: true` in registry; enforced explicitly in `dispatch_tool`).
- **Input Schema**:
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir"],
    "properties": {
      "project_dir": { "type": "string" },
      "table": { "type": "string" },
      "visual": { "type": "string" },
      "page": { "type": "string" },
      "out": { "type": "string" },
      "overwrite": { "type": "boolean" }
    }
  }
  ```
- **Policy Rule**:
  - When `out` is **omitted**, `export_csv` runs under `McpPolicy::ReadOnly` and returns CSV text inline: `{ "table" | "visual", "csv": "...", "rows": <int> }`.
  - When `out` is **supplied**, `McpPolicy::ReadOnly` denies the call with `-32001` (`ERR_POLICY_DENIED`). Under `McpPolicy::ReadWrite`, `out` is confined to `--root`, existing files are refused unless `overwrite: true`, and the tool returns `{ "table" | "visual", "out": "...", "rows": <int> }`.
- **Restrictions**: Either `table` or `visual` must be supplied. If `visual` is used without `page`, the first page of the report is selected.

### 4. `import_csv`

- **Access**: `write` (`readOnlyHint: false`, requires `--read-write`)
- **Effective Arguments**: `{ project_dir, path, table }` (required).
- **Schema Note**: `tools/list` publishes the underlying `table.import` schema (including `format`), but `resolve_mcp_command` rejects a caller-supplied `format` key on `import_csv` (`unknown parameter 'format' for command 'import_csv'`) and injects `"format": "csv"` internally. Calling the alias `table.import` directly accepts `format: "csv" | "parquet" | "json"`.
- **Output**: `{ "table": "<name>", "rows": <int> }`.

### 5. `import_json`

- **Access**: `write` (`readOnlyHint: false`, requires `--read-write`)
- **Effective Arguments**: `{ project_dir, path, table }` (required).
- **Schema Note**: Same behavior as `import_csv`, injecting `"format": "json"` and rejecting an explicit `format` argument when invoked as `import_json`.
- **Output**: `{ "table": "<name>", "rows": <int> }`.

### 6. `add_measure`

- **Access**: `write` (`readOnlyHint: false`, requires `--read-write`)
- **Input Schema**:
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir", "name", "formula"],
    "properties": {
      "project_dir": { "type": "string" },
      "name": { "type": "string" },
      "formula": { "type": "string" },
      "home_table": { "type": "string" },
      "format": { "type": "string" }
    }
  }
  ```
- **Behavior**: Opens the project for authoring (`open_app_for_authoring`, preserving unreadable tables without rewriting them), applies `Command::AddMeasure`, and saves the bundle. Note that `dispatch_tool` currently reads `name` and `formula` (`Measure::new(mid, name, formula)`).
- **Output**: `{ "measure": "<name>" }`.

### 7. `snapshot`

- **Access**: `write` (`readOnlyHint: false`, requires `--read-write`)
- **Input Schema**:
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir"],
    "properties": {
      "project_dir": { "type": "string" },
      "timestamp": { "type": "string" },
      "message": { "type": "string" }
    }
  }
  ```
- **Defaults**: `timestamp` defaults to `"2026-12-06T00:00:00Z"`; `message` defaults to `"mcp snapshot"`.
- **Output**: Serialized `CasRevision` JSON object.

### 8. `restore_snapshot`

- **Access**: `write` (`readOnlyHint: false`, requires `--read-write`)
- **Input Schema**:
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir", "revision_id"],
    "properties": {
      "project_dir": { "type": "string" },
      "revision_id": { "type": "string" },
      "timestamp": { "type": "string" }
    }
  }
  ```
- **Defaults**: `timestamp` defaults to `"2026-12-06T00:00:00Z"`.
- **Output**: Serialized `CasRevision` JSON object for the newly created restoration revision.

### 9. `export_obid`

- **Access**: `write` (`readOnlyHint: false`, requires `--read-write`)
- **Input Schema**:
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir", "out"],
    "properties": {
      "project_dir": { "type": "string" },
      "out": { "type": "string" },
      "timestamp": { "type": "string" }
    }
  }
  ```
- **Defaults**: `timestamp` defaults to `"2026-12-06T00:00:00Z"`.
- **Output**: Serialized `bi_project` OBID export report JSON object.

### 10. `export_pbip`

- **Access**: `write` (`readOnlyHint: false`, requires `--read-write`)
- **Input Schema**:
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir", "out"],
    "properties": {
      "project_dir": { "type": "string" },
      "out": { "type": "string" }
    }
  }
  ```
- **Output**: Serialized `bi_project` PBIP export report JSON object.

### 11. `export_pbit`

- **Access**: `write` (`readOnlyHint: false`, requires `--read-write`)
- **Input Schema**:
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir", "out"],
    "properties": {
      "project_dir": { "type": "string" },
      "out": { "type": "string" }
    }
  }
  ```
- **Output**: Serialized `bi_project` PBIT export report JSON object.

## Executable Session Example

```bash
printf '%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize"}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' \
  '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"project_info","arguments":{"project_dir":"./my_proj"}}}' \
  | ./Applications/Prisma/target/debug/prisma-mcp --enable --root .
```

## Related Pages

- [MCP Architecture](../)
- [Command Registry](../../command-registry/)
- [prisma-cli Reference](../../cli/prisma-cli/)
