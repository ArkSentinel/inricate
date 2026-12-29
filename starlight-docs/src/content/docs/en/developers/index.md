---
title: Developer Reference
description: Automation surfaces, CLIs, MCP servers, shared command registry, and Rust/C ABI crate boundaries across the Prisma V1.0 ecosystem.
sidebar:
  label: Overview
---

The Prisma V1.0 ecosystem exposes headless command-line tools, local stdio Model Context Protocol (MCP) servers, a unified typed command catalog, and explicit Rust and C ABI integration boundaries. Every automation surface delegates domain validation and query execution to the core libraries rather than re-implementing business rules.

```mermaid
flowchart TB
    CLI["prisma-cli (17 commands)"] --> REG["prisma_command_registry() (22 commands)"]
    MCP["prisma-mcp (11 tools, stdio JSON-RPC 2.0)"] --> REG
    GUI["Desktop Shells (Iced / macOS Swift via bi-ui-ffi)"] --> APP["bi-application (AppSession + 63 Command variants)"]
    REG --> APP
    APP --> DOM["bi-domain (publish = true)"]
    APP --> RAV["bi-ravel-adapter -> ravel-engine"]
    APP --> ETL["bi-transform / bi-connectors"]
```

## Automation and Integration Surfaces

| Surface | Entry Point | Scope | Reference |
|---|---|---|---|
| Command-Line Interfaces | `prisma-cli`, `etl-cli`, `ravel`, `obid` (draft) | Headless project workflows, standalone ETL pipelines, DAX/model evaluation, and OBID container tools | [CLI Overview](cli/) |
| Model Context Protocol | `prisma-mcp`, `obid-mcp` (draft) | Local stdio JSON-RPC 2.0 (`2024-11-05`) tool servers with opt-in activation and audit logging | [MCP Overview](mcp/) |
| Shared Command Catalog | `CommandRegistry<S>`, `prisma_command_registry()` | Single schema, parameter validator, and 3-gate access policy shared across surfaces | [Command Registry](command-registry/) |
| Public Crates and C ABI | `bi-domain`, `bi-visuals`, `graphics-scene`, `bi-ui-ffi` | Publicly versioned Rust crates (`publish = true`) versus internal workspace crates (`publish = false`) and C ABI | [APIs and SDK](apis-and-sdk/) |

## Hands-On CLI Tutorials

Step-by-step command-line tutorials for `prisma-cli`, `ravel`, and `etl-cli` live in [CLI Automation Tutorials](tutorials/). They cover project initialization, CSV import, star schemas, ETL pipelines, inventory/HR analytics, and time-intelligence DAX queries.

> For end-user guides built around the Decode BI macOS app, see the [user tutorials](../tutorials/).

## Machine-Readable Catalogs

All CLI and MCP metadata documented in this section is mirrored in machine-readable JSON catalogs under `Documentation/catalogs/`:

- `Documentation/catalogs/cli-commands.json`: Structured inventory for `prisma-cli`, `etl-cli`, `ravel`, and `obid` (draft).
- `Documentation/catalogs/mcp-tools.json`: Structured inventory for `prisma-mcp` and `obid-mcp` (draft).

## Security and Local-Only Guarantees

- **Opt-in MCP execution**: `prisma-mcp` refuses to start unless `--enable` is explicitly passed, defaults to `McpPolicy::ReadOnly`, and never opens TCP listening sockets.
- **Workspace root confinement**: Both `prisma-cli` and `prisma-mcp` accept `--root <dir>` to canonicalize and confine file paths, rejecting `..` traversal and paths outside the workspace root.
- **Redacted audit trails**: `prisma-mcp` writes JSONL entries to `journal/mcp-audit.jsonl` (or `--audit-log <path>`) with home-directory paths redacted via `bi_observability::redact`.
- **OBID draft notice**: `obid` and `obid-mcp` belong to the local-only `0.1.0-draft` OBID specification; see OBID CLI and MCP Server.
