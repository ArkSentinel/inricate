---
title: Evaluation Model
description: Row context, filter context, context transition, relationship propagation, virtual table lineage, ALLSELECTED shadow stack, calculation groups, and RLS security in Ravel.
sidebar:
  label: Evaluation Model
---

Ravel evaluates DAX formulas inside an immutable `EvalScope` containing five isolated components (`Engines/Ravel/src/model/binder.rs`, `filter_context.rs`, `calculate/`):

1. **Selected rows bitmasks (`selected`):** Per-table boolean row selection resulting from active filter propagation.
2. **Active filters (`filters`):** Report slicers, `CALCULATE` predicates, `CROSSFILTER`/`USERELATIONSHIP` modifiers, and context-transitioned row filters.
3. **Shadow context stack (`shadow`):** The 3-level stack backing `ALLSELECTED` (`ADR 0027`).
4. **Row context stack (`row_context`):** Ordered stack of `RowFrame` entries pushed by iterators, calculated columns, or `DEFINE COLUMN`.
5. **Security masks (`SecuredModel`):** Independent row-level security masks (`ADR 0034`) that survive all DAX filter modifiers.

```mermaid
flowchart LR
    HostFilters["Host Filters / Slicers"] --> Select["Model::select (Propagation & Ambiguity Check)"]
    CalcMods["CALCULATE / CALCULATETABLE Modifiers"] --> Select
    RowCtx["Row Context (Iterators)"] -- "Context Transition ([Measure] / CALCULATE)" --> CalcMods
    Shadow["Shadow Stack (L1 / L2 / L3)"] -. "ALLSELECTED Restore" .-> CalcMods
    RLS["RLS Security Masks (SecuredModel)"] ==> FinalMask["Effective Physical Row Selection"]
    Select --> FinalMask
```

## Row Context

A **row context** represents a current row of a table or projected table expression. Ravel creates row contexts in:

- **Row iterators:** `SUMX`, `AVERAGEX`, `MINX`, `MAXX`, `COUNTX`, `COUNTAX`, `PRODUCTX`, `MEDIANX`, `VARX.P`, `VARX.S`, `STDEVX.P`, `STDEVX.S`, `GEOMEANX`, `HARMEANX`, `CONCATENATEX`, `RANKX`, `XNPV`, `XIRR`, `NPV`, `IRR`.
- **Table iterators and projectors:** `FILTER`, `ADDCOLUMNS`, `SELECTCOLUMNS`, `GENERATE`, `GENERATEALL`, `TOPN`, `GROUPBY` (`CURRENTGROUP`), and window functions (`ROWNUMBER`, `RANK`, `INDEX`, `OFFSET`, `WINDOW`).
- **Calculated columns:** `Model::add_calculated_column`, `Model::add_calculated_columns`, and query-scoped `DEFINE COLUMN`.

### Accessing Values in Row Context

- **`Table[Column]` / `[Column]`:** Reads the column from the innermost active `RowFrame` exposing that table or projected lineage. If the same table is iterated twice in nested iterators, the inner frame shadows the outer frame.
- **`EARLIER(column[, level])` / `EARLIEST(column)`:** Walks outward through `row_context` frames that actually expose `column` (frames over unrelated tables do not increment `level`). Non-positive integer levels raise `Domain`; unreachable levels raise `RowContext`.
- **`RELATED(Lookup[Column])`:** Traverses an active regular (`ManyToOne` or `OneToOne`) relationship from the current row context, bypassing filter context on the lookup table. Missing or `BLANK` keys return `BLANK`. Fails with `RowContext` if no matching row context exists or if the relationship is `ManyToMany`.
- **`RELATEDTABLE(ManyTable)`:** Evaluates the matching rows on the many side (or opposite side of `1:1`) for the current lookup row context.

## Filter Context and Modifiers

A **filter context** is a set of active predicates and relationship overrides evaluated via `Model::select` to determine which physical rows of each table are visible.

### `CALCULATE` and `CALCULATETABLE`

`CALCULATE(expression, filter1, filter2, ...)` and `CALCULATETABLE(table_expr, filter1, filter2, ...)` evaluate all filter arguments in the **caller's** context, perform context transition if a row context is active, apply filter modifiers, and then evaluate the first argument.

Accepted filter argument forms (`DAX_COMPATIBILITY.md`):

- **Single-table Boolean predicates:** Column-to-scalar comparisons (`Sales[Qty] > 2`), same-table column-to-column comparisons (`Sales[Actual] > Sales[Target]`), `Table[Column] IN {...}` / `IN <table>`, tuple membership `(T[A], T[B]) IN {(...)}`, and multi-column row-by-row predicates (`T[A] = 1 && T[B] = 2`, `NOT (...)`) over a single table. Cross-table Boolean predicates are refused per DAX's single-table rule; use `FILTER(base_table, ... RELATED(...) ...)` instead.
- **Table filters:** `FILTER(Table, condition)`, `FILTER(VALUES(Table), condition)`, `FILTER(VALUES(Table[Column]), condition)`, `FILTER(DISTINCT(Table), condition)`, `FILTER(DISTINCT(Table[Column]), condition)`, `FILTER(ALL(Table | Table[Column]), condition)`, `FILTER(ALLNOBLANKROW(Table | Table[Column]), condition)`, single-column `VALUES(Table[Column])` / `DISTINCT(Table[Column])`, `TREATAS(source_table, target_col...)`, and `INDEX` / `OFFSET` / `WINDOW` table filters.
- **Filter removal modifiers:**
  - `REMOVEFILTERS()` / `REMOVEFILTERS(Table | Table[Column]...)`
  - `ALL(Table | Table[Column]...)` / `ALLNOBLANKROW(Table | Table[Column]...)` (table removal clears the expanded scope including reachable lookup tables)
  - `ALLEXCEPT(Table, Col1, ...)` (keeps filters on listed base columns and clears others in `Table`'s expanded scope)
  - `ALLCROSSFILTERED(Table)` (clears every table reachable from `Table` through active relationships in either direction)
  - `ALLSELECTED(...)` (restores from the shadow stack; see below)
- **Filter intersection and relationship modifiers:**
  - `KEEPFILTERS(filter)` intersects the new filter with incoming filters instead of overwriting them.
  - `CROSSFILTER(Col1, Col2, NONE | BOTH | ONEWAY | ONEWAY_LEFTFILTERSRIGHT | ONEWAY_RIGHTFILTERSLEFT)` overrides cross-filter direction for the call scope.
  - `USERELATIONSHIP(Col1, Col2)` activates an inactive relationship (displacing any active parallel relationship and raising its path weight).

### Row-Set Replacement Semantics

A `FILTER(Table, condition)` argument replaces all incoming filters on `Table` (unless wrapped in `KEEPFILTERS`). By contrast, a row-by-row Boolean filter (such as `T[A] = 1 && T[B] = 2`) records only the columns its predicate reads (`T[A]`, `T[B]`) and replaces incoming filters only on those columns, leaving unrelated filters on `T[C]` intact (`ADR 0025`, `DAX_COMPATIBILITY.md` case `U3`).

## Context Transition

When a **measure reference** (`[Total]`, `Sales[Total]`) or an explicit `CALCULATE` / `CALCULATETABLE` executes inside an active row context:

1. Every active `RowFrame` in `row_context` with physical column lineage converts its column values into equality filters (`Table[Column] == value`, including `BLANK`).
2. **Overwrite rule:** Transitioned row filters overwrite incoming filters on those exact columns (unless `KEEPFILTERS` is used inside `CALCULATE`).
3. **Nested iterators:** Context transition runs per column across nested frames; an inner iterator over `Table` shadows the outer row's columns for `Table` while preserving distinct columns from outer iterators over other tables (`C4`).
4. **Calculated columns without lineage:** Projected columns created by `ADDCOLUMNS`, `SELECTCOLUMNS`, `SUMMARIZE` extensions, `{...}`, `ROW`, or `DATATABLE` have no physical lineage (`None`) and do **not** generate filters during context transition.

## Relationships and Filter Propagation

Ravel enforces an acyclic active filter-propagation graph (`ModelErrorKind::RelationshipCycle`) and supports three cardinalities:

| Cardinality | Builder APIs | Direction | Join & Expansion | Unknown Blank Member | `RELATED` / `RELATEDTABLE` |
|---|---|---|---|---|---|
| **Many-to-One (`* : 1`)** | `add_relationship`, `add_bidirectional_relationship`, `add_inactive_relationship` | `Single` (one-to-many) or `Both` | `LEFT OUTER` regular expansion | Yes, synthesized for orphan fact keys | Supported (`RELATED` on many side, `RELATEDTABLE` on one side) |
| **Many-to-Many (`* : *`)** | `add_many_to_many_relationship`, `add_bidirectional_many_to_many_relationship`, `add_inactive_many_to_many_relationship` | `Single` (left-to-right) or `Both` | Limited (`INNER JOIN` key membership, no expansion) | Never synthesized | Refused (`RowContext` error, `ADR 0020`) |
| **One-to-One (`1 : 1`)** | `add_one_to_one_relationship`, `add_inactive_one_to_one_relationship` | Always `Both` (`Single` refused) | Regular `FULL OUTER JOIN` expansion | Yes, blank virtual row on either side | Supported from either side (`ADR 0023`) |

### Multi-Path Ambiguity Resolution (`ADR 0013`, `ADR 0020`)

When two distinct directed simple paths connect a source table to a target table:

1. Ravel applies Power BI's six priority tiers (`ManyToOne` single-direction paths rank higher than `Both` or `ManyToMany`; `OneToOne` ranks at the last tier).
2. Ties within the same tier resolve by path weight (`USERELATIONSHIP` raises weight; innermost nested activation wins when two `USERELATIONSHIP` calls compete).
3. Any remaining tie fails before scanning rows with `ModelErrorKind::RelationshipAmbiguity { first, second }`, naming both diverging relationships rather than picking arbitrarily by declaration order.

## Virtual Tables and Column Lineage

Table expressions return `Vec<RowFrame>` alongside schema metadata `(names, lineage)`:

- **Lineage preserved:** `Table`, `FILTER`, `VALUES`, `DISTINCT(Table[Col])`, `ALL`, `ALLNOBLANKROW`, `ALLSELECTED`, `CALCULATETABLE`, `RELATEDTABLE`, `TOPN`, `NATURALINNERJOIN`/`NATURALLEFTOUTERJOIN` (matching lineage), `INTERSECT`/`EXCEPT` (first input), `UNION` (only when all inputs share identical column lineage at that position), `SELECTCOLUMNS`/`ADDCOLUMNS` (only for direct physical column projections), and `SUMMARIZE`/`SUMMARIZECOLUMNS` grouping columns.
- **No physical lineage (`None`):** Calculated expressions in `SELECTCOLUMNS`/`ADDCOLUMNS`, `SUMMARIZE`/`SUMMARIZECOLUMNS` extension columns, `GENERATESERIES`, `{...}` constructors, `ROW`, and `DATATABLE`.

## Measure Evaluation, Dependencies, and Calculation Groups

- **Dependencies and cycles:** `Model::validate` checks all measures (including forward references) up to the 32-level nesting budget and rejects circular dependencies with `ModelErrorKind::MeasureCycle`.
- **Calculation groups (`ADR 0030`):** Registered via `Model::add_calculation_group(name, precedence, items)`. Precedence values must be unique per model (higher precedence wraps lower precedence). Single selected item rewrites explicit measure evaluation via `SELECTEDMEASURE()`, `SELECTEDMEASURENAME()`, and `ISSELECTEDMEASURE(...)`. Unfiltered or multi-selected groups follow `SelectionExpressionBehavior` (`Automatic`, `Nonvisual`, or `Visual`) or configured `noSelectionExpression` / `multipleOrEmptySelectionExpression`.
- **Dynamic format strings (`ADR 0031`):** Measures and calculation items can declare dynamic format expressions returning text or `BLANK` (with `SELECTEDMEASUREFORMATSTRING()` available inside calculation-item format expressions). Ravel emits resolved per-column or per-cell format strings in `QueryTable` without altering the underlying typed `Value`.

## `ALLSELECTED` and the 3-Level Shadow Stack (`ADR 0027`, `ADR 0028`)

To model DAX's shadow filter context accurately, `EvalScope.shadow` maintains an outermost-first stack of `ShadowFrame` entries:

1. **Level 1 (L1 — Query Root & Per-Column Restore):** Index `0` holds the query's external filters (`FrameSource::Query`). `ALLSELECTED()` walks the stack from innermost to outermost per column and returns a three-state `ShadowAnswer`: `Absent` (query's own filter, removed), `Unfiltered` (cleared by an iterator's `ALL`, left unfiltered), or `Restore(filters)` (re-applied). Explicit sibling filters set inside the current `CALCULATE` are set aside and never removed by `ALLSELECTED`.
2. **Level 2 (L2 — Iterator Frames):** Iterators push a `FrameSource::Row` frame onto the shadow stack. Row-iterating aggregates (`SUMX`, `AVERAGEX`, `MINX`, `MAXX`, `PRODUCTX`, `MEDIANX`, `VARX.*`, `STDEVX.*`, `GEOMEANX`, `HARMEANX`, `COUNTX`, `COUNTAX`) and `CONCATENATEX` also record `Clear` entries for any `ALL` / `ALLNOBLANKROW` / `REMOVEFILTERS` / `ALLEXCEPT` in their table argument (so `SUMX(ALL(Products[Category]), CALCULATE([Total], ALLSELECTED(Products[Category])))` leaves `Category` unfiltered). `FILTER`, `ADDCOLUMNS`, `SELECTCOLUMNS`, `GENERATE`/`GENERATEALL`, `TOPN`, `RANKX`, and window functions push their row frame without clears.
3. **Level 3 (L3 — `SUMMARIZECOLUMNS` Promotion & `SelfValue`):**
   - Under `SelfValue` (`ADR 0028`), filters from external related tables do not narrow `SUMMARIZECOLUMNS` group-by row domains, while still reaching extensions and measures.
   - Visible filter tables passed to `SUMMARIZECOLUMNS` are promoted into the extensions' shadow root so `ALLSELECTED()` inside extensions restores them, whereas filters wrapped in `NONVISUAL(...)` restrict only group-by rows and stay excluded from the shadow root (`E` visible vs. `NONVISUAL` in `ADR 0027`).

> **Named Limit (`ADR 0027` M15):** When an iterator row and an explicit filter target the same column, Ravel keeps the explicit filter (`60` where the SQLBI M15 audit reports `40`).

## Row-Level Security (`SecuredModel`, `ADR 0034`)

When roles are added via `Model::add_security_role(role, table, filter_expr)`:

- **Fail-closed legacy routes:** Unsecured methods (`Model::evaluate_measure`, `Model::execute_query`, etc.) return `ModelErrorKind::SecurityContextRequired`.
- **Call-scoped facade:** `Model::secure(SecurityContext::new(roles, username, userprincipalname))` validates a non-empty list of roles and returns an opaque `SecuredModel`.
- **Additive roles & independent security graph:** Selected roles' row masks on the same table are unioned; rules across tables intersect through an independent active security graph (lookup-to-fact by default, or bidirectional via `set_relationship_security_both_directions`).
- **Tamper immunity:** Security masks are applied outside DAX filter context; `CALCULATE`, `ALL`, `ALLNOBLANKROW`, `REMOVEFILTERS`, `CROSSFILTER`, and `USERELATIONSHIP` cannot remove or widen RLS filters. `USERNAME()` and `USERPRINCIPALNAME()` read only the call's `SecurityContext`.
