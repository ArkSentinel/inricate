---
title: Donut chart
description: "Reference for the Donut chart visual (tipoDonut) in Decode BI, covering ring geometry, negative value rejection, formatting, interactions, and limits."
sidebar:
  label: Donut chart
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoDonut` |
| Wire Name | `donut` |
| Category | Part-to-whole |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Donut chart** visual displays part-to-whole proportions of a positive measure across categories as an annular ring (`inner_r = outer_r * 0.52`). It shares the same deterministic polar shaping pipeline and validation rules as [Pie chart](../pie/).

## Required Data and Supported Fields

- **Dimensions:** Requires **1** grouping column (`Dimension` with `columns().len() == 1`). Two-column groupings are rejected (`Visual::set_dimension` returns an invariant error).
- **Measures:** Requires **at least 1** `MeasureRequest`. `shape_pie_or_donut` plots the first measure (`row.values.first()`).
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `!measures.is_empty()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Ring geometry (`shape_pie_or_donut(..., is_donut = true)`):** Draws both outer (`outer_r = (plot.width.min(plot.height) * 0.42).max(12.0)`) and inner (`inner_r = outer_r * 0.52`) arc segments starting at `-π/2`, with white radial dividers.
- **Negative and zero values:**
  - Finite negative values (`< 0.0`) are rejected explicitly with `error de visualización::NonNumericMeasure { kind: "negative", ... }`.
  - Exact zero (`0.0`), blank, or non-finite values are skipped; if no positive slices remain, `EmptyReason::AllBlank` is rendered.
- **Labels and locale formatting:** Category labels sit at `outer_r + 12.0` along each slice's midpoint angle; numeric category keys use `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Each slice indexes a `16.0 x 16.0` `punto de datos` box positioned at the ring mid-radius `(outer_r + inner_r) * 0.5` carrying `valor de filtro::Text(label)` and `series_idx`.
- **`filtro cruzado` (default):** Clicking a ring slice filters target visuals on the page; the donut chart never self-filters (`S -> S`).
- **`resaltado cruzado`:** Renders the highlighted subset when targeted, or preserves its full donut chart when acting as the selection source.
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters, supports `DrillHierarchy` / `DrillState`, and participates in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

- **No negative values:** Negative measure rows fail shaping with `error de visualización::NonNumericMeasure`.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "donut-expense-dept",
  "kind": "donut",
  "title": "Operating Expense by Department",
  "rect": { "x": 400, "y": 80, "width": 360, "height": 300 },
  "dimension": { "table": "Expenses", "columns": ["Department"] },
  "measures": [
    { "id": "opex", "label": "Operating Expense" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| `NonNumericMeasure (negative)` error | A category evaluated to a value `< 0.0` | Filter out negative adjustments or switch to [Bar chart](../bar/) |
| `EmptyReason::AllBlank` rendered | Every slice value is `0.0`, `BLANK`, or non-finite | Verify active filters and confirm positive measure values exist |

## Related Documentation

- [Visualizations Overview](../)
- [Pie chart](../pie/)
- [Treemap](../treemap/)
