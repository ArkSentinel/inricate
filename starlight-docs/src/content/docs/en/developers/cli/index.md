---
title: Command-Line Interfaces (CLI)
description: Overview of the four standalone CLI binaries across Prisma, ETL, Ravel, and OBID.
sidebar:
  label: CLI Overview
---

Four command-line binaries cover headless project automation, standalone Arrow/Parquet data pipelines, clean-room DAX evaluation, and OBID container packaging.

## Binary Matrix

| Binary | Cargo Package | Source | Purpose | Global Flags | Exit Codes |
|---|---|---|---|---|---|
| `prisma-cli` | `prisma-cli` | `Applications/Prisma/apps/cli/src/main.rs` | 17 commands over `AppSession` (projects, imports, transforms, DAX queries, exports, CAS snapshots, model validation, measure tests, OBID/PBIP/PBIT interop) | `--json`, `--root <dir>` | `0`, `2`, `3` |
| `etl-cli` | `etl-cli` | `Engines/ETL/crates/etl-cli/src/main.rs` | Single pipeline command converting CSV, NDJSON/JSON, or SQLite into Parquet with optional filter, projection, and group/aggregate steps | None | `0`, `1` |
| `ravel` | `ravel-engine` | `Engines/Ravel/src/main.rs` | Standalone DAX expression evaluator (CLI flag or stdin) and `.rvpm` semantic project manipulation | None | `0`, `1`, `2` |
| `obid` (draft) | `obid-cli` | `Libraries/obid/crates/obid-cli/src/main.rs` | Local-only draft CLI for `validate`, `inspect`, `pack`, and `unpack` on `.obid` archives and directories | None (positional args only) | `0`, `1`, `2` |

## Choosing the Right Binary

- Use [prisma-cli](./prisma-cli/) when automating full Prisma project bundles (`manifest.json`, Arrow/Parquet sidecars, transform graphs, CAS revisions, report exports, or PBIP/PBIT/OBID conversions) under [CommandRegistry](../command-registry/) validation and workspace `--root` confinement.
- Use [etl-cli](./etl-cli/) for lightweight standalone ingestion and transformation of CSV, NDJSON, or SQLite tables directly to Parquet without creating a Prisma project.
- Use [ravel](./ravel-cli/) for direct DAX expression evaluation, DataFusion-backed grouping benchmarks, or `.rvpm` engine-level project testing.
- Use [obid](../../obid/cli-and-mcp/) when validating, inspecting, packing, or unpacking standalone `.obid` containers (local-only draft).

## Prebuilt Workspace Binaries

For the anchored commits in `Documentation/SOURCE_VERSIONS.json`, debug binaries are located at:

- `./Applications/Prisma/target/debug/prisma-cli`
- `./Engines/ETL/target/debug/etl-cli`
- `./Engines/Ravel/target/debug/ravel`
