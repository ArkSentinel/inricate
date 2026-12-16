---
title: ETL Editor and Data Preparation
description: DataPrepSheet macOS editor, the 6 UI-exposed TransformOp variants vs all 37 IR operators, TransformStep.enabled status, bounded preview, profiling, lineage, and query folding boundaries.
sidebar:
  label: ETL Editor & Data Prep
---

Decode BI's data preparation subsystem compiles typed, serializable transformation pipelines (`TransformGraph`) onto Apache Arrow and Apache DataFusion (`bi-transform` wrapping `etl-transform`). Pipelines are deterministic, cached by content/step hash, and persisted in `transforms.json` alongside raw source snapshots in `sources/*.parquet`.

---

## 1. `DataPrepSheet` Architecture (`apps/macos`)

The macOS ETL editor (`apps/macos/Sources/Prisma/Views/DataPrepSheet.swift`) is a three-pane modal sheet backed by `V2SessionClient` (`DataPrepBridge.swift`), delegating all schema inference, preview execution, undo/redo, and transactional apply directly to `AppSession` in Rust:

```text
+------------------------------------------------------------------------+
| Query Bar: Query Picker | New Query | Register CSV | Load to Model     |
|            Lineage & Folding | Undo | Redo                             |
+----------------+----------------------------------+--------------------+
| Queries List   | Preview Grid (up to 200 rows)    | Applied Steps      |
| (Left Pane)    | + Execution Meta (compile/exec)  | (Reorder / Edit /  |
|                |----------------------------------|  Remove)           |
|                | ColumnProfilePane                |--------------------|
|                | (Stats, HLL, Distribution)       | Step Builder       |
+----------------+----------------------------------+--------------------+
| Status Label                          [Preview]       [Close] [Apply]  |
+------------------------------------------------------------------------+
```

### UI Exposure vs. Underlying IR (`DataPrepStepKind` vs. `TransformOp`)

> **Important Scope Note:** While the underlying `bi-transform` / `etl-transform` IR defines **37 `TransformOp` variants**, `DataPrepSheet.swift` (`DataPrepStepKind`, lines 15–33) currently exposes **6 transform operations** in the macOS step builder UI:

| `DataPrepStepKind` (macOS UI) | Underlying `TransformOp` | UI Parameters Exposed |
|---|---|---|
| `selectColumns` | `TransformOp::SelectColumns` | Comma-separated column list |
| `filterRows` | `TransformOp::FilterRows` | Column, operator (`FilterOperatorDTO`), literal value |
| `renameColumn` | `TransformOp::RenameColumn` | Source column, new name |
| `castColumn` | `TransformOp::CastColumn` | Column, target type (`CastTargetTypeDTO`), error policy (`Fail` / `Null`) |
| `groupAggregate` | `TransformOp::GroupAggregate` | Group keys, value column, aggregate function (`AggFuncDTO`), output column |
| `join` | `TransformOp::Join` / `TransformOp::FuzzyJoin` | Right query, left/right keys, join kind, right prefix, optional fuzzy match toggle + similarity threshold, duplicate-key diagnostics |

In addition:

- **`TransformStep.enabled` is not yet in the UI:** In Rust (`etl-transform/src/ir.rs:210`), `TransformStep` includes `pub enabled: bool`, and disabled steps are skipped cleanly during schema inference and query folding (`StepFoldingStatus::Disabled`). However, `DataPrepSheet.swift` does not yet render a toggle to disable or re-enable individual steps without removing them.
- **Full 37-operator IR via CLI / JSON:** All 37 `TransformOp` variants are supported in `transforms.json` and can be authored via `prisma-cli transform` or programmatic `AppSession` / `TransformGraph` calls.

---

## 2. All 37 `TransformOp` Variants in `bi-transform` / `etl-transform`

| Category | `TransformOp` Variants (`etl-transform/src/ir.rs`) |
|---|---|
| **Column Projection & Metadata** | `SelectColumns`, `DropColumns`, `RenameColumn`, `ReorderColumns`, `DuplicateColumn`, `RemoveEmptyColumns` |
| **Type Conversion** | `CastColumn`, `CastColumnWithCulture` (BCP-47 culture tag, e.g. `"de-DE"`, with `Fail`/`Null` policy) |
| **Row Filtering & Slicing** | `FilterRows`, `SortRows` (tie-broken deterministically by `__etl_row_seq`), `Distinct`, `LimitRows`, `SkipRows`, `KeepLastRows`, `SampleRows` (optional seed), `RemoveEmptyRows` |
| **Values & Null Handling** | `ReplaceValue`, `DropNulls`, `FillNulls` (`Literal`, `Down`, `Up`) |
| **Text Operations** | `SplitColumn` (`FromLeft`, `FirstOccurrence`), `CombineColumns`, `TextTransform` (`Trim`, `Upper`, `Lower`, `Length`, `Extract`, `ReplaceText`) |
| **Temporal Operations** | `DateExtract` (`Year`, `Quarter`, `Month`, `Day`, `Hour`), `DateAdd`, `ConvertTimezone` |
| **Derived & Structural** | `AddDerivedColumn` (`DerivedExpr`: arithmetic/comparison binary ops, `Coalesce`, `CaseWhen`, `Param`), `AddIndexColumn`, `PromoteHeaders`, `ExpandRecordColumn`, `ExpandListColumn`, `Transpose` |
| **Aggregation & Reshaping** | `GroupAggregate` (`Sum`, `Count`, `CountDistinct`, `Min`, `Max`, `Avg`), `Pivot` (explicit static `pivot_values`), `Unpivot` |
| **Multi-Query Combination** | `Join` (`Inner`, `Left`, `Right`, `Full`, `LeftSemi`, `RightSemi`, `LeftAnti`, `RightAnti`), `FuzzyJoin` (normalized Jaro-Winkler / Levenshtein, hard cap `1,000,000` candidate pairs and `256 MiB` working memory), `Append` (`ByName`, `StrictSchema`) |

---

## 3. Applied Steps, Bounded Preview, and Apply

### Managing Applied Steps

In `DataPrepSheet`, selecting a query displays its ordered pipeline steps in the **Applied Steps** list:

- **Add / Edit:** Configure a step in the builder and click **Add Step** (or select an existing step and click **Edit Step**).
- **Reorder:** Use **Move Up** and **Move Down** (`prisma_v2_transform_move_step`).
- **Remove:** Click **Remove Step** to delete a step.
- **Undo / Redo:** `DataPrepSheet` provides sheet-level **Undo** and **Redo** buttons routed through `AppSession` history.
- **Load to Model:** The **Load to model** checkbox toggles `QueryPipeline.load_to_model`, letting staging/lookup queries participate in joins without polluting the semantic model.

### Bounded Preview (`preview_step`)

Clicking **Preview** compiles and executes the pipeline up to the selected step using `TRANSFORM_BATCH_ROWS = 65,536` and displays at most `previewLimit = 200` rows in the grid. `PreviewResultDTO` reports:

- `columns` (name, inferred `TransformType`, `nullable`)
- `rows` and `truncated` flag
- `has_blocking_operator` (whether the prefix includes a blocking or global-sort/aggregate operator)
- `compile_ms`, `exec_ms`, `rows_out`, and `cache_hit`

### Transactional Apply

Clicking **Apply** executes `AppSession::apply_transforms`, materializing every `load_to_model` query into Arrow datasets, updating the semantic model atomically, and publishing a new model epoch. If any step fails validation or execution, the document, model epoch, and undo stack remain untouched.

---

## 4. Column Profiling (`ColumnProfilePane`)

`DataPrepSheet` embeds `ColumnProfilePane`, which calls `profileColumn(tableId:column:)` with cooperative cancellation (`cancelColumnProfile()`):

- Computes null/non-null counts, value distribution, top-N frequencies, numeric histogram bins, and HyperLogLog (HLL) distinct cardinality estimates (fixed `32 KiB` register memory).
- Distinguishes errored or stale-epoch profiles from empty tables rather than displaying zero counts.

---

## 5. Static Schema Inference and Column Lineage

Before executing any rows, `bi-transform` runs `infer_graph_schemas` and `topological_order` over the DAG:

- **Static schema propagation:** Each step computes an output `StepSchema` (`ColumnMeta`) and validates column existence, type compatibility, and join key types.
- **Cycle rejection:** Cyclic `PipelineInput` / `Join` / `Append` references between queries are rejected before execution.
- **Column lineage (`LineageEdge`, `SchemaTrace`):** Tracks how every output column derives from upstream source columns or derived expressions, surfaced via the **Lineage & Folding** action in `DataPrepSheet`.

---

## 6. Query Folding and Streaming Boundaries

`etl-transform` classifies every operator and inspects leading steps against `FoldableSource` capabilities (`inspect_query_folding`, `FoldingDiagnostics`):

- **Folding status per step (`StepFoldingStatus`):**
  - `Folded`: Delegated to the source (when the source supports projection, filter, limit, sort, or aggregate pushdown).
  - `Disabled`: Step has `enabled = false` and was skipped.
  - `LocalOnly { reason }`: Executed locally in DataFusion/Arrow (for example, when a preceding operator cannot fold or the source is a local non-foldable file).
- **Operator streaming classification (`OperatorStreamingClass`):**
  - `Streaming`: `SelectColumns`, `DropColumns`, `RenameColumn`, `ReorderColumns`, `DuplicateColumn`, `CastColumn`, `CastColumnWithCulture`, `SplitColumn`, `CombineColumns`, `AddDerivedColumn`, `FilterRows`, `ReplaceValue`, `DropNulls`, `TextTransform`, `DateExtract`, `DateAdd`, `ConvertTimezone`, `ExpandRecordColumn`, `ExpandListColumn`, `RemoveEmptyRows`.
  - `PartiallyBlocking`: Bounded prefix/lookahead (`LimitRows`, `SkipRows`, `SampleRows`).
  - `Blocking`: Full materialization or hash table (`Join`, `FuzzyJoin`, `Distinct`, `Transpose`, `KeepLastRows`, `FillNulls`, `RemoveEmptyColumns`, `PromoteHeaders`, `AddIndexColumn`, `Append`, `Unpivot`).
  - `SortDependent`: Global sort (`SortRows`).
  - `GlobalAggregate`: Global grouping (`GroupAggregate`, `Pivot`).

> **V1.0 Note:** Local CSV/XLSX/JSON files do not support remote SQL pushdown (`LocalOnly`). Remote SQL pushdown (`QueryFolding` / `ExtendedQueryFolding`) applies only when reading from capable SQL connectors (`postgres`, `mysql`, `mariadb`, `sqlserver`).
