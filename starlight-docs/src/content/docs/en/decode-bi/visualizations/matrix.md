---
title: Matrix
description: "Reference for the Matrix visual (tipoMatrix) in Decode BI, covering two-key pivoting, non-additive Ravel grand totals, overflow column counts, and limits."
sidebar:
  label: Matrix
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoMatrix` |
| Wire Name | `matrix` |
| Category | Tabular |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Matrix** visual displays a cross-tabulated grid with category keys down the rows and either multiple measures or a second grouping dimension across the column headers. It also supports authoritative non-additive grand totals evaluated directly by Ravel (`shape_matrix_with_total`) rather than summing UI rows locally.

## Required Data and Supported Fields

- **Dimensions:** Requires **1 or 2** grouping columns (`Dimension` with 1 or 2 columns):
  - **1 column:** Rows correspond to categories and columns correspond to the visual's measures (`measures`).
  - **2 columns (`Dimension::tuple`):** The first column defines row headers and the second column pivots into column headers. In two-column mode, `shape_matrix` requires **exactly 1 measure** (`measures.len() > 1` returns `error de visualización::UnsupportedShape`).
- **Measures:** Requires **at least 1** `MeasureRequest` (exactly 1 when grouped by 2 columns).
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `!measures.is_empty()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Column sizing and overflow (`shape_matrix`):** Reserves `35%` (`MATRIX_LABEL_SHARE = 0.35`) of inner width for row labels, and enforces a minimum column width of `MATRIX_COLUMN = 56.0` logical units. When more series/measure columns exist than fit, excess columns are dropped and counted explicitly in a `+N more` column header.
- **Grand total row (`shape_matrix_with_total`):** `Page::plan_visual_query` emits an unaggregated `grand_total` query (`dimension = None`) so non-additive measures (such as ratios or distinct counts) display an exact total computed by Ravel.
- **Locale formatting:** Numeric cells use `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`). `BLANK` and non-finite values render as `—`; booleans render as `TRUE`/`FALSE` (`shape_matrix`) or Rust bool strings (`shape_matrix_with_total`). Long headers and labels truncate with Unicode-safe ellipsis (`…`).
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Each populated body cell indexes a `punto de datos` carrying `[row_key]` (single-key mode, with `series_idx` identifying the measure column) or `[row_key, col_key]` (two-key mode). Missing cells draw nothing and are not indexed.
- **`filtro cruzado` (default):** Clicking a cell filters target visuals on the page by its row key or `(row_key, col_key)` tuple; the matrix never self-filters (`S -> S`).
- **`resaltado cruzado`:** Renders the highlighted subset when targeted, or preserves its full base matrix when acting as the selection source.
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters, supports `DrillHierarchy` / `DrillState`, and participates in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

- **Two-key measure restriction:** Combining a 2-column `Dimension` with `measures().len() > 1` returns `error de visualización::UnsupportedShape("a matrix with a two-column grouping shows one measure per cell")`.
- **Row and column clipping:** Columns narrower than `56.0` logical units trigger `+N more` overflow; rows are clipped cleanly to available vertical space (`ROW_HEIGHT = 22.0`).
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "mtx-region-quarter",
  "kind": "matrix",
  "title": "Sales by Region and Quarter",
  "rect": { "x": 24, "y": 80, "width": 640, "height": 340 },
  "dimension": { "table": "Sales", "columns": ["Region", "Quarter"] },
  "measures": [
    { "id": "revenue", "label": "Revenue" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| `UnsupportedShape` error with 2 columns | More than one measure was added alongside a 2-column grouping | Keep only 1 measure for two-key pivoting, or use a 1-column dimension for multi-measure columns |
| Header shows `+N more` | Visual width cannot fit all column headers at `>= 56.0` units each | Widen the matrix or filter the second dimension column |
| Grand total differs from sum of visible rows | Measure is non-additive (e.g., `DISTINCTCOUNT` or ratio) | Expected behavior: `grand_total` is computed authoritatively by Ravel |

## Related Documentation

- [Visualizations Overview](../)
- [Table](../table/)
- [Bar chart](../bar/)
