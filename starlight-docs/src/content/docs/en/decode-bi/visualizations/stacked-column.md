---
title: Stacked column chart
description: "Reference for the Stacked column chart visual (tipoStackedColumn) in Decode BI, covering vertical stacked layout, StackPosNeg accumulation, two-key series, and limits."
sidebar:
  label: Stacked column chart
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoStackedColumn` |
| Wire Name | `stacked_column` |
| Category | Comparison |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Stacked column chart** visual compares category totals and series composition vertically along a zero-anchored Y axis. Positive and negative values stack independently above and below the baseline (`StackPosNeg`).

## Required Data and Supported Fields

- **Dimensions:** Accepts **1 or 2** grouping columns (`Dimension` with 1 or 2 columns):
  - 1 column: groups by category along the X axis using `"Series 1"`.
  - 2 columns (`Dimension::tuple`): first column defines X-axis categories; second column defines stacked vertical series segments.
- **Measures:** Requires **at least 1** `MeasureRequest`. `shape_stacked` accumulates finite numeric values from the first measure (`row.values.first()`).
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `!measures.is_empty()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Separate positive/negative stacking (`StackPosNeg`):** Values `>= 0` stack upward from `0.0` while values `< 0` stack downward from `0.0`.
- **Zero-anchored vertical scale:** Y axis uses `Scale::anchored_at_zero(min_v, max_v, plot.bottom(), plot.y)` with 4 ticks.
- **Locale formatting:** Y-axis ticks and numeric category keys use `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`). Blank keys render as `—`.
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Each stacked segment indexes a `punto de datos` carrying `[cat, ser_name]` and `series_idx`.
- **`filtro cruzado` (default):** Clicking a segment filters target visuals on the page by `(category, series)`; the chart never self-filters (`S -> S`).
- **`resaltado cruzado`:** Renders the highlighted subset when targeted, or preserves its full stacked columns when acting as the selection source.
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters, supports `DrillHierarchy` / `DrillState`, and participates in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

- **Blank and non-finite values:** Ignored during accumulation; if no finite numeric values exist, `EmptyReason::AllBlank` is shown.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "scol-rev-quarter-cat",
  "kind": "stacked_column",
  "title": "Quarterly Revenue by Category",
  "rect": { "x": 600, "y": 80, "width": 560, "height": 300 },
  "dimension": { "table": "Sales", "columns": ["Quarter", "Category"] },
  "measures": [
    { "id": "revenue", "label": "Revenue" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| Column extends both above and below `0` | Category contains both positive and negative series values | Expected `StackPosNeg` behavior |
| Only one color per column | Only 1 grouping column was configured | Supply a 2-column `Dimension::tuple` to stack multiple series |

## Related Documentation

- [Visualizations Overview](../)
- [Stacked bar chart](../stacked-bar/)
- [Bar chart](../bar/)
- [Combo (dual axis)](../combo-dual-axis/)
