---
title: DAX Query Language
description: Read-only DAX query execution in Ravel (DEFINE MEASURE/VAR/TABLE/COLUMN/FUNCTION, EVALUATE, ORDER BY, START AT), query-scoped isolation, paging, cancellation, and JobLimits.
sidebar:
  label: Query Language
---

Ravel exposes a non-mutating, read-only DAX query frontend (`readonly_query_v1`, `ADR 0029`) through `ravel::parse_query` (`Engines/Ravel/src/query.rs`) and `Model::execute_query`, `Model::execute_query_job`, and `Model::execute_query_pages` (`Engines/Ravel/src/model/query_eval.rs`).

All query execution methods borrow `&self`, allowing concurrent execution over a shared `Arc<Model>` without modifying model tables, measures, or metadata.

## Query Structure

```dax
DEFINE
    VAR TaxRate = 0.10
    MEASURE Sales[NetWithTax] = SUM(Sales[Amount]) * (1 + TaxRate)
    COLUMN Sales[LineTax] = Sales[Amount] * TaxRate
    TABLE HighValue = FILTER(Sales, Sales[Amount] > 100)
    FUNCTION ApplyDiscount = (amount: DOUBLE VAL, pct: DOUBLE VAL = 0.1) => amount * (1 - pct)

EVALUATE
    SUMMARIZECOLUMNS(
        Products[Category],
        "Total", [NetWithTax],
        "Discounted", SUMX(HighValue, ApplyDiscount(HighValue[Amount]))
    )
ORDER BY
    [Total] DESC,
    Products[Category] ASC
START AT
    1000
```

## `EVALUATE` and Multiple Result Tables

A query must contain at least one `EVALUATE <table_expression>` statement. Multiple `EVALUATE` statements in a single query share the query's `DEFINE` block and execute sequentially, returning `QueryOutput { results: Vec<QueryResultSet> }`.

Each `QueryResultSet` carries its zero-based statement `index` and a typed `QueryTable`:

- `columns: Vec<QueryColumn>` (`name`, inferred `DataType`, and uniform `format_string: Option<String>`).
- `rows: Vec<Vec<Value>>`.
- `cell_format_strings: Vec<Vec<Option<String>>>` (aligned row-major with `rows` for row-varying dynamic formats per `ADR 0031`).
- `QueryTable::to_arrow_record_batch()` converts the result directly into an Apache Arrow `RecordBatch` (preserving `Decimal128(19, 4)`, `Date32` / `Timestamp(Millisecond, None)`, and `"ravel.format_string"` field metadata).

## `DEFINE` Declarations

Definitions in `DEFINE` are scoped strictly to the current query execution and disappear when the query finishes:

### `DEFINE MEASURE`

- Syntax: `DEFINE MEASURE Table[Name] = <expr>`, `'Table'[Name] = <expr>`, or `[Name] = <expr>`.
- Binds via `measure_binding::enter_parsed` in the query's isolated `EvalCtx`.
- Shadows registered model measures of the same case-insensitive name for that query.
- Unqualified `[Name]` resolves uniquely; qualified `Table[Name]` resolves by table and name.

### `DEFINE VAR`

- Syntax: `DEFINE VAR <name> = <expr>`.
- Evaluates once in definition scope. Supports both scalar values and materialized table expressions (retaining schema and lineage).
- A table-valued `DEFINE VAR` cannot reuse an existing model table name (`InvalidName`).

### `DEFINE TABLE`

- Syntax: `DEFINE TABLE <name> = <table_expr>`.
- Materializes a query-local calculated table once under definition scope (charged against `JobLimits::max_memory_bytes` when running inside a `Job`).
- Rejects collisions with existing model table names or duplicate `DEFINE VAR`/`TABLE` names.

### `DEFINE COLUMN` (`ADR 0032`)

- Syntax: `DEFINE COLUMN Table[Column] = <expr>`.
- Creates a read-only virtual column overlay on an existing physical model table without mutating `Model`.
- Supports forward and backward dependencies across `DEFINE COLUMN` definitions on the same or related tables, detects direct and mutual cycles (`MeasureCycle`), and supports `RELATED(...)`, `DEFINE VAR`, `MEASURE`, `TOPN`, `FILTER`, `SELECTCOLUMNS`, `ADDCOLUMNS`, `SUM`, and `DISTINCT`.
- Cannot collide case-insensitively with an existing physical column on the target table.
- Under a `Job`, virtual column cache entries reserve memory and release it when the query completes. Cache entries are cleared between separate `EVALUATE` statements when context-dependent.

### `DEFINE FUNCTION` (Query-Scoped UDFs)

- Syntax: `DEFINE FUNCTION Name = ([param[: Type [VAL|EXPR]] [= default], ...]) => <body>`.
- Supports up to `256` parameters, optional default expressions (evaluated in lexical definition scope), positional calls, omitted argument slots (e.g., `Add(1, , 5)`), nested and forward calls, and namespaced UDF names (`Math.Clamp`).
- **Parameter types & modes (`query.rs`, `call_dispatch.rs`, `tests/suite/query_conformance.rs`):**
  - `AnyVal` (default), `Variant` / `SCALAR` / `SCALAR Variant` (preserves scalar subtypes), `Int64`, `Double`, `Boolean`, `String`, `DateTime`, `Decimal` / `Currency`, `Numeric`, `Table`, `AnyRef` (`EXPR` mode only), and `EXPR`.
  - Both `VAL` (eager evaluation at call site) and `EXPR` (deferred evaluation in body context) passing modes are supported.
- **Restrictions:** Cannot shadow built-in DAX functions (`BUILTIN_FUNCTION_NAMES`) or reserved query keywords; cannot read caller-local `VAR` bindings; recursive UDF call graphs are rejected as `MeasureCycle`.

## `ORDER BY` and `START AT`

- **`ORDER BY <expr> [ASC | DESC], ...`:** Evaluates sort expressions in each output row's context (default `ASC`), inferring a single comparable `OrderDomain` per sort key (`ADR 0024` / model ICU collation for text) and preserving relative order for ties.
- **`START AT <const>, ...`:**
  - Requires an `ORDER BY` clause and cannot specify more expressions than `ORDER BY` (`query.rs:917-937`).
  - Accepts **constant** expressions only: numeric literals (including unary `+`/`-`), string literals, `TRUE`/`FALSE`, `BLANK`/`BLANK()`, and `dt"..."` date literals. Variables, column references, arithmetic expressions, function calls, and XMLA `@parameter` placeholders are rejected.
  - Distinguishes `BLANK` from `0` and `""` (`START AT 0` skips `BLANK`; `START AT BLANK()` includes `BLANK`).

## Query-Scoped Isolation and Concurrency

Every `execute_query*` call creates a fresh `EvalCtx`, `EvalScope`, virtual-column cache, and query-function visibility table. Multiple threads can invoke `execute_query`, `execute_query_job`, or `execute_query_pages` concurrently on a single `Arc<Model>` without lock contention on model metadata or cross-query leakage.

## Paged Query Execution (`execute_query_pages`, `ADR 0033`)

For large result sets or streaming consumers, `Model::execute_query_pages` (and `SecuredModel::execute_query_pages`) delivers rows in bounded chunks:

```rust
pub struct QueryPageOptions {
    pub page_size: usize,            // Must be > 0 (Arity error if 0)
    pub max_result_rows: Option<usize>, // Cumulative row cap across all EVALUATE statements
}

pub struct QueryResultPage {
    pub result_index: usize,         // Zero-based EVALUATE statement index
    pub row_offset: usize,           // Zero-based row offset after ORDER BY and START AT
    pub is_final: bool,              // True on the final page of this result set
    pub table: QueryTable,           // Schema + chunk rows + aligned cell_format_strings
}
```

- **Order and `START AT`:** Complete `ORDER BY` and `START AT` semantics apply before slicing pages; `row_offset` reflects the post-sort, post-`START AT` stream.
- **Empty results:** An empty `EVALUATE` result emits a single zero-row `QueryResultPage` with `is_final: true` so the consumer observes the output schema and static column formats.
- **Cumulative row cap (`max_result_rows`):** Evaluated across all `EVALUATE` statements in the query. Exceeding the cap raises `ModelErrorKind::ResourceLimit { limit: "query result rows" }` rather than silently truncating.
- **Streaming vs. materialization:** Direct physical table scans without `ORDER BY` stream pages without materializing the entire output table first; global `ORDER BY` and complex table expressions materialize intermediate frames charged against `JobLimits::max_memory_bytes`.

## Cooperative Cancellation and `JobLimits` (`ADR 0008`, `ADR 0033`)

`execute_query_job` and `execute_query_pages` accept a `Job`:

- **Cooperative cancellation (`Cancel`):** Checked before each page, at query/evaluate boundaries, and within `1,024` visited work rows in scans, iterators, `FILTER`, `TOPN`, `RANKX`, `CONCATENATEX`, and grouped aggregates (or per `131,072`-row DataFusion page). Cancellation returns `Ok(JobOutcome::Cancelled(Cancellation { job, stage, rows }))` rather than `Err`.
- **`JobLimits`:**
  - `max_rows: Option<u64>`: Bounds visited work rows across selection, iterators, and aggregates (`ResourceLimit { limit: "job row budget" }`).
  - `max_duration: Option<Duration>`: Wall-clock deadline (`ResourceLimit { limit: "job time budget" }`).
  - `max_memory_bytes: Option<u64>`: Declared query-held byte accounting (`ResourceLimit { limit: "job memory budget" }`). Pre-allocation reservations guard `ORDER BY` keys, `TOPN` row/key buffers, `SUBSTITUTEWITHINDEX` sort keys, `FILTER`, `DEFINE COLUMN` caches, `DEFINE TABLE`/`VAR` materializations, window buffers, and delivered `QueryResultPage` buffers before allocations occur.

## Partial and Unsupported Query Constructs

| Construct | Status | Behavior / Restriction |
|---|---|---|
| XMLA `@parameter` in `EVALUATE` / `START AT` | Unsupported | Rejected at parse time (`START AT values must be constants`) |
| `DEFINE COLUMN` on a `DEFINE TABLE` target | Unsupported | Only physical model tables are valid `DEFINE COLUMN` targets |
| `DEFINE COLUMN` as relationship key | Unsupported | Virtual columns do not establish model relationships |
| `DETAILROWS(...)` | Unsupported | Reserved in `BUILTIN_FUNCTION_NAMES`; fails validation/evaluation |
| `SAMPLE(...)` | Unsupported | Listed in internal dispatch table only; unimplemented |
| Visual calculation axes (`ROWS`, `COLUMNS`, `Reset`) | Unsupported | Host visual responsibility; rejected as unknown table/name |
