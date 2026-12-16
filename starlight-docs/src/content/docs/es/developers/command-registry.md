---
title: Registro de Comandos y Comandos Deshacibles
description: Arquitectura de CommandRegistry<S>, las tres compuertas de acceso, los 22 comandos de prisma_command_registry() y las 63 variantes deshacibles de Command en bi-application.
sidebar:
  label: Registro de Comandos
---

Decode BI separa la **validación del catálogo de comandos** (compartida por CLI, MCP y superficies de automatización) de la **mutación del documento e historial de deshacer/rehacer** dentro de `bi-application`.

## `CommandRegistry<S>` (`Libraries/Agent/crates/command-registry`)

Definido en `Libraries/Agent/crates/command-registry/src/registry.rs`, `CommandRegistry<S>` es un catálogo tipado que mapea identificadores estables con puntos (como `table.import`) a un `CommandSpec<S>`, un `ParamSchema` analizado y un manejador `fn(&mut S, &Value) -> Result<Value, CommandError>`.

### Gramática Mini-Doc de Parámetros (`ParamSchema`)

Cada `CommandSpec` declara sus parámetros mediante una cadena mini-doc compacta (por ejemplo `{project_dir, format: csv|parquet|json, path, table}`) analizada una sola vez al construir el registro (`schema.rs`):

- `name`: Parámetro requerido de tipo `str` (`string`).
- `name?`: Parámetro opcional (`required = false`).
- `name: <tipo>`: Parámetro tipado (`str|string`, `u64|uint|int`, `number|f64|float`, `bool|boolean`, `array|list`, `object|map`, `any|value|json`, o enumeración cerrada `a|b|c`).
- Las claves desconocidas siempre se rechazan (`additionalProperties: false`). Pasar `Value::Null` equivale a `{}` (solo tiene éxito si no hay parámetros requeridos).

### Tres Compuertas de Acceso (`Access::check`)

Antes de ejecutar cualquier manejador, `CommandRegistry::validate(id, params, access)` valida el esquema de parámetros y evalúa tres compuertas ordenadas en `Access::check` (`spec.rs:261-276`):

```mermaid
flowchart LR
    Call["validate(id, params, access)"] --> Lookup{"¿Existe el ID de comando?"}
    Lookup -- No --> ErrUnknown["CommandError::UnknownCommand"]
    Lookup -- Sí --> Schema{"ParamSchema::validate"}
    Schema -- Falla --> ErrParam["MissingParam / UnknownParam / InvalidParam"]
    Schema -- Pasa --> Gate1{"1. access.read_only && spec.effect.is_write()"}
    Gate1 -- Sí --> ErrRO["CommandError::ReadOnlyDenied"]
    Gate1 -- No --> Gate2{"2. access.permission < spec.permission"}
    Gate2 -- Sí --> ErrPerm["CommandError::PermissionDenied"]
    Gate2 -- No --> Gate3{"3. spec.confirmation.is_required() && !access.confirmed"}
    Gate3 -- Sí --> ErrConf["CommandError::ConfirmationRequired"]
    Gate3 -- No --> Allow["Permitir ejecución"]
```

Constructores predefinidos de `Access`:

- `Access::read_only()`: `permission: Permission::Read`, `confirmed: false`, `read_only: true`.
- `Access::read_write()`: `permission: Permission::Write`, `confirmed: false`, `read_only: false`.
- `Access::trusted()`: `permission: Permission::Admin`, `confirmed: true`, `read_only: false` (usado por `prisma-cli`).

---

## `prisma_command_registry()` (22 Comandos)

Definido en `Applications/Prisma/crates/bi-application/src/registry.rs`, `prisma_command_registry()` declara **22 comandos** compartidos por `prisma-cli` (`commands`, `describe` y validación de entrada) y `prisma-mcp` (`tools/list` y `tools/call`):

| Command ID | Categoría | Mini-Doc de Parámetros | Efecto | Permiso | Confirmación | Historial |
|---|---|---|---|---|---|---|
| `project.init` | `project` | `{project_dir, name?}` | `write` | `write` | `None` | `false` |
| `project.open` | `project` | `{project_dir}` | `read` | `read` | `None` | `false` |
| `project.save` | `project` | `{project_dir}` | `write` | `write` | `None` | `false` |
| `project.info` | `project` | `{project_dir}` | `read` | `read` | `None` | `false` |
| `table.import` | `table` | `{project_dir, format: csv\|parquet\|json, path, table}` | `write` | `write` | `None` | `true` |
| `table.remove` | `table` | `{project_dir, table}` | `write` | `admin` | `Required` | `true` |
| `measure.add` | `measure` | `{project_dir, name, formula, home_table?, format?}` | `write` | `write` | `None` | `true` |
| `measure.update_formula` | `measure` | `{project_dir, id, formula}` | `write` | `write` | `None` | `true` |
| `measure.remove` | `measure` | `{project_dir, id}` | `write` | `admin` | `Required` | `true` |
| `page.add` | `page` | `{project_dir, id, name}` | `write` | `write` | `None` | `true` |
| `page.rename` | `page` | `{project_dir, page, name}` | `write` | `write` | `None` | `true` |
| `page.remove` | `page` | `{project_dir, page}` | `write` | `admin` | `Required` | `true` |
| `query.evaluate` | `query` | `{project_dir, measure?, formula?, dimension?}` | `read` | `read` | `None` | `false` |
| `transform.apply` | `transform` | `{project_dir, query_id, table_id, op: object}` | `write` | `write` | `None` | `true` |
| `source.refresh` | `source` | `{project_dir}` | `write` | `write` | `None` | `false` |
| `export.run` | `inspect` | `{project_dir, format: pdf\|vector_pdf\|png\|xlsx\|pptx\|csv, out, page?, table?, visual?, scale?: number, overwrite?: bool}` | `write` | `write` | `None` | `false` |
| `export.csv` | `inspect` | `{project_dir, table?, visual?, page?, out?, overwrite?: bool}` | `read` | `read` | `None` | `false` |
| `project.snapshot` | `project` | `{project_dir, timestamp?, message?}` | `write` | `write` | `None` | `false` |
| `project.restore_snapshot` | `project` | `{project_dir, revision_id, timestamp?}` | `write` | `write` | `None` | `false` |
| `interop.export_obid` | `inspect` | `{project_dir, out, timestamp?}` | `write` | `write` | `None` | `false` |
| `interop.export_pbip` | `inspect` | `{project_dir, out}` | `write` | `write` | `None` | `false` |
| `interop.export_pbit` | `inspect` | `{project_dir, out}` | `write` | `write` | `None` | `false` |

> **Nota:** Los comandos destructivos de administración (`table.remove`, `measure.remove`, `page.remove`) requieren tanto `Permission::Admin` como `Confirmation::Required`, por lo que `Access::read_write()` (usado por `prisma-mcp --read-write`) no puede ejecutarlos.

---

## Enumeración Deshacible `Command` en `bi-application` (63 Variantes)

Dentro de `Applications/Prisma/crates/bi-application/src/command.rs`, `pub enum Command` define **63 mutaciones atómicas y deshacibles del documento** ejecutadas mediante `History::execute` (`history.rs`, `DEFAULT_HISTORY_LIMIT = 100`). Antes de aplicar cualquier variante, `History::execute` clona la instantánea del `Project`; en caso de error, tanto el documento como las pilas de deshacer/rehacer permanecen intactos.

| Grupo de Dominio | Variantes (`Command::*`) | Cantidad |
|---|---|---|
| Tablas y Fechas | `AddTable`, `RemoveTable`, `ReplaceTable`, `MarkDateTable` | 4 |
| Relaciones | `AddRelationship`, `UpdateRelationship`, `RemoveRelationship`, `SetRelationshipActive` | 4 |
| Medidas y What-If | `AddMeasure`, `CreateWhatIfParameter`, `RemoveWhatIfParameter`, `ReplaceMeasure`, `RemoveMeasure`, `ChangeMeasureFormula`, `SetMeasureMetadata`, `SetMeasureFormat` | 8 |
| Grupos y Bins | `CreateGroup`, `UpdateGroup`, `RemoveGroup`, `CreateBins`, `UpdateBins`, `RemoveBins` | 6 |
| Páginas | `AddPage`, `RenamePage`, `RemovePage`, `ReorderPage` | 4 |
| Visuales, Disposición y Orden Z | `AddVisual`, `ConfigureVisual`, `RemoveVisual`, `SetVisualChrome`, `SetVisualTitle`, `SetVisualAnalytics`, `ClearVisualAnalytics`, `SetVisualRect`, `SetVisualRects`, `SetVisualVisible`, `SetVisualLocked`, `MoveVisualZ`, `MoveVisualZSelection`, `CreateVisualGroup`, `UngroupVisuals` | 15 |
| Mapas | `AddMapAsset`, `RemoveMapAsset`, `ConfigureMap` | 3 |
| Filtros y Segmentadores | `AddFilter`, `RemoveFilter`, `SetSlicerSelection`, `SetSlicerRange`, `ApplySlicerRelativeDate`, `ConfigureSlicer`, `SetSlicerSyncGroup` | 7 |
| Interacciones y Drill | `SetInteractionMode`, `ResetInteractionMode`, `SetCrossSelection`, `ClearCrossSelection`, `ConfigureDrillHierarchy`, `DrillDown`, `DrillUp` | 7 |
| Marcadores y Presentación | `SaveBookmark`, `ApplyBookmark`, `RemoveBookmark`, `SetSlideshow`, `ClearSlideshow` | 5 |

Total: **63 variantes**.

## Páginas Relacionadas

- [Referencia de prisma-cli](../cli/prisma-cli/)
- [Referencia de Herramientas prisma-mcp](../mcp/prisma-mcp/)
- [APIs y SDK](../apis-and-sdk/)
