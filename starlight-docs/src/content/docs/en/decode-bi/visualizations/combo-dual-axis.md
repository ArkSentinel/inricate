---
title: Combo (dual axis)
description: "Reference for the Combo (dual axis) visual (tipoComboDualAxis) in Decode BI, covering DualLinearScale, bar + line series, formatting, and limits."
sidebar:
  label: Combo (dual axis)
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoComboDualAxis` |
| Wire Name | `combo_dual_axis` |
| Category | Comparison |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Combo (dual axis)** visual overlays two measures with different scales or units on the same category axis: the primary measure renders as bars against an independent left Y axis, and the secondary measure renders as a line with markers against an independent right Y axis.

## Required Data and Supported Fields

- **Dimensions:** Requires **1** grouping column (`Dimension` with `columns().len() == 1`). Two-column groupings are rejected (`Visual::set_dimension` returns an invariant error).
- **Measures:** Requires **at least 1** `MeasureRequest` (2 measures recommended):
  - 1st measure (`row.values.first()`): rendered as vertical bars (`Color::series(0)`) scaled to the left Y axis.
  - 2nd measure (`row.values.get(1)`): rendered as a line with `6.0 x 6.0` square markers (`Color::series(1)`) scaled to the right Y axis. If only 1 measure is provided, only the primary bar series is drawn.
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `!measures.is_empty()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Independent dual scales (`DualLinearScale`):** Reserves `56.0` logical units on both the left and right edges. Both `left` and `right` scales use `Scale::anchored_at_zero`, with left tick labels colored `Color::series(0)` and right tick labels colored `Color::series(1)`.
- **Blank gaps:** Missing or non-finite secondary values break the line segment (`prev_line = None`) instead of interpolating.
- **Locale formatting:** Left and right Y-axis ticks and numeric category keys use `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Each primary bar indexes a `punto de datos` carrying `[cat]` (`series_idx: 0`).
- **`filtro cruzado` (default):** Clicking a bar filters target visuals on the page by that category; the combo chart never self-filters (`S -> S`).
- **`resaltado cruzado`:** Renders the highlighted subset when targeted, or preserves its full dual-axis chart when acting as the selection source.
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters, supports `DrillHierarchy` / `DrillState`, and participates in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

- **Two-column dimensions rejected:** Only single-column category grouping is supported.
- **Empty states:** If both primary and secondary measures are blank/non-finite on every row, `EmptyReason::AllBlank` is rendered.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page (wider layouts recommended to accommodate both `56.0`-unit Y-axis margins).

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "cmb-rev-margin",
  "kind": "combo_dual_axis",
  "title": "Revenue (Bars) and Margin % (Line)",
  "rect": { "x": 24, "y": 80, "width": 640, "height": 300 },
  "dimension": { "table": "Calendar", "columns": ["Month"] },
  "measures": [
    { "id": "revenue", "label": "Revenue" },
    { "id": "margin_pct", "label": "Margin %" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| Secondary line is absent | Only 1 measure was configured on the visual | Add a second measure for the right Y-axis line |
| Axis ticks do not display `%` or `$` | `Measure.format` is descriptive metadata only | Specify units in the visual title or measure labels |

## Related Documentation

- [Visualizations Overview](../)
- [Bar chart](../bar/)
- [Line chart](../line/)
