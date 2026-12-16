---
title: Public APIs, Internal Crates, and C ABI
description: Stability boundary between public Rust crates (publish = true), internal workspace crates (publish = false), and the bi-ui-ffi C ABI.
sidebar:
  label: APIs and SDK
---

The Decode BI and Inricate workspaces enforce a strict boundary between **public API crates** (`publish = true`) and **internal implementation crates** (`publish = false`). Only public crates carry semver compatibility promises and `#![deny(missing_docs)]` guarantees; internal crates may change without notice between builds.

```mermaid
flowchart TB
    subgraph Public ["Public Crates (publish = true)"]
        BID["bi-domain"]
        BIV["bi-visuals"]
        GS["graphics-scene"]
        BIV --> BID
        BIV --> GS
    end
    subgraph Internal ["Internal Crates (publish = false)"]
        APP["bi-application"] --> BID
        FFI["bi-ui-ffi (C ABI, ABI_VERSION = 1)"] --> APP
        FFI --> BIV
        CLI["prisma-cli / prisma-mcp"] --> APP
        RAV["bi-ravel-adapter -> ravel-engine"]
        ETL["bi-transform / etl-*"]
        LIBS["Libraries/*"]
    end
```

## Public Crates (`publish = true`)

| Crate | Path | Description | Key Stability Guarantees |
|---|---|---|---|
| `bi-domain` | `Applications/Prisma/crates/bi-domain` | Pure document model, semantic model, queries, filters, slicers, grouping, what-if parameters, validation (`validate_model`, `build_dependency_graph`), and error taxonomy (`DomainError`). | `#![forbid(unsafe_code)]`, `#![deny(missing_docs)]`, zero UI/engine/I/O dependencies (`iced`, `ravel`, `arrow`, `tokio`). |
| `bi-visuals` | `Applications/Prisma/crates/bi-visuals` | Pure visual shaping, scales, layout, analytic overlays (`analytics`), chrome, sparklines, maps, and `Scene` production in logical coordinates. | `#![forbid(unsafe_code)]`, `#![deny(missing_docs)]`, depends only on `bi-domain`, `graphics-scene`, and `thiserror`. |
| `graphics-scene` | `Engines/Graphics/crates/graphics-scene` | Pure graphics engine scene graph (`Scene`, `Mark`, `Axis`, `Scale`, statistical transforms, GIS choropleth/cluster shaping, spatial hit-testing `SpatialGrid`). | `#![forbid(unsafe_code)]`, `#![deny(missing_docs)]`, no I/O or host toolkit dependencies. |

### Semver Policy (`bi-domain` and `bi-visuals`)

As documented in `Applications/Prisma/docs/architecture/ARCHITECTURE.md` ("API surface"):

- **Patch**: Bug fixes and documentation updates only; no `pub` item is added, removed, renamed, or re-typed.
- **Minor**: Adds items; while at `0.x` (`0.1.0`), may reshape or remove items (`0.1` to `0.2` before `1.0`).
- **Major**: Breaking semantic or structural changes. A change to the meaning of an existing item is never a patch.

## Internal Workspace Crates (`publish = false`)

### Decode BI Internal Crates (`Applications/Prisma`)

| Crate | Purpose |
|---|---|
| `bi-application` | `AppSession`, `History` (`DEFAULT_HISTORY_LIMIT = 100`), 63 `Command` variants, and `prisma_command_registry()` (22 commands). |
| `bi-ui-ffi` | `cdylib` + `rlib` C ABI consumed by the native macOS Swift shell (`ABI_VERSION: u32 = 1`). |
| `bi-connectors` | Arrow/Parquet/CSV/JSON/SQLite/Excel ingestion and sidecar persistence. |
| `bi-project` | Transactional `.prisma` bundle persistence, CAS snapshots, OBID/PBIP/PBIT/TMDL/BIM interop. |
| `bi-query` | Concurrent query coordinator and generation tracking. |
| `bi-ravel-adapter` | Translation layer between `bi-domain` and `ravel-engine`. |
| `bi-render` | Raster, PDF, vector PDF, XLSX, and PPTX export backends. |
| `bi-transform` | M-style transformation graph and Arrow execution adapter. |
| `bi-jobs`, `bi-observability`, `bi-ui` | Tokio job runtime, redacted logging/support bundles, and Iced UI components. |
| `prisma-desktop`, `prisma-cli`, `prisma-mcp` | Application binaries. |

### Engines and Supporting Libraries (`publish = false`)

- **Ravel (`Engines/Ravel`, crate `ravel-engine`)**: `publish = false` (per Ravel ADR 0019). Exposes the Rust library module `ravel` (`Model`, `Table`, `Filter`, `Value`, `parse`, `evaluate`) internally to workspace consumers and the `ravel` CLI binary.
- **ETL (`Engines/ETL`)**: `etl-connectors`, `etl-transform`, and `etl-cli` all set `publish = false`.
- **Supporting Workspaces (`Libraries/*`)**: `Libraries/AI` (`agent-runtime`, `ai-core`, `ai-providers`), `Libraries/Agent` (`command-registry`, `confined-roots`, `mcp-framework`, `session-management`), `Libraries/Security` (`inricate-security`, `inricate-observability`), `Libraries/Licensing`, `Libraries/Persistence`, and `Libraries/ResourceManagement` all declare `publish = false` at their workspace root.
- **OBID (`Libraries/obid`)**: Independent local-only draft workspace (`obid-core`, `obid-validator`, `obid-cli`, `obid-mcp`), `0.1.0-draft`.

## C ABI Boundary (`bi-ui-ffi`)

`bi-ui-ffi` (`Applications/Prisma/crates/bi-ui-ffi/src/lib.rs`) is the **only** crate in the Decode BI workspace that allows `unsafe_code` (`#![allow(unsafe_code)]`), strictly bounded to C FFI pointer marshaling.

### ABI Contract Rules

1. **Opaque Session Handle**: Swift owns `*mut V2Session` created by `prisma_v2_session_new` and must destroy it with `prisma_v2_session_free`.
2. **UTF-8 JSON Strings**: Arguments and responses cross as `*const c_char` / `*mut c_char` UTF-8 JSON strings. Every string returned from Rust (`CString::into_raw`) must be freed via `prisma_v2_string_free` or `prisma_string_free`.
3. **Binary Scene Buffers**: High-frequency scene transfer uses `PrismaBinaryBuf` (`PRSC` magic, `PRSC_VERSION`) freed via `prisma_v2_bin_free` or `prisma_v2_bin_free_parts`.
4. **Version Handshake**: `prisma_v2_abi_version()` returns `ABI_VERSION` (`1`); mismatched shells refuse to start.
5. **Panic Containment**: Entry points catch unwinds and return structured JSON errors instead of unwinding across the C ABI.

### Main FFI Surface Families

- **Session, Model & Rendering**: `prisma_v2_session_new`, `prisma_v2_execute_command`, `prisma_v2_undo`, `prisma_v2_redo`, `prisma_v2_document_snapshot`, `prisma_v2_render_visual_scene`, `prisma_v2_render_scene_bin`, `prisma_v2_validate_formula`.
- **DAX & DirectQuery**: `prisma_v2_execute_dax_query`, `prisma_v2_cancel_dax_query`, `prisma_v2_direct_query_open`, `prisma_v2_direct_query_next`, `prisma_v2_direct_query_cancel`, `prisma_v2_direct_query_close`.
- **Transforms & Sources**: `prisma_v2_transform_*`, `prisma_v2_sources_*`, `prisma_v2_refresh_*`, `prisma_v2_profile_column`, `prisma_v2_enter_data`.
- **Pro Versioning, Security & Interop (`pro_ffi`)**: `prisma_v2_commit_snapshot`, `prisma_v2_restore_snapshot`, `prisma_v2_create_branch`, `prisma_v2_merge_branch`, `prisma_v2_seal_project`, `prisma_v2_open_sealed_project`, `prisma_v2_sign_container`, `prisma_v2_verify_container_signatures`, `prisma_v2_export_obid`/`import_obid`, `prisma_v2_export_pbip`/`import_pbip`, `prisma_v2_export_pbit`/`import_pbit`, `prisma_v2_export_tmdl`/`import_tmdl`, `prisma_v2_export_bim`/`import_bim`.

## Related Pages

- [Command Registry](../command-registry/)
- [CLI Overview](../cli/)
- [MCP Overview](../mcp/)
