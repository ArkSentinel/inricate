---
title: Small multiples
description: "Reference for the Small multiples visual (tipoSmallMultiples) in Decode BI, covering grid panel layout, shared vs. per-panel scales, and V1 limits (12 columns, 24 panels, 2000 marks)."
sidebar:
  label: Small multiples
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoSmallMultiples` |
| Wire Name | `small_multiples` |
| Category | Trend |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Small multiples** visual arranges a grid of comparable trend panels inside the visual's rectangle, one panel per category of the first grouping column, sharing a single grouped query (`shape_sparklines`). It enables side-by-side trend comparison across categories without N+1 queries.

## Required Data and Supported Fields

- **Dimensions:** Requires **exactly 2** grouping columns (`Dimension::tuple` with `columns().len() == 2`):
  1. **Panel column** (first key): partitions the grid into panels.
  2. **Point column** (second key): defines the ordered point positions within each panel.
- **Measures:** Requires **exactly 1** `MeasureRequest` (`measures.len() == 1`).
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `measures.len() == 1`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Presentation specification (`SparklineSpec`):**
  - `scale`: `SparklineScale::Shared` (default, comparable heights across all panels) or `SparklineScale::PerPanel` (each panel scales to its own local extrema).
  - `order`: `SparklineOrder::Ascending` (default) or `SparklineOrder::Descending`, with `BLANK` keys always placed last.
- **Grid arrangement (`SparklineOptions`):** Configurable `columns` (`1..=12`, default `4`) and `gap` (`8.0` default).
- **Blank gaps:** `BLANK` and non-finite values break the line inside a panel instead of plotting `0`.
- **Locale formatting:** Panel accessibility nodes format values with `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Each point inside each panel indexes a `punto de datos` carrying `[panel_key, point_key]`.
- **`filtro cruzado` (default):** Clicking a point filters target visuals on the page by `(panel, point)`; the small-multiples visual never self-filters (`S -> S`).
- **`resaltado cruzado`:** Renders the highlighted subset when targeted, or preserves its full panel grid when acting as the selection source.
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters and participates in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

All V1 limits from `motor de visuales/src/sparkline.rs` apply identically to `SmallMultiples`:

- **`MAX_SPARKLINE_COLUMNS = 12`:** Valid grid column count `1..=12` (`SparklineError::InvalidColumns`).
- **`MAX_SPARKLINE_PANELS = 24`:** Maximum panels per visual (`SparklineError::TooManyPanels`).
- **`MAX_SPARKLINE_MARKS = 2000`:** Maximum plotted finite points across all panels (`SparklineError::TooManyMarks`).
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page; visual rectangle must accommodate the grid with positive panel dimensions (`SparklineError::LayoutTooSmall`).

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "sm-category-quarter",
  "kind": "small_multiples",
  "title": "Category Trends by Quarter",
  "rect": { "x": 24, "y": 80, "width": 720, "height": 420 },
  "dimension": { "table": "Sales", "columns": ["Category", "Quarter"] },
  "measures": [
    { "id": "units_sold", "label": "Units Sold" }
  ],
  "sparkline": {
    "scale": "per_panel",
    "order": "ascending"
  }
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| `TooManyPanels` error | Panel column produces `> 24` distinct categories | Filter the panel column via a page filter or [Slicer](../slicer/) |
| `LayoutTooSmall` error | Visual width or height cannot fit the grid with `gap` | Enlarge the visual rectangle or adjust `columns` |
| Trends with small values look flat | `SparklineScale::Shared` is active alongside a much larger category | Switch `scale` to `PerPanel` to inspect per-category shapes |

## Related Documentation

- [Visualizations Overview](../)
- [Sparkline](../sparkline/)
- [Line chart](../line/)
