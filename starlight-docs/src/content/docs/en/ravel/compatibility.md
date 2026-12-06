---
title: Compatibility and Divergences
description: Ravel DAX compatibility matrix, Prisma V1.0 threshold set, intentional ADR divergences, non-DAX Ravel extensions, and unimplemented constructs.
sidebar:
  label: Compatibility and Divergences
---

Ravel tracks DAX compatibility rigorously by area and evidence tier in `Engines/Ravel/docs/DAX_COMPATIBILITY.md` and `Documentation/catalogs/ravel-compatibility.json`.

> **Certification Boundary (`C-TST-02`):** **Ravel has zero live Power BI Desktop or SSAS Tabular differential certification.** External XMLA differential verification (`tooling/powerbi-differential.ps1`) is blocked externally on macOS. All `SUPPORTED_VERIFIED` verdicts in Ravel documentation and catalogs represent **documented-tier** verification against published Microsoft Learn / DAX Guide expectations (`tests/fixtures/dax_differential.tsv`, `tests/fixtures/dax_model/*.json`) and local regression suites.

## Status Taxonomy

| Status | Meaning |
|---|---|
| `SUPPORTED_VERIFIED` | Implemented and verified locally at the documented tier against page-backed reference fixtures and regression tests (no live Microsoft engine certification). |
| `SUPPORTED_LOCAL_ONLY` | Implemented and verified with Ravel-authored tests only; no reproducible page-backed fixture exists. |
| `PARTIAL` | Implemented for a documented subset; named limits or deferred edge cases remain. |
| `KNOWN_DIVERGENCE` | Intentionally or explicitly differs from Microsoft DAX / Excel behavior per an accepted ADR or documented profile constraint. |
| `UNSUPPORTED` | Not implemented or explicitly excluded from Ravel V1.0 scope. |
| `RAVEL_EXTENSION` | Ravel-specific function or host capability not present in Microsoft DAX (zero DAX compatibility claim). |

## Prisma V1.0 17-Area Threshold Set

For Prisma V1.0's core BI workflow (importing tables, defining relationships, authoring measures, grouping/filtering visuals, time intelligence, and formatting values), Ravel defines a **17-area threshold set** (`T1`–`T17`). All 17 areas reached `Complete` at the **documented tier** on `2026-11-24` (with `certified_tier` remaining `OPEN`):

| ID | Area | Status | Primary ADRs |
|---|---|---|---|
| `T1` | Object references | `SUPPORTED_VERIFIED` | ADR 0015, ADR 0022 |
| `T2` | Values and coercion | `SUPPORTED_VERIFIED` | ADR 0011, ADR 0021, ADR 0024, ADR 0026 |
| `T3` | Literals and operators | `SUPPORTED_VERIFIED` | ADR 0005, ADR 0011, ADR 0015, ADR 0022, ADR 0024 |
| `T4` | Variables and evaluation scope | `SUPPORTED_LOCAL_ONLY` | ADR 0029 |
| `T5` | Date values | `SUPPORTED_VERIFIED` | ADR 0011, ADR 0024 |
| `T6` | Relationships | `SUPPORTED_VERIFIED` | ADR 0013, ADR 0020, ADR 0022, ADR 0023 |
| `T7` | Measures and row/filter context | `SUPPORTED_VERIFIED` | ADR 0022, ADR 0027 |
| `T8` | `CALCULATE` and filters | `SUPPORTED_VERIFIED` | ADR 0025, ADR 0027 |
| `T9` | Table expressions | `SUPPORTED_VERIFIED` | ADR 0028, ADR 0029 |
| `T10` | Standard function library | `SUPPORTED_VERIFIED` | ADR 0015, ADR 0022, ADR 0024 |
| `T11` | `DIVIDE` | `SUPPORTED_VERIFIED` | ADR 0005 |
| `T12` | Median aggregates | `SUPPORTED_VERIFIED` | ADR 0021 |
| `T13` | Variance aggregates | `SUPPORTED_VERIFIED` | — |
| `T14` | Percentile (inclusive) | `SUPPORTED_VERIFIED` | ADR 0012 |
| `T15` | Percentile (exclusive) | `SUPPORTED_VERIFIED` | ADR 0012 |
| `T16` | Time intelligence / locale | `SUPPORTED_VERIFIED` | ADR 0004, ADR 0011, ADR 0014, ADR 0015, ADR 0018 |
| `T17` | `FORMAT` | `SUPPORTED_VERIFIED` | ADR 0011, ADR 0021 |

## Additional Areas Outside the Threshold Set

| Area | Status | Notes |
|---|---|---|
| Date construction, clock, and workday functions (`DATE`, `DATEVALUE`, `TIME`, `TIMEVALUE`, `NETWORKDAYS*`, `WORKDAY*`, `YEARFRAC`, `NOW`/`TODAY`/`UTCNOW`/`UTCTODAY`) | `SUPPORTED_VERIFIED` | ISO-only parsing; clock functions require `Model::set_evaluation_timestamp` (`ADR 0011`). |
| `CONVERT` and `VALUE` | `SUPPORTED_VERIFIED` | Locale-invariant parsing; `VARIANT` rejected as target (`ADR 0021`, `ADR 0026`). |
| Extended math, combinatorics, bitwise, and random (`CEILING`, `FLOOR`, `ISO.CEILING`, `MROUND`, `ODD`/`EVEN`, `FACT`, `COMBIN*`, `PERMUT`, `BIT*`, `RAND*`) | `SUPPORTED_VERIFIED` | Bounded integer domains `+/-(2^53 - 1)` for bitwise/parity/random. |
| Specialized aggregates (`PRODUCT*`, `AVERAGEA`, `MINA`/`MAXA`, `GEOMEAN*`, `HARMEAN*`) | `SUPPORTED_VERIFIED` | `GEOMEAN`/`HARMEAN` reject non-positive numbers. |
| DAX financial functions (`PMT`, `PV`, `FV`, `RATE`, `NPER`, `XNPV`, `XIRR`, bonds, depreciation) | `SUPPORTED_VERIFIED` | Local regressions against published Learn examples; deterministic solver bounds on `RATE`/`YIELD`/`XIRR`. |
| Parent-child hierarchy (`PATH`, `PATHITEM*`, `PATHLENGTH`, `PATHCONTAINS`) | `SUPPORTED_LOCAL_ONLY` | Cycle detection and `\|` separator validation covered locally. |
| `INFO.*` metadata views (`INFO.TABLES`, `INFO.COLUMNS`, `INFO.MEASURES`, `INFO.RELATIONSHIPS`, `INFO.CALCULATIONGROUPS`, `INFO.CALCULATIONITEMS`, `INFO.ROLES`) | `SUPPORTED_LOCAL_ONLY` | Local conformance tests (`tests/suite/info_metadata.rs`). |
| Calculated columns, `EARLIER`, `EARLIEST` | `PARTIAL` | Materialized at declaration; formulas not persisted in `.rvpm`; batch size cap 1,024. |
| `SUMMARIZECOLUMNS` | `PARTIAL` | `SelfValue`, multi-table chains, shared fact, `1:1`, unrelated pairs, `NONVISUAL`, `ROLLUP*`; `ROLLUP` restricted on `1:1` and deep chains. |
| Window functions (`ROWNUMBER`, `RANK`, `INDEX`, `OFFSET`, `WINDOW`) | `PARTIAL` | Supports `ORDERBY`, `PARTITIONBY`, `MATCHBY`, and `CALCULATE` filter mode; inferred relation uses incoming context; `OFFSET`/relative `WINDOW` require row context. |
| DAX Query Language (`DEFINE` / `EVALUATE` / `ORDER BY` / `START AT`), `DEFINE FUNCTION`, `DEFINE COLUMN` | `PARTIAL` | `readonly_query_v1`; constant `START AT` only; no XMLA `@parameters`. |
| Calculation groups & dynamic format strings | `PARTIAL` | Unique precedence required; Ravel emits format metadata without rendering (`ADR 0030`, `ADR 0031`). |
| Row-Level Security (`SecuredModel`) | `PARTIAL` | Additive roles, independent security graph, `USERNAME()`/`USERPRINCIPALNAME()`; OLS hidden tables/columns not implemented (`ADR 0034`). |
| Arrow / DataFusion physical backend | `PARTIAL` | Accelerates supported direct single/grouped aggregates; falls back to row oracle for `1:1`, non-default collations, and complex expressions (`ADR 0003`, `ADR 0016`). |

## Intentional and Documented Divergences

| ID | Feature / Expression | Microsoft DAX | Ravel Behavior | ADR / Reference |
|---|---|---|---|---|
| `DIV-001` | `1 / 0`, `-1 / 0`, `0 / 0`, `4 / BLANK()`, `BLANK() / BLANK()` | Returns `+Inf`, `-Inf`, `NaN`, `+Inf`, `BLANK` | Raises `DivisionByZero` / `NonFinite` (`DIVIDE` is the guarded ratio) | `ADR 0005` (intentional) |
| `DIV-002` | `DATESWTD`, `TOTALWTD`, `STARTOFWEEK`, `ENDOFWEEK`, `NEXTWEEK`, `PREVIOUSWEEK` | Requires a named Calendar tagging a `Week` category column | Uses marked date column and declared week start (default ISO Monday; diverges on `dateswtd-2008-08-14`) | `ADR 0004`, `ADR 0014`, `ADR 0018` (intentional) |
| `DIV-003` | `CLOSINGBALANCE*` / `OPENINGBALANCE*` | Evaluates at last calendar date of period | Searches backward for last date in marked column where expression is non-`BLANK` | `ADR 0004` (intentional) |
| `DIV-004` | `DECIMAL` precision and range | Variable/wider decimal scale | Both `CURRENCY` and `DECIMAL` map to `Value::Decimal(i64)` at fixed scale 4 | `ADR 0021` (intentional) |
| `DIV-005` | `FORMAT` locale and text pass-through | Honors model culture and Windows LCIDs | Fixed `en-US` profile; rejects non-`en-US` locale; returns text unchanged | `ADR 0011` (intentional) |
| `DIV-006` | `ALLSELECTED` conflict `M15` | Inner iterator row wins (`40`) | Explicit filter wins over iterator row (`60`) | `ADR 0027` (open named limit) |
| `DIV-007` | Window inferred relation & `OFFSET`/`WINDOW` context | Inferred relation uses `ALLSELECTED()`; works over filter context | Inferred relation uses incoming filter context; `OFFSET` and relative/partitioned `WINDOW` require row context | `DAX_COMPATIBILITY.md` |
| `DIV-008` | `FACT(non-integer)` & `BIT*` 64-bit overflow | `FACT` mentions truncation; `BITLSHIFT`/`BITRSHIFT` wrap at 64 bits | `FACT` refuses fractional inputs; `BIT*` bounds inputs/results to `+/-(2^53 - 1)` and shift `<= 62` | `RAVEL_SPEC.md` |
| `DIV-009` | `ADDMISSINGITEMS` restored rows | Re-evaluates extension measures on restored rows | Leaves all non-grouping columns (including measures) `BLANK` on restored rows | `DAX_COMPATIBILITY.md` |
| `DIV-010` | Calculated-column cycles & scalar `VAR` table-name shadowing | Two context-transition columns sharing a measure may cycle; `VAR` cannot reuse table names | Sequential materialization drops formula graph; self-cycles fail (`MeasureCycle`); scalar `VAR` allows table-name shadowing while table `VAR` rejects it | `DAX_COMPATIBILITY.md` |
| `DIV-011` | Calculation group duplicate precedence | Implementation-defined tie handling | Rejects duplicate precedence values deterministically | `ADR 0030` (intentional) |

## Non-DAX Ravel Extensions (`RAVEL_EXTENSION`)

These features are specific to Ravel and carry **no** Microsoft DAX compatibility claim:

- **`CORREL(Table[X], Table[Y])`:** Pearson correlation coefficient over two columns of the same table (`ADR 0012`). Not a Microsoft DAX function (404 on Microsoft Learn DAX reference; adapted from Excel `CORREL` with overflow-safe scaling and exact scale-4 `Decimal` differencing).
- **`NPV(table, values, rate)` and `IRR(table, values[, guess])`:** Periodic discounted cash-flow functions adapted from Excel definitions to Ravel's table-iterator model (`RAVEL_SPEC.md`). Microsoft DAX defines only irregular-schedule `XNPV` and `XIRR`.
- **`Model::week_of_year(date)`:** Rust API method returning `(week_year, week)` under the declared calendar (`ADR 0018`).
- **Host-only AI Extensions (`ADR 0009`):** `Extensions::resolve` / `resolve_job` invoked exclusively by the host application with mandatory `Job`, per-call `Consent`, and `.rvxr` recordings. Zero formula-visible `AI(...)` syntax exists.

## Explicitly Unsupported Constructs (`UNSUPPORTED`)

- **`DETAILROWS` and `SAMPLE`:** `DETAILROWS` is reserved in `BUILTIN_FUNCTION_NAMES` (preventing UDF collision) and `SAMPLE` appears in helper lists, but neither has validation or evaluation support.
- **Excel-only statistical names:** `QUARTILE.INC`, `QUARTILE.EXC`, and `COVARIANCE.S` (`ADR 0012`; use `PERCENTILE.INC`/`PERCENTILE.EXC` at `k = q / 4`).
- **Multi-calendar and non-Gregorian time intelligence:** Multiple calendars per model, calendar category columns (`Year`/`Quarter`/`Month`/`Week` tagged columns), `4-4-5` retail calendars, `DATEADD` `Extension`/`Truncation`, and `DATESINPERIOD` `EndBehavior` (`ADR 0014`, `ADR 0018`).
- **Formatting & type exclusions:** `DATATABLE` `DATETIME` columns, `FORMAT` non-`en-US` locales and `[Red]` color/conditional sections, `Variant` columns (`ADR 0026`), and locale-dependent date/number parsing (`ADR 0011`, `ADR 0015`).
- **Visual calculations & OLS:** Visual calculation axes (`ROWS`, `COLUMNS`, `Reset`) belong to the host presentation layer; Object-Level Security (`hidden_tables`/`hidden_columns`) is not implemented in Ravel.
