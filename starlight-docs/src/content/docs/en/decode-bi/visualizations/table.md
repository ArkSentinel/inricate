---
title: Table
description: "Reference for the Table visual (tipoTable) in Decode BI, covering multi-measure tabular layout, grand totals, formatting, interactions, and limits."
sidebar:
  label: Table
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoTable` |
| Wire Name | `table` |
| Category | Tabular |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Table** visual renders a structured, row-by-row tabular listing with one grouping column on the left and one or more evaluated measure columns to the right. It is designed for exact value lookup, multi-measure comparison across categories, and authoritative non-additive grand totals evaluated directly by Ravel.

## Required Data and Supported Fields

- **Dimensions:** Requires **1** grouping column (`Dimension` with `columns().len() == 1`). Two-column groupings are rejected (`Visual::set_dimension` returns an invariant error).
- **Measures:** Requires **at least 1** `MeasureRequest` (`measures().len() >= 1`). Multiple measures render side by side as additional columns.
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `!measures.is_empty()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual` (at most one filter per `(table, column)`).

## Configuration and Formatting

- **Column layout (`shape_table`):** Equal-width columns (`(rect.width - PADDING) / (1 + measures.len())`) below a header row separated by a horizontal grid line (`ROW_HEIGHT = 22.0`).
- **Alignment:** Category keys and text/boolean measure values are left-aligned; finite numeric measure values, non-finite numbers (`—`), and `BLANK` (`—`) are right-aligned for vertical digit comparison.
- **Locale formatting:** Numeric cells use `format_number(..., locale, NumberPolicy::Axis)` across `en-US`, `en-GB`, and `es-ES` (up to 4 decimals, trailing zeros trimmed, scientific notation outside `1e-4..1e9`). Unknown locale tags fall back to `en-US`.
- **Boolean and blank formatting:** Booleans render as `TRUE` or `FALSE`; `BLANK` and non-finite numbers render as `—`.
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`. Literal text values such as `"12%"` remain verbatim text.
- **Analytics overlays:** Attempting to apply `VisualAnalyticsSpec` via `shape_with_analytics` returns `AnalyticsescenaError::UnsupportedVisual`.

## Interactions

- **Hit-testing:** Each visible row indexes the entire horizontal row band (`punto de datos` with the row's `group_keys`) so clicking anywhere on a row emits a `selección`.
- **`filtro cruzado` (default):** Selecting a row filters other target visuals on the page via `F_cross`; the table itself never self-filters (`S -> S`).
- **`resaltado cruzado`:** Because `Table` does not use dual-opacity dimming (`0.25`/`1.0`), when targeted by a `resaltado cruzado` selection it renders the highlighted subset directly; when acting as the selection source, it retains its full base result.
- **`None`:** Ignores selections from the configured source visual.
- **Grand total query (`VisualQueryPlan::grand_total`):** `Page::plan_visual_query` emits an unaggregated `grand_total` `QueryRequest` (`dimension = None`) alongside `base` so non-additive measures (such as `DISTINCTCOUNT` or ratios) are computed by Ravel rather than summed in UI code.
- **Slicers, drill-down, and bookmarks:** Receives page-level `Slicer` filters and `grupo de segmentadores sincronizados` selections. Supports `DrillHierarchy` / `DrillState` (replacing the active grouping column and pinning ancestor `path_filters`) and participates in `Bookmark` snapshots (`page_filters`, `drill_states`, `hidden_visuals`).

## Filters, Restrictions, and Limits

- **Row capacity:** `shape_table` renders only as many rows as fit inside `rect.height` (`((rect.height - top - PADDING) / ROW_HEIGHT).floor()`), stopping cleanly at the visual frame instead of overflowing.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.
- **Empty states:** Renders `EmptyReason::NoData` if `result.rows()` is empty, or `EmptyReason::Incomplete` if measures or dimension are missing.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "tbl-sales-category",
  "kind": "table",
  "title": "Revenue and Margin by Category",
  "rect": { "x": 24, "y": 80, "width": 560, "height": 320 },
  "dimension": { "table": "Products", "columns": ["Category"] },
  "measures": [
    { "id": "total_revenue", "label": "Total Revenue" },
    { "id": "gross_margin", "label": "Gross Margin" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| Two-column grouping rejected | `Table` accepts only a single grouping column | Use [Matrix](../matrix/) for two-column row/column pivoting |
| Lower rows are not visible | Frame height is shorter than `ROW_HEIGHT * row_count` | Increase visual height or filter rows with a [Slicer](../slicer/) |
| Currency symbol missing from numbers | `Measure.format` is descriptive metadata only | Include unit context in the measure label or visual title |

## Related Documentation

- [Visualizations Overview](../)
- [Matrix](../matrix/)
- [Slicer](../slicer/)
