---
title: Model Context Protocol (MCP) Architecture
description: Architecture, stdio JSON-RPC 2.0 transport, opt-in policy, root confinement, and audit redaction for prisma-mcp and obid-mcp.
sidebar:
  label: MCP Overview
---

The workspace includes two standalone stdio MCP servers implementing JSON-RPC 2.0 (`protocolVersion: "2024-11-05"`):

1. **`prisma-mcp`** (`Applications/Prisma/apps/mcp/src/main.rs`): Exposes 11 BI project tools over `bi_application::AppSession` and `prisma_command_registry()`.
2. **`obid-mcp`** (`Libraries/obid/crates/obid-mcp/src/main.rs`, local-only draft): Exposes `obid.validate` and `obid.inspect` over `obid-core` and `obid-validator`. See [OBID CLI and MCP Server](../../obid/cli-and-mcp/).

## Transport and Protocol Sequence

`prisma-mcp` uses **newline-delimited JSON-RPC 2.0 over `stdin`/`stdout`**. It never opens TCP ports or HTTP listeners.

```mermaid
sequenceDiagram
    participant Client as MCP Client
    participant Server as prisma-mcp (stdio)
    participant Reg as prisma_command_registry()
    participant Audit as journal/mcp-audit.jsonl

    Client->>Server: {"jsonrpc":"2.0","id":1,"method":"initialize"}
    Server-->>Client: {"jsonrpc":"2.0","id":1,"result":{"protocolVersion":"2024-11-05","policy":"read_only",...}}
    Client->>Server: {"jsonrpc":"2.0","id":2,"method":"tools/list"}
    Server-->>Client: {"jsonrpc":"2.0","id":2,"result":{"tools":[...]}}
    Client->>Server: {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"import_csv","arguments":{...}}}
    Server->>Reg: validate(cmd_id, args, access)
    Reg-->>Server: ReadOnlyDenied (if McpPolicy::ReadOnly)
    Server->>Audit: Append redacted AuditEntry
    Server-->>Client: {"jsonrpc":"2.0","id":3,"error":{"code":-32001,"message":"..."}}
```

### Line Framing and Limits

- `read_bounded_line` enforces `MAX_STDIN_LINE_BYTES = 4 * 1024 * 1024` (4 MiB). Oversized lines or invalid UTF-8 produce JSON-RPC `-32700` (`ERR_PARSE`) without crashing or buffering unbounded memory.
- Blank lines are skipped.

## Security Model

### 1. Opt-In Activation (`--enable`)

`prisma-mcp` is disabled by default. Invoking `prisma-mcp` without `--enable` immediately prints an error to `stderr` and exits with code `2`:

```text
prisma-mcp is disabled by default; pass --enable to start stdio server
```

### 2. Policy Enforcement (`McpPolicy::ReadOnly` vs `McpPolicy::ReadWrite`)

| CLI Flag | Policy | `Access` Context | Behavior |
|---|---|---|---|
| *(default)* | `McpPolicy::ReadOnly` (`"read_only"`) | `Access::read_only()` | Only read tools run. Write tools and `export_csv` with an `out` path are rejected with `-32001` (`ERR_POLICY_DENIED`). |
| `--read-write` | `McpPolicy::ReadWrite` (`"read_write"`) | `Access::read_write()` | Permits read tools and write tools with `Permission::Write` and `Confirmation::None`. Does **not** grant `Permission::Admin` or `Confirmation::Required`. |

### 3. Workspace Root Confinement (`--root <dir>`)

When `--root <dir>` is passed, `confine_to_root` canonicalizes `<dir>` and resolves every `project_dir`, `path` (import source), and `out` (export target):

- Relative paths are joined onto the canonicalized root.
- Non-existent destination paths are resolved lexically against the nearest existing canonicalized ancestor; `..` traversal segments are unconditionally rejected (`parent traversal '..' is not allowed`).
- Any resolved path that does not satisfy `resolved.starts_with(&canon_root)` fails with `path escapes workspace root` (`-32602`).

### 4. Redacted Audit Logging (`--audit-log <path>`)

Every `tools/call` invocation appends one JSON line to `journal/mcp-audit.jsonl` (or the path given to `--audit-log <path>`):

```json
{"tool":"import_csv","policy":"read_only","project":"~/projects/demo","outcome":"denied","reason":"write command `table.import` is not allowed in read-only mode"}
```

- `project` is passed through `bi_observability::redact` (which delegates to `inricate_observability::redact`, replacing the user's home directory prefix with `~`).
- `reason` is passed through `redact_paths_in_text`, which detects path-like tokens (Unix `/...`, `~/...`, Windows drive/UNC paths, relative multi-segment paths) and redacts home prefixes before writing to disk.

## Relationship to `Libraries/Agent/crates/mcp-framework`

> **Implementation Note:** Although `Libraries/Agent/crates/mcp-framework` provides a generic `Server`, `Policy`, `StdioTransport`, and optional `HttpTransport` over `command-registry` and `confined-roots`, **`prisma-mcp` does not depend on `mcp-framework`**. Inspecting `Applications/Prisma/apps/mcp/Cargo.toml` confirms that `prisma-mcp` depends directly on `command-registry`, `bi-application`, `bi-project`, `bi-connectors`, `bi-domain`, `bi-observability`, and `bi-ravel-adapter`, and implements its own synchronous `main()` stdio loop, `McpPolicy`, `confine_to_root`, and `write_audit` pipeline.

## Related Pages

- [prisma-mcp Tool Reference](./prisma-mcp/)
- [Command Registry](../command-registry/)
- [OBID CLI and MCP Server](../../obid/cli-and-mcp/)
