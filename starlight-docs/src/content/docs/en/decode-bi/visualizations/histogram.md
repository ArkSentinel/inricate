---
title: Histogram
description: "Reference for the Histogram visual (tipoHistogram) in Decode BI, covering Freedman-Diaconis and Sturges binning, 100% data computation, formatting, and limits."
sidebar:
  label: Histogram
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoHistogram` |
| Wire Name | `histogram` |
| Category | Distribution |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Histogram** visual summarizes the empirical frequency distribution of a measure across grouped rows by partitioning all finite values into contiguous bins. It computes bin widths deterministically without sampling, operating on 100% of the returned data.

## Required Data and Supported Fields

- **Dimensions:** Requires **1** grouping column (`Dimension` with `columns().len() == 1`) defining the observations over which the measure is evaluated. Two-column groupings are rejected.
- **Measures:** Requires **at least 1** `MeasureRequest`. `shape_histogram` extracts finite numeric values from the first measure (`row.values.first()`).
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `!measures.is_empty()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Binning algorithm (`compute_histogram_bins` in `inricate_statistical`):**
  1. Non-finite and blank values are ignored; remaining values are sorted via `f64::total_cmp`.
  2. If all values are identical (`max - min < f64::EPSILON`), a single bin `[min - 0.5, max + 0.5]` is produced.
  3. Computes `IQR = Q3 - Q1` using R-7 quantiles (`quantile_r7`).
  4. When `IQR > 0`, applies the **Freedman-Diaconis** rule: bin width `2 * IQR * n^(-1/3)`, clamped to `1..=64` bins.
  5. When `IQR == 0` (or bin width is non-positive/non-finite), falls back to **Sturges'** rule: `ceil(log2(n) + 1)`, clamped to `1..=64` bins.
- **Value axis:** Count axis is anchored at zero (`Scale::anchored_at_zero(0.0, max_count, ...)`).
- **Locale formatting:** Frequency ticks use `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Each bin bar indexes a `punto de datos` whose `group_keys` contains `valor de filtro::Number(bin.start)`.
- **`filtro cruzado` (default):** Receives page-level filters, slicers, and cross-filters from other visuals; clicking a bin emits a selection on `bin.start`.
- **`resaltado cruzado`:** Renders the highlighted subset when targeted, or preserves its base distribution when acting as the selection source.
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters, supports `DrillHierarchy` / `DrillState`, and participates in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

- **Maximum bin count:** Capped at `64` bins.
- **No sampling:** All statistical binning runs on 100% of finite values in the query result.
- **Empty states:** Renders `EmptyReason::NoData` for empty rows and `EmptyReason::AllBlank` if no finite numeric values exist.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "hist-order-value",
  "kind": "histogram",
  "title": "Order Amount Distribution",
  "rect": { "x": 24, "y": 80, "width": 520, "height": 280 },
  "dimension": { "table": "Orders", "columns": ["OrderId"] },
  "measures": [
    { "id": "order_total", "label": "Order Total" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| Only 1 bin is drawn | All finite measure values are identical | Expected behavior (`[min - 0.5, max + 0.5]` single-bin fallback) |
| Fewer bins than expected on skewed data with many ties | `Q1 == Q3` (`IQR == 0`) triggers the Sturges fallback `ceil(log2(n) + 1)` | Expected behavior to avoid zero-width Freedman-Diaconis bins |

## Related Documentation

- [Visualizations Overview](../)
- [Boxplot](../boxplot/)
- [Bar chart](../bar/)
