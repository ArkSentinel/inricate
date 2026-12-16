---
title: Semantic Modeling
description: Tables, columns, measures, relationships, cardinalities, cross-filter directions, hierarchies, evaluation contexts, what-if vs field parameters, RLS/OLS, and validate-model diagnostics (V1.0 vs Post-V1 MOD-02..05).
sidebar:
  label: Semantic Modeling
---

Decode BI's semantic layer separates structural declarations in `bi-domain` (`SemanticModel`) from DAX expression compilation and analytical evaluation in **Ravel** (`bi-ravel-adapter`). Because Decode BI is honest about current V1.0 scope versus planned Post-V1 contracts (`MOD-02..05` in `Governance/REQUIREMENTS.json`), this page explicitly distinguishes what is **implemented in V1.0** from **Post-V1 / read-only metadata** capabilities.

---

## 1. V1.0 Implemented vs. Post-V1 Scope (`MOD-02..05`)

| Capability | V1.0 Status | Contract / Post-V1 Status |
|---|---|---|
| **Tables & coarse columns** (`Number`, `Text`, `Boolean`) | Implemented (`bi-domain/src/table.rs`, `EnterData`, connectors) | — |
| **DAX measures & Quick Measures** | Implemented (`Measure`, `MeasureSheet`, 7 Quick Measure templates, `validate_expression`) | `MOD-05`: full DAX editor with semantic error spans & refactoring |
| **Many-to-one relationships (`N:1` / `1:N`)** | Implemented (`bi-domain::Relationship`, single active edge per table pair, cycle check) | `MOD-02`: `1:1`, `N:N` authoring, `USERELATIONSHIP` |
| **Cross-filter direction (`single`, `both`)** | `FilterDirection::{Single, Both}` in domain; `Single` active in Ravel (`Both` flagged by adapter) | `MOD-02`: full bidirectional propagation & ambiguity rules |
| **Marked Date Table** | Implemented (`mark_date_table`, context menu in macOS, single sparse ISO calendar) | — |
| **Drill hierarchies** | `DrillHierarchy` & `DrillHierarchySheet` for report drill-down/up | `MOD-03`: full model-level hierarchy authoring |
| **Calculated columns & calculated tables** | Inspected read-only in `ModelDefinitionView` when present in Ravel (`TmdlMetadataSnapshot`) | `MOD-02`: Decode BI authoring commands & UI |
| **Calculation groups & dynamic format strings** | Inspected read-only in `ModelDefinitionView` from Ravel (`CalculationGroupMetadata`) | `MOD-03`: `SELECTEDMEASURE` authoring in Decode BI |
| **What-If numeric parameters** | Implemented (`WhatIfParameter`, `Fixed4`, `MAX_WHATIF_MEMBERS = 10,000`, `WhatIfParameterSheet`) | — |
| **Field parameters** | Not implemented (`PB-35` `No implementada`) | `MOD-05`: Post-V1 field parameter tables |
| **RLS & OLS** | Export-time `ExportSecurityPolicy` (`DOC-05`); Ravel `SecurityRoleMetadata` inspected read-only | `MOD-04`: full role authoring & query-time RLS/OLS |
| **Model diagnostics** | Implemented (`validate_model`, `build_dependency_graph`, `prisma-cli validate-model`, `test-measures`) | `DIA-02`: full Memory Analyzer & Dependency Explorer UI |

---

## 2. Tables and Columns

Every table in `SemanticModel` (`crates/bi-domain/src/model.rs`) owns an ordered list of uniquely named columns (`Column`).

- **Coarse domain types (`ColumnTypeKind`):** `Number`, `Text`, `Boolean`, and `Unknown`. Ravel requires every column to have a concrete type (`Number`, `Text`, or `Boolean`) before loading the model (`bi-ravel-adapter/src/engine.rs:227`).
- **Enter Data precision (`EnteredType`):** Columns created via Enter Data preserve richer storage metadata (`text`, `number`, `integer`, `date`, `boolean`) backed by Arrow `Int64`, `Decimal128`, `Date32`, or `Date64`, while mapping to coarse domain types for Ravel.
- **Column properties, grouping, and binning:** `bi-domain` supports `ColumnProperties`, `DataCategory`, `Summarization`, `GroupDefinition`, and `BinDefinition` (`GroupBinSheet.swift`, `ColumnPropertiesInspector.swift`).
- **Date table marking (`mark_date_table`):** You can mark one `table[column]` as the model's date table (from the column context menu in the macOS sidebar) so time-intelligence DAX functions (`TOTALYTD`, `SAMEPERIODLASTYEAR`, etc.) resolve against it. Sparse ISO dates are accepted; contiguous calendar parity is not enforced.

---

## 3. Measures

Measures (`Measure`) store an ID, display name, DAX formula string, optional static format string, optional `home_table`, and `is_hidden` flag.

- **Case- and accent-insensitive name folding:** `SemanticModel` folds Latin characters and diacritics (`folded_identifier`) so duplicate measure names differing only by case or accents are refused.
- **Safe rename protection:** `rename_measure` scans existing measure formulas for `[MeasureName]` references (handling `]]` escaping) and refuses renames that would break dependent formulas, naming the dependents explicitly.
- **Schema-only validation (`validate_schema_expression`):** Even when a project has no loaded data rows (or a table's source failed to open), Decode BI builds a row-free schema model so you can validate DAX syntax and column/table references in `MeasureSheet` or `prisma-cli`.
- **Quick Measures (`QuickMeasure.swift`):** macOS provides 7 templates that emit editable DAX validated against Ravel: Sum, Average, Row Count, Distinct Count, Ratio (`DIVIDE`), Year-to-Date, and Previous Year Difference (the last two require a marked date table).

---

## 4. Relationships, Cardinalities, and Cross-Filter Directions

### V1.0 Implemented Model (`bi-domain::Relationship`)

In V1.0, `bi-domain::Relationship` represents a directed **many-to-one (`N:1` / `1:N`)** edge from a fact-side `many[many_column]` to a lookup-side `one[one_column]`:

- **No self-relationships:** Both endpoints must belong to different tables.
- **Cycle rejection:** `SemanticModel::add_relationship` and `validate_relationships` check the directed `many -> one` graph and refuse any edge that closes a cycle, naming the cycle path deterministically.
- **Active vs. inactive parallel edges:** A pair of tables may have multiple declared relationships (for example `OrderDate`, `ShipDate`, `DueDate` pointing to `Date`), but **exactly one** relationship between a given `(many, one)` pair may be active at a time (`validate_relationship_activity` in `bi-ravel-adapter`). Activating an inactive relationship (`set_relationship_active`) atomically deactivates its active sibling; deactivating the sole active relationship between two tables is refused.
- **Cross-filter direction (`FilterDirection`):** `bi-domain` defines `FilterDirection::Single` (default, lookup filters flow to fact) and `FilterDirection::Both`. Note that Ravel's current adapter exposes single-direction propagation natively and reports limitations if `Both` is declared without formula-level support (`bi-domain/src/model.rs:17-20`).

### Cardinalities: V1.0 vs. Post-V1 (`MOD-02`)

| Cardinality | V1.0 Status | Notes |
|---|---|---|
| `N:1` / `1:N` (Many-to-One / One-to-Many) | **Implemented** | Core relationship type in `bi-domain`, `RelationshipSheet`, and `bi-ravel-adapter` |
| `1:1` (One-to-One) | **Post-V1 (`MOD-02`)** | Exposed in OBID/spec schemas; not yet authorable in `bi-domain::Relationship` or `RelationshipSheet` |
| `N:N` (Many-to-Many) | **Post-V1 (`MOD-02`)** | Exposed in OBID/spec schemas; not yet authorable in `bi-domain::Relationship` or `RelationshipSheet` |

---

## 5. Hierarchies

Decode BI supports report-level drill hierarchies (`DrillHierarchy`, `DrillState`) authored via `DrillHierarchySheet.swift` and visual context menus (`DrillDown` / `DrillUp` commands in `bi-application`). Model-wide reusable hierarchies (`MOD-03`) are planned for Post-V1; OBID/TMDL metadata schemas carry hierarchy placeholders for interchange.

---

## 6. Evaluation Contexts (Ravel Semantics)

Ravel evaluates DAX measures under standard analytical context rules:

1. **Filter Context:** Combines report-level, page-level, and visual-level filters, active slicer selections, live cross-selections, visual dimension groupings, and active relationship propagation (`many <- one`), plus explicit modifiers inside `CALCULATE` / `CALCULATETABLE`.
2. **Row Context:** Created during row-by-row iteration inside calculated columns or iterator functions (`SUMX`, `AVERAGEX`, `FILTER`, etc.).
3. **Context Transition:** Calling a measure reference or `CALCULATE` inside a row context promotes the current row's column values into an equivalent filter context.
4. **Shadow Context (`ALLSELECTED`):** Ravel implements a three-level shadow context stack (ADR 0027 in Ravel) to restore outer visual/page filter context column by column.

---

## 7. Calculated Columns/Tables, Calculation Groups, and Parameters

### Calculated Columns & Calculated Tables (`MOD-02`)

- **Current V1.0:** Ravel supports calculated columns and calculated tables internally (and rebuilds calculated columns on `refresh_table`). In Decode BI, `bi-ravel-adapter::TmdlMetadataSnapshot` reads `calculated_columns` and `calculated_tables` metadata so `ModelDefinitionView` can display them read-only, but Decode BI does **not** yet expose authoring commands or UI to create calculated columns/tables directly.
- **Post-V1 (`MOD-02`):** Will add full Decode BI domain commands and UI authoring.

### Calculation Groups (`MOD-03`)

- **Current V1.0:** `CalculationGroupMetadata` (`name`, `precedence`, items with `SELECTEDMEASURE()` expressions and dynamic format strings) can be inspected read-only in `ModelDefinitionView` when loaded from Ravel. Creation and editing in Decode BI are **Post-V1 (`MOD-03`)**.

### What-If Parameters (V1.0) vs. Field Parameters (`MOD-05`)

- **What-If Parameters (Implemented in V1.0):** `WhatIfParameter` (`bi-domain/src/whatif.rs`, `WhatIfParameterSheet.swift`) defines a discrete numeric range (`min`, `max`, `default`, `step`) using exact 4-decimal integer ticks (`Fixed4`, `TICKS_PER_UNIT = 10,000`, capped at `MAX_WHATIF_MEMBERS = 10,000`). Decode BI generates a model table and companion measure `SELECTEDVALUE('Parameter'[Parameter], <default>)` without storing generated rows on disk.
- **Field Parameters (Post-V1 `MOD-05`):** Dynamic measure/dimension switching via field parameter tables is **not implemented** in V1.0 (`PB-35`).

---

## 8. Semantic Security (RLS and OLS)

- **Export-time enforcement (`DOC-05`, implemented):** `bi_project::ExportSecurityPolicy` enforces Object-Level Security (`hidden_tables`, `hidden_columns`) and Row-Level Security (`row_filters`) when exporting tabular CSV or restricted PBIP/TMDL directories, writing structured audit records to `journal/export_audit.jsonl`. See [Document Security](../security/).
- **Model-level RLS/OLS roles (`MOD-04`, Post-V1):** `bi-ravel-adapter` exposes `SecurityRoleMetadata` and `RelationshipSecurityMetadata` for read-only metadata inspection, while full role authoring and query-time interactive "View as Role" enforcement in Decode BI are **Post-V1 (`MOD-04`)**.

---

## 9. Model Diagnostics (`validate-model` & `test-measures`)

`bi_domain::validate_model` and `build_dependency_graph` (`crates/bi-domain/src/model_diagnostics.rs`) inspect a project's tables, measures, relationships, and visuals without modifying state.

Run via CLI:

```bash
prisma-cli validate-model ./sales_demo --json
```

### Diagnostic Rule Codes (`DIA-02`)

| Code | Severity | Meaning |
|---|---|---|
| `DIA-EMPTY-MODEL` | `warning` | Semantic model has no tables |
| `DIA-EMPTY-TABLE` | `error` | A declared table has zero columns |
| `DIA-ISOLATED-TABLE` | `warning` | Model has >1 table and a table participates in no relationships |
| `DIA-UNKNOWN-TABLE-REF` | `error` | A measure formula references an unknown table |
| `DIA-UNKNOWN-COLUMN-REF` | `error` | A measure formula references an unknown `Table[Column]` |
| `DIA-MISSING-VISUAL-MEASURE` | `error` | A report visual references a measure ID absent from the model |
| `DIA-UNUSED-MEASURE` | `warning` | A defined measure is not referenced by any report visual |

You can also run automated scalar measure assertions against expected values with `prisma-cli test-measures`:

```bash
prisma-cli test-measures ./sales_demo --spec ./assertions.json --json
```
