---
title: Command Registry and Undoable Commands
description: Architecture of CommandRegistry<S>, the three access gates, the 22 commands in prisma_command_registry(), and the 63 undoable Command variants in bi-application.
sidebar:
  label: Command Registry
---

Decode BI separates **command catalog validation** (shared by CLI, MCP, and automation surfaces) from **document mutation and undo/redo history** inside `bi-application`.

## `CommandRegistry<S>` (`Libraries/Agent/crates/command-registry`)

Defined in `Libraries/Agent/crates/command-registry/src/registry.rs`, `CommandRegistry<S>` is a typed catalog mapping stable dotted command identifiers (such as `table.import`) to a `CommandSpec<S>`, a parsed `ParamSchema`, and a handler `fn(&mut S, &Value) -> Result<Value, CommandError>`.

### Parameter Mini-Doc Grammar (`ParamSchema`)

Each `CommandSpec` declares parameters as a compact mini-doc string (for example `{project_dir, format: csv|parquet|json, path, table}`) parsed once at registry construction (`schema.rs`):

- `name`: Required parameter of type `str` (`string`).
- `name?`: Optional parameter (`required = false`).
- `name: <type>`: Typed parameter (`str|string`, `u64|uint|int`, `number|f64|float`, `bool|boolean`, `array|list`, `object|map`, `any|value|json`, or closed enum `a|b|c`).
- Unknown keys are always rejected (`additionalProperties: false`). Passing `Value::Null` is treated as `{}` (succeeds only when no parameters are required).

### Three Access Gates (`Access::check`)

Before any handler runs, `CommandRegistry::validate(id, params, access)` validates the parameter schema and evaluates three ordered gates in `Access::check` (`spec.rs:261-276`):

```mermaid
flowchart LR
    Call["validate(id, params, access)"] --> Lookup{"Command ID exists?"}
    Lookup -- No --> ErrUnknown["CommandError::UnknownCommand"]
    Lookup -- Yes --> Schema{"ParamSchema::validate"}
    Schema -- Fail --> ErrParam["MissingParam / UnknownParam / InvalidParam"]
    Schema -- Pass --> Gate1{"1. access.read_only && spec.effect.is_write()"}
    Gate1 -- Yes --> ErrRO["CommandError::ReadOnlyDenied"]
    Gate1 -- No --> Gate2{"2. access.permission < spec.permission"}
    Gate2 -- Yes --> ErrPerm["CommandError::PermissionDenied"]
    Gate2 -- No --> Gate3{"3. spec.confirmation.is_required() && !access.confirmed"}
    Gate3 -- Yes --> ErrConf["CommandError::ConfirmationRequired"]
    Gate3 -- No --> Allow["Allow execution"]
```

Prebuilt `Access` constructors:

- `Access::read_only()`: `permission: Permission::Read`, `confirmed: false`, `read_only: true`.
- `Access::read_write()`: `permission: Permission::Write`, `confirmed: false`, `read_only: false`.
- `Access::trusted()`: `permission: Permission::Admin`, `confirmed: true`, `read_only: false` (used by `prisma-cli`).

---

## `prisma_command_registry()` (22 Commands)

Defined in `Applications/Prisma/crates/bi-application/src/registry.rs`, `prisma_command_registry()` declares **22 commands** shared by `prisma-cli` (`commands`, `describe`, and input validation) and `prisma-mcp` (`tools/list` and `tools/call`):

| Command ID | Category | Params Mini-Doc | Effect | Permission | Confirmation | History |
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

> **Note:** Destructive admin commands (`table.remove`, `measure.remove`, `page.remove`) require both `Permission::Admin` and `Confirmation::Required`, so `Access::read_write()` (used by `prisma-mcp --read-write`) cannot execute them.

---

## Undoable `Command` Enum in `bi-application` (63 Variants)

Inside `Applications/Prisma/crates/bi-application/src/command.rs`, `pub enum Command` defines **63 atomic, undoable document mutations** executed through `History::execute` (`history.rs`, `DEFAULT_HISTORY_LIMIT = 100`). Before applying any variant, `History::execute` clones the `Project` snapshot; on error, both the document and the undo/redo stacks remain untouched.

| Domain Group | Variants (`Command::*`) | Count |
|---|---|---|
| Tables and Dates | `AddTable`, `RemoveTable`, `ReplaceTable`, `MarkDateTable` | 4 |
| Relationships | `AddRelationship`, `UpdateRelationship`, `RemoveRelationship`, `SetRelationshipActive` | 4 |
| Measures and What-If | `AddMeasure`, `CreateWhatIfParameter`, `RemoveWhatIfParameter`, `ReplaceMeasure`, `RemoveMeasure`, `ChangeMeasureFormula`, `SetMeasureMetadata`, `SetMeasureFormat` | 8 |
| Groups and Bins | `CreateGroup`, `UpdateGroup`, `RemoveGroup`, `CreateBins`, `UpdateBins`, `RemoveBins` | 6 |
| Pages | `AddPage`, `RenamePage`, `RemovePage`, `ReorderPage` | 4 |
| Visuals, Layout, and Z-Order | `AddVisual`, `ConfigureVisual`, `RemoveVisual`, `SetVisualChrome`, `SetVisualTitle`, `SetVisualAnalytics`, `ClearVisualAnalytics`, `SetVisualRect`, `SetVisualRects`, `SetVisualVisible`, `SetVisualLocked`, `MoveVisualZ`, `MoveVisualZSelection`, `CreateVisualGroup`, `UngroupVisuals` | 15 |
| Maps | `AddMapAsset`, `RemoveMapAsset`, `ConfigureMap` | 3 |
| Filters and Slicers | `AddFilter`, `RemoveFilter`, `SetSlicerSelection`, `SetSlicerRange`, `ApplySlicerRelativeDate`, `ConfigureSlicer`, `SetSlicerSyncGroup` | 7 |
| Interactions and Drill | `SetInteractionMode`, `ResetInteractionMode`, `SetCrossSelection`, `ClearCrossSelection`, `ConfigureDrillHierarchy`, `DrillDown`, `DrillUp` | 7 |
| Bookmarks and Slideshow | `SaveBookmark`, `ApplyBookmark`, `RemoveBookmark`, `SetSlideshow`, `ClearSlideshow` | 5 |

Total: **63 variants**.

## Related Pages

- [prisma-cli Reference](../cli/prisma-cli/)
- [prisma-mcp Tool Reference](../mcp/prisma-mcp/)
- [APIs and SDK](../apis-and-sdk/)
