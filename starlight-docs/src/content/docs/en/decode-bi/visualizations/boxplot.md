---
title: Boxplot
description: "Reference for the Boxplot visual (tipoBoxplot) in Decode BI, covering R-7 quartiles, 1.5*IQR whisker fences, outlier markers, and limits."
sidebar:
  label: Boxplot
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoBoxplot` |
| Wire Name | `boxplot` |
| Category | Distribution |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Boxplot** visual displays a five-number statistical summary (`whisker_low`, `Q1`, `median`, `Q3`, `whisker_high`) and individual outlier markers per category group. It reveals distribution spread, skewness, and extreme values without sampling, operating on 100% of finite values in the result.

## Required Data and Supported Fields

- **Dimensions:** Requires **1** grouping column (`Dimension` with `columns().len() == 1`) used to group observations per box. Two-column groupings are rejected.
- **Measures:** Requires **at least 1** `MeasureRequest`. `shape_boxplot` aggregates finite numeric values from the first measure (`row.values.first()`) for each category label.
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `!measures.is_empty()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Statistical summary (`compute_boxplot` in `inricate_statistical`):**
  - **Quartiles (`Q1`, `median`, `Q3`):** Computed using exact **R-7** linear interpolation (`quantile_r7` at `p = 0.25`, `0.50`, `0.75`).
  - **Whisker fences:** `low_fence = Q1 - 1.5 * IQR` and `high_fence = Q3 + 1.5 * IQR`, where `IQR = Q3 - Q1`. Whiskers clamp to the lowest observed value `>= low_fence` and highest observed value `<= high_fence`.
  - **Outliers:** All observed values `< low_fence` or `> high_fence` are drawn as `4.0 x 4.0` square markers (`Color::series(1)`).
- **Scale & box geometry:** Uses `Scale::new(min_v, max_v, ...)` (not zero-anchored) with 5 Y-axis ticks. Box widths clamp to `8.0..=48.0` logical units (`(band_w * 0.5).clamp(8.0, 48.0)`).
- **Locale formatting:** Y-axis ticks and numeric category keys use `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Each box rectangle indexes a `punto de datos` carrying the group label (`valor de filtro::Text(label)`).
- **`filtro cruzado` (default):** Clicking a box filters target visuals on the page; the boxplot never self-filters (`S -> S`).
- **`resaltado cruzado`:** Renders the highlighted subset when targeted, or preserves its base boxes when acting as the selection source.
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters, supports `DrillHierarchy` / `DrillState`, and participates in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

- **No sampling:** All quantiles, fences, and outliers are computed over 100% of finite values.
- **Non-finite / blank values:** Ignored per group; if no finite values exist across any group, `EmptyReason::AllBlank` is shown.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "box-latency-region",
  "kind": "boxplot",
  "title": "Response Time Distribution by Region",
  "rect": { "x": 24, "y": 80, "width": 520, "height": 300 },
  "dimension": { "table": "Telemetry", "columns": ["Region"] },
  "measures": [
    { "id": "latency_ms", "label": "Latency (ms)" }
  ]
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| A box renders as a flat horizontal line with no whiskers | All observations in that category share the same value (`Q1 == median == Q3`) | Expected behavior when sample variance is zero |
| `EmptyReason::AllBlank` displayed | Measure produced only `BLANK` or non-finite values | Verify the measure expression and active page/slicer filters |

## Related Documentation

- [Visualizations Overview](../)
- [Histogram](../histogram/)
- [Scatter chart](../scatter/)
