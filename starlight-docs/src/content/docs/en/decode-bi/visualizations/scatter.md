---
title: Scatter chart
description: "Reference for the Scatter chart visual (tipoScatter) in Decode BI, covering dual-measure XY mapping, LTTB reduction, analytics overlays, and resaltado cruzado."
sidebar:
  label: Scatter chart
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoScatter` |
| Wire Name | `scatter` |
| Category | Correlation |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Supported (`ConstantLine`, `MeasureLine`, `ErrorBars`, `Forecast`, `Anomaly`) |

## Purpose

The **Scatter chart** visual plots one point per category on a shared two-dimensional Cartesian plane using two numeric measures (first measure on X, second measure on Y). It reveals correlation, clustering, and statistical outliers across categories.

## Required Data and Supported Fields

- **Dimensions:** Requires **1** grouping column (`Dimension` with `columns().len() == 1`). Two-column groupings are rejected (`Visual::set_dimension` returns an invariant error).
- **Measures:** Requires **exactly 2** `MeasureRequest` entries (`measures.len() == 2`):
  - 1st measure: horizontal X axis.
  - 2nd measure: vertical Y axis.
  - Passing 1 or 3+ measures is rejected by `Visual::set_measures` (`"a scatter plot needs exactly two measures, one per axis"`).
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `measures.len() == 2`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Axis scaling and zero lines (`shape_scatter`):** Both axes use `Scale::new(min, max, ...)` over finite `(x, y)` pairs. When `0.0` falls within the X or Y extent, a darker zero reference line (`Color::TEXT`) is drawn to highlight quadrant signs.
- **Blank and non-finite pairs:** Any row where either X or Y is `valor de consulta::Blank`, non-numeric, or non-finite is skipped so no synthetic observation is plotted.
- **Point markers:** Plotted as `4.0 x 4.0` squares (`MARKER_SIZE`) with `10.0 x 10.0` click hit boxes (`MARKER_HIT`). Individual points are not text-labeled to avoid label collisions.
- **Locale formatting:** Both X and Y axis ticks use `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays (`VisualAnalyticsSpec`, schema version `1`):** Supported via `shape_with_analytics`:
  - `series_from_visual` maps the 1st measure to `x`, the 2nd measure to `value` (Y), and always sets `AnalyticsAxis::Numeric`.
  - Supports `ConstantLine`, `MeasureLine` (epoch-matched `MeasureRef`), `ErrorBars` (`lower <= value <= upper`), `Forecast` (`ols-v1`, horizon `1..=12`, requires `>= 3` finite pairs with unique `x`), and `Anomaly` (`modified-z-v1`, threshold `> 0.0`, default `3.5`, requires `>= 5` finite pairs with unique `x`).
  - Note: In the macOS desktop shell, `Forecast` and `Anomaly` remain hidden in the Inspector UI pending the C48 integration gate (if present in a saved document, the Inspector displays an `analytics.hidden_overlay` notice).

## Interactions

- **Hit-testing:** Each point indexes a `10.0 x 10.0` `punto de datos` box carrying the category's `group_keys`.
- **`filtro cruzado` (default):** Clicking a point filters target visuals on the page by that category; the scatter chart never self-filters (`S -> S`).
- **`resaltado cruzado`:** Supported with dual-opacity rendering (`shape_dimmed_marks`): non-highlighted points dim to `0.25` opacity (`alpha = 64`), while highlighted points render at `1.0` opacity (`alpha = 255`).
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters, supports `DrillHierarchy` / `DrillState`, and participates in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

- **High-density reduction (`REDUCTION_THRESHOLD = 10_000`):** When finite pairs exceed `10,000`, `shape_scatter` applies `reduce_lttb` (Largest-Triangle-Three-Buckets) to `10,000` screen marks. Statistical computations and exports always run on 100% of the data.
- **Duplicate X values in analytics:** `Forecast` and `Anomaly` require strictly unique `x` coordinates (`DuplicateAxisValue` error if two rows share the same X value).
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "sct-cost-revenue",
  "kind": "scatter",
  "title": "Cost vs. Revenue by Product",
  "rect": { "x": 640, "y": 80, "width": 600, "height": 340 },
  "dimension": { "table": "Products", "columns": ["ProductName"] },
  "measures": [
    { "id": "total_cost", "label": "Total Cost" },
    { "id": "total_revenue", "label": "Total Revenue" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| `set_measures` fails with measure count error | Fewer or more than 2 measures were supplied | Provide exactly 2 measures (1st = X axis, 2nd = Y axis) |
| `DuplicateAxisValue` when enabling Forecast/Anomaly | Two categories have identical values for the X measure | Use a unique X measure or disable OLS fit overlays |
| Chart shows `AllBlank` despite populated rows | One of the two measures is `BLANK` on every row | Ensure both X and Y measures evaluate to finite numbers for overlapping categories |

## Related Documentation

- [Visualizations Overview](../)
- [Line chart](../line/)
- [Boxplot](../boxplot/)
