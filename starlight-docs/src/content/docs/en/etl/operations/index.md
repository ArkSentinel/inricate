---
title: Transform Operations Reference
description: Complete inventory of all 37 TransformOp IR operations, DataFusion vs. Arrow batch-pass execution, streaming classes, exposure across CLI/UI, and bi-transform join extensions.
sidebar:
  label: Operations
---

The `etl-transform` IR (`Engines/ETL/crates/etl-transform/src/ir.rs:454-710`) defines **37 typed `TransformOp` variants** (`CURRENT_IR_VERSION = 1`). All operations reference columns by stable `ColumnId` rather than mutable display names, so renaming a column never breaks downstream step references.

## Execution Backends: DataFusion vs. Arrow Batch Passes

During `TransformEngine::execute_pipeline_internal` (`compiler.rs:1002-1258`), each step is dispatched to one of two execution backends:

1. **DataFusion `DataFrame` Pass (`apply_df_step`)**: Logical expressions, filters, projections, aggregations, joins, unions, pivots, and unpivots compile into a DataFusion logical/physical plan with an internal monotonic `__etl_row_seq` (`UInt64`) column for deterministic tie-breaking.
2. **Arrow `RecordBatch` Pass (`ops.rs` / `expr.rs`)**: Operations that require row-offset failure diagnostics, inter-row directional state, structural list/record expansion, culture-aware parsing, or dynamic schema changes collect the current `DataFrame`, execute over Arrow `RecordBatch`es, and re-register the output into the DataFusion `SessionContext`.

> **Streaming Fallback Rule:** In `stream_pipeline_internal` (`compiler.rs:2012-2055`), if an enabled pipeline contains any Arrow batch-pass operation, `TransformEngine` executes the pipeline via bounded materialization and wraps the resulting batches in `BatchStream`.

## All 37 `TransformOp` Variants by Category

### 1. Column Selection & Projection (5)

| Variant | Backend | Streaming Class | `etl-cli` | `DataPrepSheet.swift` | Notes |
|---|---|---|---|---|---|
| `SelectColumns` | DataFusion | `Streaming` | Yes (`--project`) | Yes | Foldable prefix op |
| `DropColumns` | DataFusion | `Streaming` | No | No | Also used as `drop_step` marker by `bi-transform` `Semi`/`Anti` planner |
| `RenameColumn` | DataFusion | `Streaming` | No | Yes | Preserves `ColumnId` |
| `ReorderColumns` | DataFusion | `Streaming` | No | No | Must list every active column |
| `DuplicateColumn` | DataFusion | `Streaming` | No | No | Copies Arrow column under new `ColumnId` |

### 2. Type Conversion (2)

| Variant | Backend | Streaming Class | `etl-cli` | `DataPrepSheet.swift` | Notes |
|---|---|---|---|---|---|
| `CastColumn` | Hybrid (`Null` -> DataFusion `TryCast`; `Fail` -> Arrow pass) | `Streaming` | No | Yes | `Fail` reports exact 1-based `row_offset` and `column` in `TransformError::StepFailed` |
| `CastColumnWithCulture` | Arrow pass | `Streaming` | No | No | Parses decimals/dates using optional BCP-47 culture tag (`de-DE`, `es-CL`, `en-US`, etc.) |

### 3. Text & Derived Columns (4)

| Variant | Backend | Streaming Class | `etl-cli` | `DataPrepSheet.swift` | Notes |
|---|---|---|---|---|---|
| `SplitColumn` | Arrow pass | `Streaming` | No | No | `SplitMode::FromLeft` or `SplitMode::FirstOccurrence` |
| `CombineColumns` | DataFusion (`concat_ws`) | `Streaming` | No | No | Joins columns as `Utf8` with separator |
| `AddDerivedColumn` | DataFusion | `Streaming` | No | No | Evaluates `DerivedExpr` (`Column`, `Literal`, `Param`, `Binary`, `Coalesce`, `CaseWhen`) |
| `TextTransform` | DataFusion | `Streaming` | No | No | `TextOp`: `Trim`, `Upper`, `Lower`, `Length` (`Int32`), `Extract` (1-based), `ReplaceText` |

### 4. Filtering, Sorting & Row Shaping (8)

| Variant | Backend | Streaming Class | `etl-cli` | `DataPrepSheet.swift` | Notes |
|---|---|---|---|---|---|
| `FilterRows` | DataFusion | `Streaming` | Yes (`--filter`) | Yes | Foldable prefix op (unless predicate uses `ParamId`); supports 13 `FilterPredicate` variants |
| `SortRows` | DataFusion | `SortDependent` | No | No | Foldable (`ExtendedQueryFolding.sort`); tie-broken by `__etl_row_seq` |
| `Distinct` | DataFusion (`distinct_on`) | `Blocking` | No | No | Preserves first occurrence via `__etl_row_seq` |
| `LimitRows` | DataFusion | `PartiallyBlocking` | No | No | Foldable prefix op; stops further prefix folding |
| `SkipRows` | Arrow pass | `PartiallyBlocking` | No | No | Slices off first `count` rows |
| `KeepLastRows` | Arrow pass | `Blocking` | No | No | Retains trailing `count` rows |
| `SampleRows` | Arrow pass | `Blocking` | No | No | Deterministic Fisher-Yates LCG sample with optional `seed` |
| `AddIndexColumn` | Arrow pass | `Streaming` | No | No | Monotonic `Int64` `(start, start + step, ...)` with overflow check |

### 5. Nulls & Value Cleaning (5)

| Variant | Backend | Streaming Class | `etl-cli` | `DataPrepSheet.swift` | Notes |
|---|---|---|---|---|---|
| `ReplaceValue` | DataFusion (`Expr::Case`) | `Streaming` | No | No | Exact scalar equality replacement |
| `DropNulls` | DataFusion | `Streaming` | No | No | Drops rows where any targeted column is `NULL` |
| `FillNulls` | Hybrid (`Literal` -> DataFusion `coalesce`; `Down`/`Up` -> Arrow pass) | `Blocking` | No | No | Classified as `Blocking` in `compiler.rs:220` |
| `RemoveEmptyRows` | Arrow pass | `Streaming` | No | No | Drops rows where all user columns are `NULL` or whitespace-only `Utf8` |
| `RemoveEmptyColumns` | Arrow pass | `Blocking` | No | No | Drops columns where every cell is `NULL` |

### 6. Temporal Operations (3)

| Variant | Backend | Streaming Class | `etl-cli` | `DataPrepSheet.swift` | Notes |
|---|---|---|---|---|---|
| `DateExtract` | DataFusion (`date_part`) | `Streaming` | No | No | `DatePart`: `Year`, `Quarter`, `Month`, `Day`, `Hour` -> `Int32` |
| `DateAdd` | DataFusion (`IntervalMonthDayNano`) | `Streaming` | No | No | Signed `i64` offset by `DatePart` unit |
| `ConvertTimezone` | DataFusion (`Expr::Cast`) | `Streaming` | No | No | Casts to `Timestamp(Millisecond, target_tz)` |

### 7. Aggregation & Reshaping (5)

| Variant | Backend | Streaming Class | `etl-cli` | `DataPrepSheet.swift` | Notes |
|---|---|---|---|---|---|
| `GroupAggregate` | DataFusion | `GlobalAggregate` | Yes (`--group-by`/`--agg`) | Yes | Foldable (`ExtendedQueryFolding.aggregate`); `Sum`, `Count`, `CountDistinct`, `Min`, `Max`, `Avg` |
| `Pivot` | DataFusion | `GlobalAggregate` | No | No | Static `pivot_values` list determines output columns at schema inference time |
| `Unpivot` | DataFusion (`union` + sort) | `Streaming` | No | No | Melts `value_cols` into `(name_col, value_col)` rows |
| `PromoteHeaders` | Arrow pass | `Blocking` | No | No | Skips `skip_rows` metadata rows, promotes next row; optional static `headers` for schema inference |
| `Transpose` | Arrow pass | `Blocking` | No | No | Outputs `Utf8` columns `Column1..ColumnN` |

### 8. Semi-Structured Expansion (2)

| Variant | Backend | Streaming Class | `etl-cli` | `DataPrepSheet.swift` | Notes |
|---|---|---|---|---|---|
| `ExpandRecordColumn` | Arrow pass | `Streaming` | No | No | Expands Arrow `Struct` fields in place |
| `ExpandListColumn` | Arrow pass | `Streaming` | No | No | Explodes Arrow `List` into rows (emits one `NULL` row for empty/null lists) |

### 9. Relational Combine & Merge (3)

| Variant | Backend | Streaming Class | `etl-cli` | `DataPrepSheet.swift` | Notes |
|---|---|---|---|---|---|
| `Join` | DataFusion (or staged in `bi-transform`) | `Blocking` | No | Yes | 8 `JoinKind` variants (`Inner`, `Left`, `Right`, `Full`, `LeftSemi`, `RightSemi`, `LeftAnti`, `RightAnti`) |
| `FuzzyJoin` | Arrow pass | `Blocking` | No | No | Jaro-Winkler similarity (`0.0..=1.0`); `DataPrepSheet.swift` uses `bi-transform` `JoinExtension::fuzzy` instead |
| `Append` | DataFusion (`union` / `union_by_name`) | `Blocking` | No | No | `AppendMode::ByName` or `AppendMode::StrictSchema` |

## Consumer Exposure Summary

- **`bi-transform`** (`Applications/Prisma/crates/bi-transform/src/ir.rs`): Re-exports `etl_transform::ir::*`, exposing all **37 of 37** `TransformOp` variants.
- **`etl-cli`** (`Engines/ETL/crates/etl-cli/src/main.rs`): Exposes **3 of 37** variants via `--filter` (`FilterRows`), `--project` (`SelectColumns`), and `--group-by` / `--agg` (`GroupAggregate`).
- **Decode BI macOS UI** (`Applications/Prisma/apps/macos/Sources/Prisma/Views/DataPrepSheet.swift:15-33`): Exposes **6 of 37** variants via `DataPrepStepKind` (`selectColumns`, `filterRows`, `renameColumn`, `castColumn`, `groupAggregate`, `join`).

## `bi-transform` Extended Joins (`Semi`, `Anti`, and `Fuzzy`)

Although `etl-transform` supports `LeftSemi`, `RightSemi`, `LeftAnti`, `RightAnti`, and `FuzzyJoin` in its IR, `bi-transform` layers an additional sidecar metadata structure (`JoinExtensions`, `Applications/Prisma/crates/bi-transform/src/joins.rs` and `planner.rs`) alongside the persisted `TransformGraph` so saved Decode BI documents retain backward compatibility with older graph readers:

```mermaid
flowchart LR
    G["TransformGraph (Join step with Inner or Left) + JoinExtensions"] --> P["planner.rs: TransformEngine::plan()"]
    P -->|"ExtendedJoinKind::Semi / Anti"| C1["combine.rs: existence_select()"]
    P -->|"ExtendedJoinKind::Fuzzy"| C2["combine.rs: fuzzy_select() (fold_key + jaro_winkler)"]
    C1 --> S["Staged TransformSource + JoinDiagnostics (DuplicateKeyReport)"]
    C2 --> S
    S --> DF["Remaining DAG steps execute in DataFusion"]
```

Key guarantees of `bi-transform` extended joins (`joins.rs:20-38`, `planner.rs:21-36`, `combine.rs:1-106`):
- **Existence Joins (`Semi` / `Anti`)**: Authored over an `Inner` or `Left` base join (with an optional `drop_step` of `DropColumns` removed during staging) and evaluated once over materialized left/right sides.
- **Fuzzy Joins (`FuzzyJoinSpec`)**: Records `algorithm = "jaro_winkler"`, `version = 1` (`FUZZY_ALGORITHM_VERSION`), and `threshold` in `[0.0, 1.0]`. Keys are normalized using Unicode NFC normalization (`icu_normalizer::ComposingNormalizerBorrowed::new_nfc`) followed by locale-independent `char::to_lowercase` (`fold_key`), then scored with Jaro-Winkler (`p = 0.1`, max prefix `4`). Guarded by `MAX_CANDIDATE_PAIRS = 1_000_000` and `MAX_COMBINE_BYTES = 256 MiB`.
- **Duplicate-Key Evidence (`DuplicateKeyReport`)**: Reports `left_duplicate_keys`, `right_duplicate_keys`, `left_extra_rows`, `right_extra_rows`, `left_null_keys`, `right_null_keys`, and `multiplies_rows` in `DataPrepSheet.swift` before silent row multiplication surprises the author.
