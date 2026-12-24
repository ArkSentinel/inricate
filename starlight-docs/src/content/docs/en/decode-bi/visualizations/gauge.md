---
title: Gauge
description: "Reference for the Gauge visual (tipoGauge) in Decode BI, covering bounded progress meter against target, non-categorical behavior, formatting, and limits."
sidebar:
  label: Gauge
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoGauge` |
| Wire Name | `gauge` |
| Category | KPI |
| `agrupación por categorías` | `false` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Gauge** visual compares a single scalar actual measure against a target scale as a bounded `[0, target]` progress meter with a centered numeric readout. Like [Card (KPI)](../kpi/), it does not group by a category dimension.

## Required Data and Supported Fields

- **Dimensions:** Must have **no** grouping dimension (`dimension == None`). Assigning any `Dimension` returns an invariant error because `agrupación por categorías()` is `false`.
- **Measures:** Requires **at least 1** `MeasureRequest` (up to 2 used):
  - 1st measure (`row.values.first()`): current value (`val`).
  - 2nd measure (`row.values.get(1)`, optional): target maximum (`target`, must be finite and `> 0.0`). If omitted, non-finite, or `<= 0.0`, the target falls back to `val.abs().max(100.0)`.
- **Completeness (`Visual::is_complete`):** Returns `true` when `!measures.is_empty()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Meter layout (`shape_gauge_or_funnel(..., is_gauge = true)`):** Draws a full-width background track (`Color::GRID`, height `20.0`) and a filled progress bar (`Color::series(0)`) of width `(plot.width * (val / target).clamp(0.0, 1.0)).max(1.0)`, with the formatted `val` centered above the bar at font size `16.0`.
- **Locale formatting:** The scalar readout uses `format_number(val, locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **Blank and non-finite handling:** If the primary measure value is `BLANK` or non-finite, `EmptyReason::AllBlank` is rendered.
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Indexes a `punto de datos` on the progress bar with `group_keys: vec![]` and `series_idx: 0`. Because `Gauge` has no category keys, it does not drive category-based cross-filtering on other visuals.
- **`filtro cruzado` (default):** Reacts to page filters, slicers (`grupo de segmentadores sincronizados`), and cross-filters from categorical visuals.
- **`resaltado cruzado`:** Renders the filtered scalar value/target when targeted.
- **`None`:** Ignores selections from the configured source visual.
- **Drill-down and bookmarks:** Does not support `DrillHierarchy` (no grouping dimension), but honors `Bookmark` page filters and `hidden_visuals`.

## Filters, Restrictions, and Limits

- **No grouping dimension:** Refuses `set_dimension(Some(...))`.
- **Fill ratio clamping:** Progress fill ratio `(val / target)` is clamped to `[0.0, 1.0]`; values exceeding `target` fill 100% of the track while displaying the true numeric `val`.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "gauge-quota-attainment",
  "kind": "gauge",
  "title": "Quarterly Quota Attainment",
  "rect": { "x": 280, "y": 24, "width": 260, "height": 140 },
  "dimension": null,
  "measures": [
    { "id": "ytd_sales", "label": "YTD Sales" },
    { "id": "sales_quota", "label": "Quota Target" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| Setting a dimension fails | `Gauge` is non-categorical (`agrupación por categorías() == false`) | Remove the grouping dimension or use [Bar chart](../bar/) for grouped targets |
| Progress fill defaults to a `100` scale | No 2nd measure was supplied (or 2nd measure was `<= 0`) | Add a positive target measure as the 2nd item in `measures` |

## Related Documentation

- [Visualizations Overview](../)
- [Card (KPI)](../kpi/)
- [Funnel chart](../funnel/)
