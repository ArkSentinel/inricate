---
title: Pie chart
description: "Reference for the Pie chart visual (tipoPie) in Decode BI, covering polar sector geometry, negative value rejection, formatting, interactions, and limits."
sidebar:
  label: Pie chart
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoPie` |
| Wire Name | `pie` |
| Category | Part-to-whole |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Pie chart** visual represents part-to-whole shares of a positive measure across categories as angular sectors radiating from a center point (`inner_r = 0.0`).

## Required Data and Supported Fields

- **Dimensions:** Requires **1** grouping column (`Dimension` with `columns().len() == 1`). Two-column groupings are rejected (`Visual::set_dimension` returns an invariant error).
- **Measures:** Requires **at least 1** `MeasureRequest`. `shape_pie_or_donut` plots the first measure (`row.values.first()`).
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `!measures.is_empty()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Polar geometry (`shape_pie_or_donut`):** Starting at `-π/2` (12 o'clock), each category with a finite positive value (`> 0.0`) receives a sweep angle `(val / total) * 2π`, rendered deterministically with radial lines and arc chord segments (`outer_r = (plot.width.min(plot.height) * 0.42).max(12.0)`).
- **Negative and zero values:**
  - Any finite negative value (`< 0.0`) is explicitly refused with `error de visualización::NonNumericMeasure { kind: "negative", ... }`, because negative magnitudes have no valid angular proportion.
  - Exact zero (`0.0`), blank, or non-finite values are omitted; if no positive slices remain, `EmptyReason::AllBlank` is rendered.
- **Labels and locale formatting:** Category labels are placed at `outer_r + 12.0` along each slice's midpoint angle; numeric category keys use `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Each slice indexes a `16.0 x 16.0` centroid `punto de datos` box carrying `valor de filtro::Text(label)` and `series_idx`.
- **`filtro cruzado` (default):** Clicking a slice filters target visuals on the page; the pie chart never self-filters (`S -> S`).
- **`resaltado cruzado`:** Renders the highlighted subset when targeted, or preserves its full pie when acting as the selection source.
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters, supports `DrillHierarchy` / `DrillState`, and participates in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

- **No negative values:** Negative measure rows fail shaping with `error de visualización::NonNumericMeasure`.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "pie-channel-share",
  "kind": "pie",
  "title": "Sales Share by Channel",
  "rect": { "x": 24, "y": 80, "width": 360, "height": 300 },
  "dimension": { "table": "Sales", "columns": ["Channel"] },
  "measures": [
    { "id": "revenue", "label": "Revenue" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| `NonNumericMeasure (negative)` error | At least one category returned a value `< 0.0` | Filter out negative values or switch to [Bar chart](../bar/) / [Waterfall chart](../waterfall/) |
| Slice labels overlap on narrow charts | Too many small slices or small visual rectangle | Filter to top categories or switch to [Bar chart](../bar/) or [Treemap](../treemap/) |

## Related Documentation

- [Visualizations Overview](../)
- [Donut chart](../donut/)
- [Treemap](../treemap/)
