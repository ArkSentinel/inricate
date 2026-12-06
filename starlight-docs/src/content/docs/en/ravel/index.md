---
title: Ravel DAX Engine
description: Overview of the Ravel clean-room DAX formula and semantic engine, its Arrow and DataFusion hybrid architecture, and its compatibility boundaries.
sidebar:
  label: Overview
---

Ravel (`Engines/Ravel`) is a standalone, clean-room Rust implementation of the DAX formula language, tabular semantic model, and query execution engine. It is developed from public language specifications and independently authored test suites, with zero proprietary Microsoft source code, binaries, or runtime dependencies.

> **Compatibility Disclaimer:** Ravel is a clean-room implementation. **Ravel has zero live Power BI Desktop or SQL Server Analysis Services (SSAS) Tabular differential certification.** External XMLA differential testing (`C-TST-02`) is blocked externally on macOS. Areas marked as verified in this documentation reflect **documented-tier** verification against published Microsoft Learn / DAX Guide page-backed expectations and local regression suites, not live Microsoft engine certification.

## Architectural Boundary

Ravel separates language semantics from physical acceleration (`ADR 0001`, `ADR 0006`, `ADR 0016`):

```mermaid
flowchart TD
    Input["DAX Formula / Query (UTF-8)"] --> LexParse["Lexer & Parser (locale-invariant)"]
    LexParse --> Validate["Semantic Binder & Validator (Model)"]
    Validate --> Reference["Canonical Row Reference Evaluator (Table::rows)"]
    Validate --> VectorGuard{"Accelerated Shape Eligible?"}
    VectorGuard -- "Yes (supported single/grouped aggregates)" --> ArrowCache["Derived Apache Arrow 59 RecordBatch"]
    ArrowCache --> DataFusion["Apache DataFusion 55 Physical Execution"]
    DataFusion --> ParityResult["Exact Value Parity Output"]
    VectorGuard -- "No (1:1, non-default collation, complex measures)" --> Reference
    Reference --> ParityResult
```

### Canonical Row Storage vs. Derived Arrow Caching

- **Canonical Storage (`Table::rows`):** Ravel stores tables in typed row-major Rust memory (`Value` cells with inferred `DataType` per column). Following `ADR 0016`, Apache Arrow was evaluated as canonical storage and rejected for V1.0 to preserve deterministic row-level semantics, mutability boundaries, and API stability.
- **Arrow 59 & DataFusion 55 Acceleration (`ADR 0003`):** Typed Arrow `RecordBatch` buffers are lazily derived from canonical row storage and cached per table (using `Decimal128(38, 4)` for fixed-point decimals). Explicit DataFusion entry points (`sum_datafusion`, `average_datafusion`, `median_datafusion`, `varp_datafusion`, `vars_datafusion`, `stdevp_datafusion`, `stdevs_datafusion`, `percentile_inc_datafusion`, `percentile_exc_datafusion`, `evaluate_grouped_datafusion`, and `evaluate_grouped_datafusion_job`) accelerate supported direct aggregates over a fact table and one-hop lookups.
- **Deterministic Fallback:** Whenever a query involves one-to-one (`1:1`) relationships, non-default ICU text collations on grouping keys, unknown-member fact groupings, non-literal percentile `k`, or complex measure expressions, execution falls back deterministically to the canonical row evaluator (`tests/suite/datafusion_parity.rs`, `tests/suite/datafusion_grouped_routes.rs`).

## Core Capabilities

| Subsystem | Key Features | Primary ADRs |
|---|---|---|
| **Expression Language** | Lexer/parser with `//`, `--`, `/* */` comments, `VAR...RETURN`, `IN` (scalar/tuple/table), `{...}`/`ROW`/`DATATABLE` constructors, `dt"..."` date literals | ADR 0011, ADR 0015, ADR 0024 |
| **Type System** | `Number(f64)`, `String(String)`, `Boolean(bool)`, `DateTime(f64)`, `Decimal(i64)` (scale 4), `Blank`; no variant column type | ADR 0011, ADR 0021, ADR 0026 |
| **Evaluation Context** | Row context, filter context, context transition, `ManyToOne` (`Single`/`Both`), `ManyToMany`, `OneToOne`, 3-level `ALLSELECTED` shadow stack, `SelfValue` in `SUMMARIZECOLUMNS` | ADR 0013, ADR 0020, ADR 0023, ADR 0027, ADR 0028 |
| **Query Language** | Read-only `DEFINE` (`MEASURE`, `VAR`, `TABLE`, `COLUMN`, `FUNCTION`), multiple `EVALUATE` sets, `ORDER BY`, `START AT`, `QueryTable::to_arrow_record_batch()`, `execute_query_pages` | ADR 0029, ADR 0032, ADR 0033 |
| **Enterprise Modeling** | Calculation groups (`SELECTEDMEASURE*`), dynamic format strings, call-scoped Row-Level Security (`SecuredModel`), `INFO.*` metadata views | ADR 0030, ADR 0031, ADR 0034 |
| **Execution Governance** | Opt-in `Job` / `JobLimits` (`max_rows`, `max_duration`, `max_memory_bytes`), cooperative `Cancel`, host-only AI extensions (`Extensions`) | ADR 0008, ADR 0009 |
| **Persistence & Interchange** | Versioned `.rvpm` projects (v1..v21), `.rvds` datasets (v1..v4), atomic publication (`fsync` + hard link), CSV, Parquet (256 MiB / 1M row limits) | ADR 0006, ADR 0010, ADR 0017 |

## Public API & Pre-1.0 Contract

Ravel's Rust crate surface is documented in `Engines/Ravel/docs/API.md` (260 reachable public items). Evaluation methods take `&self`, allowing a single `Arc<Model>` to serve concurrent queries safely across threads with per-query isolated `EvalCtx` state.

## Documentation Map

- [Grammar and Syntax](./fundamentals/grammar-and-syntax/): Formal grammar, lexical rules, comments, identifiers, literals, operators, precedence, and `VAR...RETURN`.
- [Data Types and BLANK](./fundamentals/data-types-and-blank/): Ravel value types, scale-4 decimals, date serials, `BLANK` semantics, type conversions, `=` vs `==`, and error kinds.
- [Evaluation Model](./evaluation-model/): Row context, filter context, context transition, relationships, virtual table lineage, `ALLSELECTED` shadow stack, calculation groups, and RLS.
- [Query Language](./query-language/): `EVALUATE`, `DEFINE` statements, `ORDER BY`, `START AT`, paged execution, cancellation, and `JobLimits`.
- [Compatibility and Divergences](./compatibility/): Prisma V1.0 threshold set, compatibility status matrix, intentional ADR divergences, Ravel extensions, and unimplemented constructs.
