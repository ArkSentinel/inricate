---
title: Stacked bar chart
description: "Reference for the Stacked bar chart visual (tipoStackedBar) in Decode BI, covering horizontal stacked layout, StackPosNeg accumulation, two-key series, and limits."
sidebar:
  label: Stacked bar chart
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoStackedBar` |
| Wire Name | `stacked_bar` |
| Category | Comparison |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Stacked bar chart** visual compares both category totals and part-to-whole series breakdowns horizontally along a zero-anchored value axis. Positive and negative contributions are accumulated separately so negative values never collapse positive bars.

## Required Data and Supported Fields

- **Dimensions:** Accepts **1 or 2** grouping columns (`Dimension` with 1 or 2 columns):
  - 1 column: groups by category using a single implicit `"Series 1"` series.
  - 2 columns (`Dimension::tuple`): first column defines vertical category bands; second column defines stacked horizontal series segments.
- **Measures:** Requires **at least 1** `MeasureRequest`. `shape_stacked` accumulates finite numeric values from the first measure (`row.values.first()`).
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `!measures.is_empty()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Separate positive/negative stacking (`StackPosNeg`):** For each category, values `>= 0` stack rightward from `pos_base = 0.0` while values `< 0` stack leftward from `neg_base = 0.0`, preventing negative series from cancelling or shrinking positive bars.
- **Zero-anchored horizontal scale:** X axis uses `Scale::anchored_at_zero(min_v, max_v, plot.x, plot.right())` across cumulative positive and negative totals.
- **Locale formatting:** X-axis ticks and numeric category keys use `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`). Blank keys render as `—`.
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Each stacked segment indexes a `punto de datos` carrying `[cat, ser_name]` and `series_idx`.
- **`filtro cruzado` (default):** Clicking a segment filters target visuals on the page by the `(category, series)` tuple; the chart never self-filters (`S -> S`).
- **`resaltado cruzado`:** Renders the highlighted subset when targeted, or preserves its full stacked chart when acting as the selection source.
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters, supports `DrillHierarchy` / `DrillState`, and participates in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

- **Blank and non-finite values:** Ignored during accumulation; if no finite numeric values exist, `EmptyReason::AllBlank` is shown.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "sbar-rev-region-seg",
  "kind": "stacked_bar",
  "title": "Revenue by Region and Segment",
  "rect": { "x": 24, "y": 80, "width": 560, "height": 300 },
  "dimension": { "table": "Sales", "columns": ["Region", "Segment"] },
  "measures": [
    { "id": "revenue", "label": "Revenue" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| Bar appears on both sides of `0` | The category contains both positive and negative series values | Expected `StackPosNeg` behavior so positive totals remain visible |
| Only one color shown per bar | Only 1 grouping column is assigned (`"Series 1"` default) | Pass a 2-column `Dimension::tuple` to split each bar into stacked series |

## Related Documentation

- [Visualizations Overview](../)
- [Stacked column chart](../stacked-column/)
- [Bar chart](../bar/)
