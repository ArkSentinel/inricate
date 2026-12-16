---
title: APIs Públicas, Crates Internos y C ABI
description: Límite de estabilidad entre crates Rust públicos (publish = true), crates internos del workspace (publish = false) y la interfaz C ABI bi-ui-ffi.
sidebar:
  label: APIs y SDK
---

Los espacios de trabajo de Decode BI e Inricate aplican un límite estricto entre **crates de API pública** (`publish = true`) y **crates internos de implementación** (`publish = false`). Únicamente los crates públicos mantienen compromisos de compatibilidad semántica (`semver`) y garantías `#![deny(missing_docs)]`; los crates internos pueden cambiar sin previo aviso entre compilaciones.

```mermaid
flowchart TB
    subgraph Public ["Crates Públicos (publish = true)"]
        BID["bi-domain"]
        BIV["bi-visuals"]
        GS["graphics-scene"]
        BIV --> BID
        BIV --> GS
    end
    subgraph Internal ["Crates Internos (publish = false)"]
        APP["bi-application"] --> BID
        FFI["bi-ui-ffi (C ABI, ABI_VERSION = 1)"] --> APP
        FFI --> BIV
        CLI["prisma-cli / prisma-mcp"] --> APP
        RAV["bi-ravel-adapter -> ravel-engine"]
        ETL["bi-transform / etl-*"]
        LIBS["Libraries/*"]
    end
```

## Crates Públicos (`publish = true`)

| Crate | Ruta | Descripción | Garantías Clave de Estabilidad |
|---|---|---|---|
| `bi-domain` | `Applications/Prisma/crates/bi-domain` | Modelo puro del documento, modelo semántico, consultas, filtros, segmentadores, agrupaciones, parámetros what-if, validación (`validate_model`, `build_dependency_graph`) y taxonomía de errores (`DomainError`). | `#![forbid(unsafe_code)]`, `#![deny(missing_docs)]`, cero dependencias de UI, motor o E/S (`iced`, `ravel`, `arrow`, `tokio`). |
| `bi-visuals` | `Applications/Prisma/crates/bi-visuals` | Conformación visual pura, escalas, disposición, capas analíticas (`analytics`), chrome, minigráficos, mapas y generación de `Scene` en coordenadas lógicas. | `#![forbid(unsafe_code)]`, `#![deny(missing_docs)]`, depende únicamente de `bi-domain`, `graphics-scene` y `thiserror`. |
| `graphics-scene` | `Engines/Graphics/crates/graphics-scene` | Grafo de escena puro del motor gráfico (`Scene`, `Mark`, `Axis`, `Scale`, transformaciones estadísticas, coropletas/clústeres GIS y detección espacial `SpatialGrid`). | `#![forbid(unsafe_code)]`, `#![deny(missing_docs)]`, sin dependencias de E/S ni toolkits de ventana. |

### Política Semver (`bi-domain` y `bi-visuals`)

Tal como se documenta en `Applications/Prisma/docs/architecture/ARCHITECTURE.md` ("API surface"):

- **Patch**: Solo correcciones de errores y actualizaciones de documentación; ningún elemento `pub` se añade, elimina, renombra ni cambia de tipo.
- **Minor**: Añade elementos; mientras el producto está en `0.x` (`0.1.0`), puede remodelar o eliminar elementos (`0.1` a `0.2` antes de `1.0`).
- **Major**: Cambios incompatibles de semántica o estructura. Un cambio en el significado de un elemento existente nunca es un patch.

## Crates Internos del Workspace (`publish = false`)

### Crates Internos de Decode BI (`Applications/Prisma`)

| Crate | Propósito |
|---|---|
| `bi-application` | `AppSession`, `History` (`DEFAULT_HISTORY_LIMIT = 100`), 63 variantes de `Command` y `prisma_command_registry()` (22 comandos). |
| `bi-ui-ffi` | `cdylib` + `rlib` C ABI consumida por el shell nativo macOS Swift (`ABI_VERSION: u32 = 1`). |
| `bi-connectors` | Ingesta Arrow/Parquet/CSV/JSON/SQLite/Excel y persistencia de sidecars. |
| `bi-project` | Persistencia transaccional de paquetes `.prisma`, snapshots CAS e interoperabilidad OBID/PBIP/PBIT/TMDL/BIM. |
| `bi-query` | Coordinador concurrente de consultas y seguimiento de generaciones. |
| `bi-ravel-adapter` | Capa de traducción entre `bi-domain` y `ravel-engine`. |
| `bi-render` | Backends de exportación ráster, PDF, PDF vectorial, XLSX y PPTX. |
| `bi-transform` | Grafo de transformación estilo M y adaptador de ejecución Arrow. |
| `bi-jobs`, `bi-observability`, `bi-ui` | Runtime de trabajos Tokio, registro redactado / paquetes de soporte y componentes UI Iced. |
| `prisma-desktop`, `prisma-cli`, `prisma-mcp` | Binarios de aplicación. |

### Motores y Bibliotecas de Soporte (`publish = false`)

- **Ravel (`Engines/Ravel`, crate `ravel-engine`)**: `publish = false` (según ADR 0019 de Ravel). Expone el módulo de biblioteca Rust `ravel` (`Model`, `Table`, `Filter`, `Value`, `parse`, `evaluate`) internamente a consumidores del workspace y al binario CLI `ravel`.
- **ETL (`Engines/ETL`)**: `etl-connectors`, `etl-transform` y `etl-cli` declaran todos `publish = false`.
- **Espacios de Trabajo de Soporte (`Libraries/*`)**: `Libraries/AI` (`agent-runtime`, `ai-core`, `ai-providers`), `Libraries/Agent` (`command-registry`, `confined-roots`, `mcp-framework`, `session-management`), `Libraries/Security` (`inricate-security`, `inricate-observability`), `Libraries/Licensing`, `Libraries/Persistence` y `Libraries/ResourceManagement` declaran todos `publish = false` en la raíz de su workspace.
- **OBID (`Libraries/obid`)**: Workspace independiente en borrador local (`obid-core`, `obid-validator`, `obid-cli`, `obid-mcp`), `0.1.0-draft`.

## Límite C ABI (`bi-ui-ffi`)

`bi-ui-ffi` (`Applications/Prisma/crates/bi-ui-ffi/src/lib.rs`) es el **único** crate en el workspace de Decode BI que permite `unsafe_code` (`#![allow(unsafe_code)]`), acotado estrictamente al marshaling de punteros C FFI.

### Reglas del Contrato ABI

1. **Manejador Opaco de Sesión**: Swift posee `*mut V2Session` creado por `prisma_v2_session_new` y debe destruirlo con `prisma_v2_session_free`.
2. **Cadenas JSON UTF-8**: Los argumentos y respuestas cruzan como cadenas JSON UTF-8 `*const c_char` / `*mut c_char`. Toda cadena devuelta desde Rust (`CString::into_raw`) debe liberarse mediante `prisma_v2_string_free` o `prisma_string_free`.
3. **Búferes Binarios de Escena**: La transferencia de escenas de alta frecuencia utiliza `PrismaBinaryBuf` (`PRSC` magic, `PRSC_VERSION`), liberado con `prisma_v2_bin_free` o `prisma_v2_bin_free_parts`.
4. **Handshake de Versión**: `prisma_v2_abi_version()` devuelve `ABI_VERSION` (`1`); los shells con versión distinta rechazan iniciar.
5. **Contención de Pánicos**: Los puntos de entrada capturan desenrollados (`unwind`) y devuelven errores JSON estructurados en lugar de propagar pánicos a través de la C ABI.

### Familias Principales de la Superficie FFI

- **Sesión, Modelo y Renderizado**: `prisma_v2_session_new`, `prisma_v2_execute_command`, `prisma_v2_undo`, `prisma_v2_redo`, `prisma_v2_document_snapshot`, `prisma_v2_render_visual_scene`, `prisma_v2_render_scene_bin`, `prisma_v2_validate_formula`.
- **DAX y DirectQuery**: `prisma_v2_execute_dax_query`, `prisma_v2_cancel_dax_query`, `prisma_v2_direct_query_open`, `prisma_v2_direct_query_next`, `prisma_v2_direct_query_cancel`, `prisma_v2_direct_query_close`.
- **Transformaciones y Orígenes**: `prisma_v2_transform_*`, `prisma_v2_sources_*`, `prisma_v2_refresh_*`, `prisma_v2_profile_column`, `prisma_v2_enter_data`.
- **Versionado Pro, Seguridad e Interoperabilidad (`pro_ffi`)**: `prisma_v2_commit_snapshot`, `prisma_v2_restore_snapshot`, `prisma_v2_create_branch`, `prisma_v2_merge_branch`, `prisma_v2_seal_project`, `prisma_v2_open_sealed_project`, `prisma_v2_sign_container`, `prisma_v2_verify_container_signatures`, `prisma_v2_export_obid`/`import_obid`, `prisma_v2_export_pbip`/`import_pbip`, `prisma_v2_export_pbit`/`import_pbit`, `prisma_v2_export_tmdl`/`import_tmdl`, `prisma_v2_export_bim`/`import_bim`.

## Páginas Relacionadas

- [Registro de Comandos](../command-registry/)
- [Resumen de CLI](../cli/)
- [Resumen de MCP](../mcp/)
