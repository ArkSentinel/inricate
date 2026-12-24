---
title: Treemap
description: "Reference for the Treemap visual (tipoTreemap) in Decode BI, covering squarified O(N log N) layout, non-positive exclusion notice, formatting, and limits."
sidebar:
  label: Treemap
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoTreemap` |
| Wire Name | `treemap` |
| Category | Part-to-whole |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Treemap** visual represents part-to-whole proportions as nested space-filling rectangles whose areas are proportional to a positive measure. It uses an `O(N log N)` **squarified treemap** algorithm (`compute_squarified_treemap`) to minimize elongated aspect ratios across up to thousands of categories.

## Required Data and Supported Fields

- **Dimensions:** Accepts **1 or 2** grouping columns in `Visual::set_dimension`. (`shape_treemap` tiles categories using the first key `r.keys.first()`.)
- **Measures:** Requires **at least 1** `MeasureRequest`. `shape_treemap` sizes tiles by the first measure (`row.values.first()`).
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `!measures.is_empty()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Squarified layout (`compute_squarified_treemap`):**
  - Sorts valid items in descending order by value (`b.1.total_cmp(&a.1)`) and recursively packs rows along the shorter remaining rectangle side to optimize aspect ratios.
  - **Exclusion of non-positive and non-finite values:** Any value `<= 0.0` or non-finite (`NaN`, `Infinity`) is excluded because negative or zero area cannot be drawn proportionally. When `excluded > 0`, `shape_treemap` explicitly renders `"{excluded} non-positive excluded"` in the top-right corner so omitted items are never hidden silently.
- **Tile labeling:** Labels render inside tiles only when `tile.rect.width > 36.0` and `tile.rect.height > 18.0`, truncating with `"..."` when the label exceeds available tile width.
- **Locale formatting:** Numeric category keys render via `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Each tile rectangle indexes a `punto de datos` carrying `valor de filtro::Text(tile.label)`.
- **`filtro cruzado` (default):** Clicking a tile filters target visuals on the page by that category; the treemap never self-filters (`S -> S`).
- **`resaltado cruzado`:** Renders the highlighted subset when targeted, or preserves its full treemap when acting as the selection source.
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters, supports `DrillHierarchy` / `DrillState`, and participates in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

- **Positive values only:** Values `<= 0` or non-finite are excluded and counted in the on-scene notice. If all values are non-positive or blank (`tiles.is_empty()`), `EmptyReason::AllBlank` is rendered.
- **Label visibility threshold:** Tiles `<= 36.0` wide or `<= 18.0` tall omit text labels to avoid overlapping text.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "tm-sales-subcat",
  "kind": "treemap",
  "title": "Revenue Share by Subcategory",
  "rect": { "x": 24, "y": 80, "width": 560, "height": 320 },
  "dimension": { "table": "Products", "columns": ["Subcategory"] },
  "measures": [
    { "id": "revenue", "label": "Revenue" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| Top-right shows `N non-positive excluded` | Some categories have values `<= 0` or non-finite | Expected notice: filter out returns/losses or switch to [Bar chart](../bar/) / [Waterfall chart](../waterfall/) to show negatives |
| Small tiles have no text labels | Tile dimensions are `<= 36.0 x 18.0` logical units | Increase the treemap frame size or filter to top categories |

## Related Documentation

- [Visualizations Overview](../)
- [Pie chart](../pie/)
- [Donut chart](../donut/)
