---
title: Area chart
description: "Reference for the Area chart visual (tipoArea) in Decode BI, covering zero-anchored fill, gap preservation, formatting, interactions, and limits."
sidebar:
  label: Area chart
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoArea` |
| Wire Name | `area` |
| Category | Trend |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Area chart** visual emphasizes cumulative magnitude over a category sequence by filling the region between the plotted trend line and the zero baseline. Unlike a line chart, its value axis is always anchored at zero so the filled area faithfully represents magnitude.

## Required Data and Supported Fields

- **Dimensions:** Requires **1** grouping column (`Dimension` with `columns().len() == 1`). Two-column groupings are rejected (`Visual::set_dimension` returns an invariant error).
- **Measures:** Requires **at least 1** `MeasureRequest`. `shape_area` plots the first measure (`row.values.first()`).
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `!measures.is_empty()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Zero-anchored value axis (`Scale::anchored_at_zero`):** Always includes `0.0` so filled areas do not distort relative magnitude. The zero baseline is drawn after the fill strips so the baseline stays crisp.
- **Vertical fill strips (`fill_strips`):** Fills the band between the trend segment and the zero baseline using one-logical-unit vertical strips (up to `1024` steps per segment), skipping sub-`0.5`-unit strips.
- **Blank and non-finite gaps:** Any `valor de consulta::Blank` or non-finite value breaks both the line and the filled area (`None` point), never interpolating across missing observations.
- **Locale formatting:** Y-axis ticks use `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Each finite point indexes a `10.0 x 10.0` `punto de datos` click box (`marker_hit_box`) carrying the row's `group_keys`.
- **`filtro cruzado` (default):** Clicking a point filters target visuals on the page; the area chart never self-filters (`S -> S`).
- **`resaltado cruzado`:** Because `Area` does not have a dual-opacity renderer, when targeted by `resaltado cruzado` it renders the highlighted subset directly; when acting as the selection source, it retains its full base chart.
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters, supports `DrillHierarchy` / `DrillState`, and participates in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

- **Non-numeric measures:** Non-numeric, non-blank measure values return `error de visualización::NonNumericMeasure`.
- **Strip steps per segment:** Clamped to `1.0..=1024.0` steps per segment in `fill_strips`.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "area-daily-volume",
  "kind": "area",
  "title": "Daily Volume",
  "rect": { "x": 24, "y": 380, "width": 560, "height": 260 },
  "dimension": { "table": "Orders", "columns": ["OrderMonth"] },
  "measures": [
    { "id": "order_volume", "label": "Volume" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| Trend looks flatter than in a Line chart | Value axis is anchored at `0` so area represents true magnitude | Use [Line chart](../line/) when non-zero-anchored trend inspection is needed |
| Analytics overlays fail with `UnsupportedVisual` | Overlays are only implemented for `Line` and `Scatter` | Switch the visual kind to [Line chart](../line/) to apply reference lines or forecasts |

## Related Documentation

- [Visualizations Overview](../)
- [Line chart](../line/)
- [Stacked column chart](../stacked-column/)
