---
title: Profiling, Lineage, Query Folding, and Resource Limits
description: Bounded column profiling, static column lineage, schema drift policies, query folding capabilities and connector gaps, streaming batching, cancellation, and memory budgets.
sidebar:
  label: Profiling, Lineage & Folding
---

Beyond row and column operators, `etl-transform` and `etl-connectors` implement cross-cutting guarantees for bounded profiling, deterministic lineage, schema drift control, query pushdown, streaming execution, cooperative cancellation, and resource budgets.

## Bounded Column Profiling (`profile.rs`)

`profile_batches` (`Engines/ETL/crates/etl-transform/src/profile.rs`) computes column statistics directly over Arrow `RecordBatch` slices without materializing Rust row vectors:

| Metric / Parameter | Implementation / Default | Source Reference |
|---|---|---|
| `exact_row_bound` | `100_000` rows (exact pass at or below bound) | `profile.rs:40` |
| `sample_rows` | `10_000` rows (strided deterministic sample above bound) | `profile.rs:41` |
| `top_values` | `20` most frequent values (ties sorted lexicographically) | `profile.rs:17, 42` |
| `bins` | `32` equal-width numeric histogram buckets | `profile.rs:16, 43` |
| Distinct cardinality | HyperLogLog with `HLL_PRECISION = 14` (`16_384` registers, `HLL_ALPHA = 0.7213475204444817`) | `profile.rs:19-22, 75-132` |
| Mean & population stddev | Welford online single-pass algorithm (finite numeric values only) | `profile.rs:135-160` |
| `row_count` and `null_count` | Exact Arrow batch/null bitmap metadata even when `Sampling::Sampled` | `profile.rs:316-323` |
| Cancellation granularity | Checked per batch and every `4_096` rows | `profile.rs:361-364` |
| Memory estimator | `estimated_profile_bytes(row_count, options)` | `profile.rs:163-175` |
| Folding indicator | `ProfileFolding::NotApplicable` (local Arrow batches) | `profile.rs:250-253` |

## Static Column Lineage and Step Caching (`schema.rs`)

Every query pipeline uses validated opaque identifiers (`QueryId`, `StepId`, `ColumnId`, `ParamId`; 1..=128 ASCII alphanumeric, `-`, `_`, or `.` characters in `ir.rs:18-74`).

- **`LineageEdge`** (`schema.rs:18-25`): Every `ColumnMeta` carries `origin_query`, `origin_step` (`"source"` or producing `StepId`), and `origin_columns: Vec<ColumnId>`.
- **`StepSchema` & `SchemaTrace`** (`schema.rs:51-143`): `infer_graph_schemas` topologically sorts the DAG (Kahn's algorithm with lexicographical `QueryId` tie-breaking and cycle path reconstruction) and computes each step's output `StepSchema` and `has_blocking_operator` flag statically before execution.
- **Content-Addressed Step Cache (`query_hash`)** (`schema.rs:348-393`, `compiler.rs:537-587, 920-956`): Each step computes a chained SHA-256 hash over the source epoch hash, pipeline parameters JSON, serialized step JSON, and upstream `query_hash` values. Full query runs and step previews share an LRU-bounded `StepCache` keyed by `query_hash` (and `limit` for previews).

## Schema Drift (`SchemaEvolutionPolicy`)

In `Engines/ETL/crates/etl-connectors/src/scan.rs:20-26`, source scans declare how schema changes between pages or refreshes are handled:

- **`SchemaEvolutionPolicy::Strict`** (default): Rejects any schema difference from the discovered scan schema.
- **`SchemaEvolutionPolicy::AddNullableAndWidenIntegers`**: Permits newly added nullable columns and lossless integer widening only.
- **Capability Negotiation**: `ScanRequest::validate` (`scan.rs:157-183`) rejects `AddNullableAndWidenIntegers` unless the connector advertises `ScanCapabilities.schema_evolution = true`.

## Query Folding and the Connector Capability Gap

`etl-transform` and `etl-connectors` both define pushdown abstractions, with an explicit architectural boundary between them:

### Transform-Side Folding (`FoldableSource`)

In `Engines/ETL/crates/etl-transform/src/compiler.rs:68-459`:
- `QueryFolding` advertises `projection`, `filter`, and `limit`.
- `ExtendedQueryFolding` adds `sort` (`SortRows`) and `aggregate` (`GroupAggregate`).
- `inspect_query_folding` walks leading enabled steps until a non-foldable step, parameter-dependent filter (`predicate_uses_params`), missing column, or `LimitRows` is encountered, producing a `PushdownPlan` and per-step `StepFoldingStatus` (`Folded`, `Disabled`, or `LocalOnly { reason }`).

### Connector-Side Capabilities (`ScanCapabilities`) and the Gap

In `Engines/ETL/crates/etl-connectors/src/scan.rs:7-16`:
- `ScanCapabilities` advertises only `projection`, `predicates`, `limit`, and `schema_evolution`.
- **Documented Gap**: `ScanCapabilities` has **no `sort` or `aggregate` fields**, and `etl-connectors` does not ship a generic `Connector`-to-`FoldableSource` adapter in production code (adapters in `sql_live_folding.rs` and `power_query_exercises.rs` exist in integration test suites only). Connectors that do not implement `FoldableSource` fall back to local execution in `TransformEngine` after `open_batches` / `read_arrow`.

## Streaming, Batching, Cancellation, and Resource Limits

### Batching & Pull-Based Streaming

- **`TRANSFORM_BATCH_ROWS = 65_536`** (`compiler.rs:44`): Configures DataFusion's `SessionConfig::with_batch_size(65_536)` with `target_partitions(2)`.
- **`StreamingTableProvider` / `PullBatchStream`** (`streaming.rs:49-229`): Wraps a `StreamingBatchSource` (`etl-connectors` `ArrowBatchReader`), pulls one `RecordBatch` at a time, appends monotonic `__etl_row_seq` on the fly, and checks `CancellationToken` on every `poll_next`.
- **`OperatorStreamingClass`** (`compiler.rs:173-230`): Classifies every `TransformOp` as `Streaming` (23 ops), `PartiallyBlocking` (2 ops: `LimitRows`, `SkipRows`), `SortDependent` (1 op: `SortRows`), `GlobalAggregate` (2 ops: `GroupAggregate`, `Pivot`), or `Blocking` (9 ops: `Distinct`, `FillNulls`, `KeepLastRows`, `SampleRows`, `PromoteHeaders`, `RemoveEmptyColumns`, `Transpose`, `Join`, `FuzzyJoin`, `Append`).

### Cooperative Cancellation (`CancellationToken`)

`CancellationToken` (`domain.rs:187-211`) wraps an `Arc<AtomicBool>`. When cancelled:
- `TransformEngine` aborts before each step and on each `BatchStream::next()` / `collect_physical` stream poll, returning `TransformError::Cancelled`.
- `MContext` checks `check_cancel` at `eval_expr`, `resolve_name`, and `invoke_function`, returning `TransformError::Cancelled` (which cannot be swallowed by `try ... otherwise`).

### Memory & Spill Budgets

| Mechanism | Scope | Defaults / Rules | Source Reference |
|---|---|---|---|
| `CoordinatedMemoryPool` | DataFusion execution + shared `AtomicU64` | Enforces `budget_bytes.max(1 MiB)`, tracks `peak_bytes`, maps OOM to `TransformError::ResourceLimit` | `resource.rs:18-130` |
| `build_runtime_env` | DataFusion disk spill | Configures `DiskManagerBuilder` with optional `spill_dir` and `max_spill_bytes` | `resource.rs:134-154` |
| `EtlMemoryBudget` | `etl-connectors` ingestion | Defaults: `max_bytes = 512 MiB`, `max_session_bytes = 1 GiB`, `max_rows = 1_000_000`, `max_columns = 1_024`, `max_cells = 8_000_000` | `etl-connectors/src/domain.rs:243-266` |
| `StepCache` | `TransformEngine` step/query cache | Bounded by `cache_budget_bytes`; FIFO/LRU eviction; skips entries larger than `max_bytes` | `compiler.rs:537-587` |
