---
title: Visualizations Reference
description: Complete catalog and technical reference for all 27 VisualKind variants in Prisma V1.0, including field requirements, formatting, interactions, analytics overlays, and limits.
sidebar:
  label: Overview
---

Prisma V1.0 provides 27 declarative visual kinds defined by `VisualKind` in `Applications/Prisma/crates/bi-domain/src/visual.rs`. Every visual separates its declarative specification (`Visual`) from pure scene construction (`bi-visuals` and `graphics-scene`) and hardware/export rendering (`bi-render`). Because scene construction is pure and deterministic, identical specifications and query results produce identical layouts on screen and in PDF, PNG, and vector exports.

## Architecture and Pipeline

```mermaid
flowchart LR
    Spec["Visual (bi-domain)"] --> Plan["Page::plan_visual_query"]
    Plan --> Engine["Ravel Query Evaluation"]
    Engine --> Shaper["bi-visuals + graphics-scene"]
    Spec --> Shaper
    Shaper --> Scene["Deterministic Scene (Logical Units)"]
    Scene --> Render["bi-render (Screen / PDF / PNG)"]
```

- **Logical canvas coordinates:** Every report page has fixed logical dimensions of `1280.0 x 800.0` units (`PAGE_WIDTH = 1280.0`, `PAGE_HEIGHT = 800.0`).
- **Resize and snap constraints:** Visuals cannot be resized below `MIN_VISUAL_SIZE = 40.0` logical units. Pointer moves and resizes snap to page/neighbor edges and centers within `SNAP_DISTANCE = 6.0` or fall back to `GRID_STEP = 8.0`.
- **Titles:** An empty or whitespace-only title draws no title; any non-empty title must pass `validate_name` (no control characters such as newlines).

## Master Catalog of Visual Kinds

| # | Visual | Wire Name | Variant | Category | `is_categorical` | `is_queryable` | `is_static` | Dimensions | Measures |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [Table](./table/) | `table` | `Table` | Tabular | Yes | Yes | No | 1 column | 1+ |
| 2 | [Card (KPI)](./kpi/) | `kpi` | `KpiCard` | KPI | No | Yes | No | 0 | 1+ (first shown) |
| 3 | [Bar chart](./bar/) | `bar` | `Bar` | Comparison | Yes | Yes | No | 1 or 2 columns | 1+ (first plotted) |
| 4 | [Line chart](./line/) | `line` | `Line` | Trend | Yes | Yes | No | 1 column | 1+ (first plotted) |
| 5 | [Area chart](./area/) | `area` | `Area` | Trend | Yes | Yes | No | 1 column | 1+ (first plotted) |
| 6 | [Matrix](./matrix/) | `matrix` | `Matrix` | Tabular | Yes | Yes | No | 1 or 2 columns | 1+ (1 if 2-col) |
| 7 | [Scatter chart](./scatter/) | `scatter` | `Scatter` | Correlation | Yes | Yes | No | 1 column | Exactly 2 |
| 8 | [Slicer](./slicer/) | `slicer` | `Slicer` | Filter control | Yes | No | No | 1 column | 0 |
| 9 | [Histogram](./histogram/) | `histogram` | `Histogram` | Distribution | Yes | Yes | No | 1 column | 1+ (first binned) |
| 10 | [Boxplot](./boxplot/) | `boxplot` | `Boxplot` | Distribution | Yes | Yes | No | 1 column | 1+ (first summarized) |
| 11 | [Waterfall chart](./waterfall/) | `waterfall` | `Waterfall` | Comparison | Yes | Yes | No | 1 column | 1+ (first accumulated) |
| 12 | [Treemap](./treemap/) | `treemap` | `Treemap` | Part-to-whole | Yes | Yes | No | 1 or 2 columns | 1+ (first sized) |
| 13 | [Stacked bar chart](./stacked-bar/) | `stacked_bar` | `StackedBar` | Comparison | Yes | Yes | No | 1 or 2 columns | 1+ (first stacked) |
| 14 | [Stacked column chart](./stacked-column/) | `stacked_column` | `StackedColumn` | Comparison | Yes | Yes | No | 1 or 2 columns | 1+ (first stacked) |
| 15 | [Combo (dual axis)](./combo-dual-axis/) | `combo_dual_axis` | `ComboDualAxis` | Comparison | Yes | Yes | No | 1 column | 1+ (2 recommended) |
| 16 | [Pie chart](./pie/) | `pie` | `Pie` | Part-to-whole | Yes | Yes | No | 1 column | 1+ (first plotted) |
| 17 | [Donut chart](./donut/) | `donut` | `Donut` | Part-to-whole | Yes | Yes | No | 1 column | 1+ (first plotted) |
| 18 | [Gauge](./gauge/) | `gauge` | `Gauge` | KPI | No | Yes | No | 0 | 1+ (up to 2 used) |
| 19 | [Funnel chart](./funnel/) | `funnel` | `Funnel` | Part-to-whole | Yes | Yes | No | 1 column | 1+ (first plotted) |
| 20 | [Sparkline](./sparkline/) | `sparkline` | `Sparkline` | Trend | Yes | Yes | No | Exactly 2 columns | Exactly 1 |
| 21 | [Small multiples](./small-multiples/) | `small_multiples` | `SmallMultiples` | Trend | Yes | Yes | No | Exactly 2 columns | Exactly 1 |
| 22 | [Map](./map/) | `map` | `Map` | Geospatial | Yes | Yes | No | 1 column | Exactly 1 |
| 23 | [Text](./text/) | `text` | `Text` | Static chrome | No | No | Yes | 0 | 0 |
| 24 | [Shape](./shape/) | `shape` | `Shape` | Static chrome | No | No | Yes | 0 | 0 |
| 25 | [Image](./image/) | `image` | `Image` | Static chrome | No | No | Yes | 0 | 0 |
| 26 | [Button](./button/) | `button` | `Button` | Static chrome | No | No | Yes | 0 | 0 |
| 27 | [Page navigator](./page-navigator/) | `page_navigator` | `PageNavigator` | Static chrome | No | No | Yes | 0 | 0 |

## Shared Formatting and Locale Rules

Number rendering across all visuals is governed by `bi_domain::locale::format_number`:

- **Supported regions:** `en-US` (default fallback; grouping `,`, decimal `.`), `en-GB` (grouping `,`, decimal `.`), and `es-ES` (grouping `.`, decimal `,`). POSIX and underscored tags (`es_ES.UTF-8`, `en_gb`) are normalized automatically; unrecognized tags fall back to `en-US` without error.
- **Formatting policies:**
  - `NumberPolicy::Axis` (used by chart axes, KPI cards, table cells, matrix cells, and gauge readouts): formats up to 4 decimal places with trailing zeros trimmed, switches to scientific notation outside `1e-4..1e9`, and renders non-finite values as `—`.
  - `NumberPolicy::Grid` (used in data grids and slicer selection footers): preserves exact digits with regional grouping and decimal separators without inventing precision or exponents.
- **`Measure.format` behavior:** `Measure.format` (`Option<String>`) is stored as descriptive metadata text. `bi_domain::locale` does **not** parse or execute currency or percentage format strings, nor does it inject currency or `%` symbols automatically.

## Shared Interaction Semantics

For queryable visuals, `Page::plan_visual_query` computes the effective filter context:

`F_eff(V) = F_report ∪ F_page ∪ F_slicers ∪ F_cross(P, V) ∪ F_visual ∪ F_drill(V)`

- **Interaction modes (`InteractionMode`):**
  - `CrossFilter` (default): Selections in a source visual filter target visuals on the same page. A visual never self-filters (`S -> S`).
  - `CrossHighlight`: Single-series `Bar`, `Line`, and `Scatter` visuals render dual-opacity scenes (`0.25` alpha for non-highlighted marks, `1.0` alpha for highlighted marks). Other queryable visuals draw the highlighted subset when targeted, or keep their full base result when acting as the selection source.
  - `None`: Selections in the source visual do not affect the target visual.
- **Slicer synchronization:** `SlicerSyncGroup` synchronizes selections across pages for `Slicer` visuals bound to the same `ColumnRef` and `FilterDataType`.
- **Drill-down and bookmarks:** Categorical queryable visuals support `DrillHierarchy` / `DrillState` (replacing the active grouping column and appending ancestor `path_filters`). `Bookmark` captures page filters, per-visual drill states, and hidden visual sets without duplicating dataset rows.

## Analytics Overlays and High-Density Reduction

- **Analytics overlays (`VisualAnalyticsSpec`, schema version `1`):** Supported exclusively on [Line chart](./line/) and [Scatter chart](./scatter/). Supports `ConstantLine`, `MeasureLine` (epoch-pinned `MeasureRef`), `ErrorBars`, `Forecast` (`ols-v1`, horizon `1..=12` on continuous numeric axes), and `Anomaly` (`modified-z-v1` on OLS residuals).
- **High-density visual reduction (`REDUCTION_THRESHOLD = 10_000`):** When rendered row counts exceed `10,000`, `Line` applies M4 envelope reduction (`reduce_m4`) and `Scatter` applies LTTB (`reduce_lttb`) exclusively to rendered screen marks. Statistical computations and exports always run on 100% of the data.
