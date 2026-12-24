---
title: Sparkline
description: "Reference for the Sparkline visual (tipoSparkline) in Decode BI, covering single-query two-column panel partitioning, SparklineSpec, and fixed V1 limits (12 columns, 24 panels, 2000 marks)."
sidebar:
  label: Sparkline
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoSparkline` |
| Wire Name | `sparkline` |
| Category | Trend |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Sparkline** visual renders compact inline trend lines—one panel per category value—from a single grouped query result, avoiding N+1 queries. Each panel preserves the `punto de datos` of its underlying `(panel, point)` tuple so hit-testing resolves back to exact source rows.

## Required Data and Supported Fields

- **Dimensions:** Requires **exactly 2** grouping columns (`Dimension::tuple` with `columns().len() == 2`), in strict order:
  1. **Panel column** (first key): splits the result into individual sparkline panels.
  2. **Point column** (second key): defines the ordered point positions along each panel's horizontal axis.
  - Passing 1 column or 3+ columns returns an invariant error (`"a sparkline groups by a panel column and a point column, in that order"`).
- **Measures:** Requires **exactly 1** `MeasureRequest` (`measures.len() == 1`). Passing 0 or 2+ measures returns an invariant error (`"a sparkline plots exactly one measure"`).
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `measures.len() == 1`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Presentation specification (`SparklineSpec`):**
  - `scale` (`SparklineScale`):
    - `Shared` (default): one shared value domain across all panels so magnitudes are directly comparable.
    - `PerPanel`: independent Y domain per panel so every panel's trend fills its own frame.
  - `order` (`SparklineOrder`): `Ascending` (default) or `Descending` categorical panel order. `BLANK` keys always sort last in both directions.
- **Grid options (`SparklineOptions`):**
  - `columns`: panels per grid row (`1..=MAX_SPARKLINE_COLUMNS`, default `4`).
  - `gap`: logical gap between panels (`DEFAULT_GAP = 8.0`).
- **Missing values:** `BLANK` or non-finite values act as gaps that break the line rather than plotting zero. A panel with all missing values still renders its frame and an accessibility node.
- **Locale formatting:** Panel accessibility values use `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Each finite point indexes a `punto de datos` carrying the original two-column `group_keys` (`[panel_key, point_key]`).
- **`filtro cruzado` (default):** Clicking a point filters target visuals on the page by the `(panel, point)` tuple; the sparkline visual never self-filters (`S -> S`).
- **`resaltado cruzado`:** Renders the highlighted subset when targeted, or preserves its full panels when acting as the selection source.
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters and participates in `Bookmark` snapshots. Cooperative cancellation is supported via `shape_sparklines_cancellable`.

## Filters, Restrictions, and Limits

All V1 limits in `motor de visuales/src/sparkline.rs` are checked before emitting primitives; exceeding any limit refuses the whole scene with a typed `SparklineError` rather than silently truncating:

- **`MAX_SPARKLINE_COLUMNS = 12`:** Grid columns must be in `1..=12` (`SparklineError::InvalidColumns`).
- **`MAX_SPARKLINE_PANELS = 24`:** Maximum panels rendered per visual (`SparklineError::TooManyPanels`).
- **`MAX_SPARKLINE_MARKS = 2000`:** Maximum plotted finite data values across all panels (`SparklineError::TooManyMarks`).
- **Layout minimum:** Visual rectangle must yield positive `panel_width` and `panel_height` (`SparklineError::LayoutTooSmall`).
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "spk-region-month",
  "kind": "sparkline",
  "title": "Monthly Trend by Region",
  "rect": { "x": 24, "y": 80, "width": 640, "height": 280 },
  "dimension": { "table": "Sales", "columns": ["Region", "Month"] },
  "measures": [
    { "id": "revenue", "label": "Revenue" }
  ],
  "sparkline": {
    "scale": "shared",
    "order": "ascending"
  }
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| `TooManyPanels` error (`> 24` panels) | First grouping column has more than 24 distinct categories under active filters | Apply a Top-N or page/slicer filter to limit panel count to `<= 24` |
| `TooManyMarks` error (`> 2000` marks) | `panels * points_per_panel` exceeds `2,000` finite values | Aggregate the point column to a coarser grain (e.g., month instead of day) |
| `set_dimension` fails with two-column error | Only 1 column was provided | Supply a 2-column `Dimension::tuple([panel_col, point_col])` |

## Related Documentation

- [Visualizations Overview](../)
- [Small multiples](../small-multiples/)
- [Line chart](../line/)
