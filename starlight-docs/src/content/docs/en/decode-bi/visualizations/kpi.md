---
title: Card (KPI)
description: "Reference for the Card / KPI visual (tarjeta KPI) in Decode BI, covering headline measure display, BLANK handling, locale formatting, and limits."
sidebar:
  label: Card (KPI)
---

| Property | Value |
|---|---|
| `VisualKind` | `tarjeta KPI` |
| Wire Name | `kpi` |
| Category | KPI |
| `agrupación por categorías` | `false` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Card (KPI)** visual displays a single ungrouped headline number centered in a card along with an optional title and the measure label. It provides an immediate executive summary of a scalar measure without collapsing magnitude into misleading abbreviations or turning missing values into `0`.

## Required Data and Supported Fields

- **Dimensions:** Must have **no** grouping dimension (`dimension == None`). Assigning any `Dimension` returns an invariant error (`"a KPI card must not group by a dimension"`).
- **Measures:** Requires **at least 1** `MeasureRequest` (`measures().len() >= 1`). `shape_kpi` reads the first row's first measure value (`result.rows().first().and_then(|row| row.values.first())`) and displays the first measure's label at the bottom of the card.
- **Completeness (`Visual::is_complete`):** Returns `true` when `!measures.is_empty()` (`agrupación por categorías()` is `false`).
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Headline rendering (`shape_kpi`):** Draws the optional visual title at top-left, the headline value centered at `KPI_SIZE = 34.0` logical units, and the measure label centered near the bottom edge.
- **Locale formatting:** Finite numbers are formatted with `format_number(n, locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`). Numbers inside `1e-4..1e9` retain full un-abbreviated integral digits with regional grouping separators and up to 4 decimals (trimmed); values outside `1e-4..1e9` switch to scientific notation.
- **BLANK and non-finite behavior:** `valor de consulta::Blank`, `None` (empty result), or non-finite numbers render as an em dash (`—`), **never** `0`, distinguishing missing data from a measured zero.
- **Text and boolean values:** `valor de consulta::Text` renders verbatim; `valor de consulta::Boolean` renders as `TRUE` or `FALSE`.
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Emitting selections:** Because `KpiCard` is non-categorical (`agrupación por categorías() == false`) and indexes no per-category datums in `shape_kpi`, it does not emit `selección` events.
- **Receiving `filtro cruzado` (default):** Reacts to page filters, slicers (`grupo de segmentadores sincronizados`), and cross-filters from categorical visuals on the same page.
- **Receiving `resaltado cruzado`:** Renders the filtered/highlighted scalar result when targeted by a `resaltado cruzado` source.
- **`None`:** Ignores selections from a configured source visual.
- **Drill-down and bookmarks:** Does not support `DrillHierarchy` (no grouping dimension), but honors `Bookmark` page filters and `hidden_visuals` visibility state.

## Filters, Restrictions, and Limits

- **No grouping dimension:** Refuses `set_dimension(Some(...))`.
- **No magnitude abbreviation:** Does not abbreviate values to `K`/`M`/`B` suffixes; exact magnitude remains visible (switching to `e`-notation only at `>= 1e9` or `< 1e-4` per `NumberPolicy::Axis`).
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "kpi-net-revenue",
  "kind": "kpi",
  "title": "Net Revenue",
  "rect": { "x": 24, "y": 24, "width": 240, "height": 120 },
  "dimension": null,
  "measures": [
    { "id": "net_revenue", "label": "Net Revenue (USD)" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| Card displays `—` instead of a number | Active filters leave no matching rows, or the measure evaluates to `BLANK` / non-finite | Inspect page/slicer filters or wrap the DAX measure with `COALESCE(..., 0)` if zero is intended |
| Assigning a column fails | `KpiCard` does not accept a grouping dimension | Use [Table](../table/), [Bar chart](../bar/), or [Multi-row / Matrix](../matrix/) for grouped values |
| Currency symbol not rendered | `Measure.format` is stored as text and not evaluated | Place the currency or unit in the title or measure label |

## Related Documentation

- [Visualizations Overview](../)
- [Gauge](../gauge/)
- [Table](../table/)
