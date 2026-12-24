---
title: Bar chart
description: "Reference for the Bar chart visual (tipoBar) in Decode BI, covering single and two-key grouped bars, zero-anchored axes, resaltado cruzado dual-opacity, and limits."
sidebar:
  label: Bar chart
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoBar` |
| Wire Name | `bar` |
| Category | Comparison |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Bar chart** visual compares measure magnitudes across categories using vertical rectangular bars anchored at zero. When given a two-column grouping dimension, it automatically renders grouped bars per category with a color-coded legend strip on the right.

## Required Data and Supported Fields

- **Dimensions:** Requires **1 or 2** grouping columns (`Dimension` with 1 or 2 columns):
  - 1 column: renders one bar per category.
  - 2 columns (`Dimension::tuple`): the first column defines X-axis categories and the second column defines grouped legend series.
- **Measures:** Requires **at least 1** `MeasureRequest`. `shape_bar` plots the first measure (`row.values.first()`).
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `!measures.is_empty()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Zero-anchored value axis (`Scale::anchored_at_zero`):** The vertical Y axis always includes `0` so bar lengths remain proportional and differences are never exaggerated by axis truncation. Negative values draw downward below the baseline.
- **Blank and non-finite handling:** Rows with `valor de consulta::Blank` or non-finite values are skipped rather than drawn as zero-length bars. If all rows are blank, `EmptyReason::AllBlank` is rendered.
- **Category & value formatting:** Numeric axis ticks and numeric category keys use `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`). Category labels are truncated to fit their slot using Unicode-safe ellipsis (`…`).
- **Legend overflow:** In two-key mode, a `96.0`-unit legend strip is reserved on the right. If more series exist than fit vertically, the legend emits a `+N more` indicator instead of silently dropping series.
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Each bar indexes a `punto de datos` carrying the row's `group_keys` (1 key for single-series, 2 keys `[category, series]` for grouped bars).
- **`filtro cruzado` (default):** Clicking a bar filters target visuals on the page by the clicked category (or `(category, series)` tuple). The source chart never self-filters (`S -> S`).
- **`resaltado cruzado`:**
  - Single-key `Bar` supports true dual-opacity highlighting (`shape_bar_highlighted`): non-highlighted base bars render at `0.25` opacity (`alpha = 64`) and highlighted subsets render on top at `1.0` opacity (`alpha = 255`), emitting `AccessibilityNode` entries (`role: "bar"`).
  - Two-key grouped `Bar` falls back to subset filtering when targeted, or preserves its full base chart when acting as the selection source.
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters, supports `DrillHierarchy` / `DrillState`, and preserves filters/drill state in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

- **Non-numeric measures:** Non-numeric, non-blank measure values return `error de visualización::NonNumericMeasure`.
- **Blank category keys:** Rendered as `(blank)` in single-key mode (or `—` in highlighted mode).
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "bar-rev-region",
  "kind": "bar",
  "title": "Revenue by Region and Channel",
  "rect": { "x": 24, "y": 160, "width": 560, "height": 300 },
  "dimension": { "table": "Sales", "columns": ["Region", "Channel"] },
  "measures": [
    { "id": "revenue", "label": "Revenue" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| Legend displays `+N more` | Visual height cannot fit all second-key series entries | Increase visual height or filter to top series |
| A category has no bar | Its measure evaluated to `BLANK` (skipped deliberately) | Check model data or use `COALESCE` if zero should be plotted |
| Cross-highlight shows subset instead of dimmed bars | Two-column grouping is active (`single_key == false`) | Use a single grouping column for `0.25`/`1.0` dual-opacity bars |

## Related Documentation

- [Visualizations Overview](../)
- [Stacked bar chart](../stacked-bar/)
- [Stacked column chart](../stacked-column/)
- [Combo (dual axis)](../combo-dual-axis/)
