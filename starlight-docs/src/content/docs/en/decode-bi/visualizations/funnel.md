---
title: Funnel chart
description: "Reference for the Funnel chart visual (tipoFunnel) in Decode BI, covering proportional centered conversion stages, formatting, interactions, and limits."
sidebar:
  label: Funnel chart
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoFunnel` |
| Wire Name | `funnel` |
| Category | Part-to-whole |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Funnel chart** visual displays sequential conversion or pipeline stages as horizontally centered proportional bars scaled relative to the largest stage value.

## Required Data and Supported Fields

- **Dimensions:** Requires **1** grouping column (`Dimension` with `columns().len() == 1`) representing the funnel stages. Two-column groupings are rejected (`Visual::set_dimension` returns an invariant error).
- **Measures:** Requires **at least 1** `MeasureRequest`. `shape_gauge_or_funnel` evaluates the first measure (`row.values.first()`).
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `!measures.is_empty()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Proportional centered bars (`shape_gauge_or_funnel(..., is_gauge = false)`):**
  - Collects rows whose first measure value is finite and `>= 0.0` (blank, negative, and non-finite rows are skipped).
  - Computes `max_v = max(stage_values).max(1.0)` and draws each stage bar centered horizontally with width `((val / max_v) * plot.width).max(2.0)` and `Color::series(idx)`.
  - Stage labels render centered inside each bar in `Color::WHITE` at font size `10.0`.
- **Locale formatting:** Numeric stage keys render via `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Each stage bar indexes a `punto de datos` carrying `valor de filtro::Text(label)` and `series_idx: idx`.
- **`filtro cruzado` (default):** Clicking a funnel stage filters target visuals on the page by that stage; the funnel chart never self-filters (`S -> S`).
- **`resaltado cruzado`:** Renders the highlighted subset when targeted, or preserves its full funnel when acting as the selection source.
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters, supports `DrillHierarchy` / `DrillState`, and participates in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

- **Non-negative stages only:** Rows with negative, blank, or non-finite values are skipped; if no valid stages remain, `EmptyReason::AllBlank` is rendered.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "fnl-sales-pipeline",
  "kind": "funnel",
  "title": "Sales Conversion Funnel",
  "rect": { "x": 24, "y": 80, "width": 440, "height": 320 },
  "dimension": { "table": "Pipeline", "columns": ["Stage"] },
  "measures": [
    { "id": "lead_count", "label": "Leads" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| Stages are not ordered from largest to smallest | Query result is ordered alphabetically by stage label rather than sorted by measure or stage index | Sort the stage column or include a numeric stage prefix |
| `EmptyReason::AllBlank` displayed | All stage values are negative, `BLANK`, or non-finite | Verify the measure formula and active page/slicer filters |

## Related Documentation

- [Visualizations Overview](../)
- [Gauge](../gauge/)
- [Bar chart](../bar/)
