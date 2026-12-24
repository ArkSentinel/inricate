---
title: Waterfall chart
description: "Reference for the Waterfall chart visual (tipoWaterfall) in Decode BI, covering cumulative delta intervals, zero-anchored total bar, formatting, and limits."
sidebar:
  label: Waterfall chart
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoWaterfall` |
| Wire Name | `waterfall` |
| Category | Comparison |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Waterfall chart** visual illustrates how sequential positive and negative contributions accumulate from zero to a final total. Each category renders as a floating bar spanning `[prev_sum, prev_sum + delta]`, followed by a final `"Total"` summary bar anchored at `0.0`.

## Required Data and Supported Fields

- **Dimensions:** Requires **1** grouping column (`Dimension` with `columns().len() == 1`) defining the ordered sequence of steps. Two-column groupings are rejected.
- **Measures:** Requires **at least 1** `MeasureRequest`. `shape_waterfall` uses the first measure (`row.values.first()`) as each step's `delta`.
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `!measures.is_empty()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Cumulative layout (`compute_waterfall` and `shape_waterfall`):**
  - Positive deltas (`delta >= 0.0`) use `Color::series(2)`; negative deltas use `Color::series(1)`; the appended `"Total"` bar (`start = 0.0`, `end = running_sum`) uses `Color::series(0)`.
  - Horizontal connector lines (`Color::GRID`) link each bar's ending cumulative level (`y1`) to the next bar.
  - Y axis is anchored at zero (`Scale::anchored_at_zero(min_v, max_v, ...)`), spanning all intermediate cumulative extremes.
- **Blank and non-finite values:** Rows whose measure value is `BLANK` or non-finite are excluded before accumulation (`compute_waterfall`); if no finite items remain, `EmptyReason::AllBlank` is rendered.
- **Locale formatting:** Y-axis ticks and numeric category keys use `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Each bar (including the `"Total"` bar) indexes a `punto de datos` carrying `valor de filtro::Text(bar.label)`.
- **`filtro cruzado` (default):** Clicking a delta bar filters target visuals on the page; the waterfall chart never self-filters (`S -> S`).
- **`resaltado cruzado`:** Renders the highlighted subset when targeted, or preserves its full cumulative chart when acting as the selection source.
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters, supports `DrillHierarchy` / `DrillState`, and participates in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

- **Total bar label:** The final summary bar always carries `"Total"` as its label in `compute_waterfall`.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "wf-ebitda-bridge",
  "kind": "waterfall",
  "title": "Profit Bridge by Quarter",
  "rect": { "x": 24, "y": 80, "width": 600, "height": 300 },
  "dimension": { "table": "Finance", "columns": ["BridgeStep"] },
  "measures": [
    { "id": "net_variance", "label": "Variance" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| Steps appear in alphabetical order instead of business order | Grouping column is sorted lexicographically without a numeric/ordinal prefix | Prefix step labels or sort by an ordered step column |
| `EmptyReason::AllBlank` rendered | Every row returned `BLANK` or non-finite values for the measure | Check the measure formula and active page/slicer filters |

## Related Documentation

- [Visualizations Overview](../)
- [Bar chart](../bar/)
- [Stacked column chart](../stacked-column/)
