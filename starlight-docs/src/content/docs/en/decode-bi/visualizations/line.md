---
title: Line chart
description: "Reference for the Line chart visual (tipoLine) in Decode BI, covering trend scales, blank gaps, M4 reduction, analytics overlays, and resaltado cruzado."
sidebar:
  label: Line chart
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoLine` |
| Wire Name | `line` |
| Category | Trend |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Supported (`ConstantLine`, `MeasureLine`, `ErrorBars`, `Forecast`, `Anomaly`) |

## Purpose

The **Line chart** visual plots a measure as connected points across an ordered category or numeric axis to emphasize trends and rates of change. Unlike bar and area charts, its value axis is **not** anchored at zero so subtle fluctuations remain legible.

## Required Data and Supported Fields

- **Dimensions:** Requires **1** grouping column (`Dimension` with `columns().len() == 1`). Two-column groupings are rejected (`Visual::set_dimension` returns an invariant error).
- **Measures:** Requires **at least 1** `MeasureRequest`. `shape_line` plots the first measure (`row.values.first()`).
- **Completeness (`Visual::is_complete`):** Returns `true` when `dimension.is_some()` and `!measures.is_empty()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Value scale (`Scale::new`):** Fitted to the observed `[min, max]` range rather than forced to `0`.
- **Blank and non-finite gaps:** `valor de consulta::Blank` or non-finite values break the line segment (`previous = None`) instead of interpolating across missing observations. Each finite point draws a `4.0 x 4.0` square marker with a `10.0 x 10.0` hit box (`MARKER_HIT`).
- **Locale formatting:** Y-axis ticks use `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays (`VisualAnalyticsSpec`, schema version `1`):** Supported via `shape_with_analytics`:
  - `ConstantLine`: Horizontal line at a finite `f64` value.
  - `MeasureLine`: Horizontal line from a `MeasureRef` resolved at the same snapshot `epoch` as the series (mismatched epoch returns `AnalyticsError::StaleMeasureRef`; unresolved returns `MissingMeasureRef`).
  - `ErrorBars`: Vertical error bars where `lower <= value <= upper` (from row bounds or explicit `error_bar_interval >= 0.0`).
  - `Forecast` (`ols-v1`): Ordinary least squares fit of `y` on `x` with whole `horizon` in `1..=12` (`MAX_FORECAST_HORIZON`). Requires a continuous numeric grouping column (`AnalyticsAxis::Numeric`), at least `3` finite pairs, and unique `x` values; categorical/text axes are refused (`DiscontinuousAxis`). No confidence interval is drawn in V1.
  - `Anomaly` (`modified-z-v1`): Modified z-score of OLS residuals (`abs(residual - median(residual)) / (1.4826 * MAD) >= threshold`, default `3.5`). Requires `AnalyticsAxis::Numeric`, at least `5` finite pairs, and unique `x` values; zero MAD emits a `ZeroDispersion` diagnostic.
  - Note: In the macOS desktop shell, `Forecast` and `Anomaly` overlays remain hidden in the Inspector UI pending the C48 integration gate (if present in a saved document, the Inspector displays an `analytics.hidden_overlay` notice).

## Interactions

- **Hit-testing:** Each point indexes a `10.0 x 10.0` `punto de datos` hit box carrying the row's `group_keys`.
- **`filtro cruzado` (default):** Clicking a point filters target visuals on the page; the line chart never self-filters (`S -> S`).
- **`resaltado cruzado`:** Supported with dual-opacity rendering (`shape_dimmed_marks`): non-highlighted markers and segments dim to `0.25` opacity (`alpha = 64`), while highlighted markers and segments where both endpoints are highlighted render at `1.0` opacity (`alpha = 255`).
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters, supports `DrillHierarchy` / `DrillState`, and participates in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

- **High-density reduction (`REDUCTION_THRESHOLD = 10_000`):** When `result.rows().len() > 10_000`, `shape_line` applies `reduce_m4` per physical pixel column inside each contiguous finite run (preserving blank gaps) exclusively to rendered screen marks. Statistical computations and exports always run on 100% of the data.
- **All-or-nothing analytics:** If any enabled analytics overlay fails validation or prerequisites, `compute_with_diagnostics` returns an `AnalyticsError` with no partial overlay marks.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "line-monthly-rev",
  "kind": "line",
  "title": "Revenue Trend",
  "rect": { "x": 24, "y": 80, "width": 600, "height": 280 },
  "dimension": { "table": "Calendar", "columns": ["PeriodIndex"] },
  "measures": [
    { "id": "revenue", "label": "Revenue" }
  ],
  "analytics": {
    "schema_version": 1,
    "constant_line": 50000.0,
    "forecast": { "horizon": 3 }
  }
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| Forecast or Anomaly fails with `DiscontinuousAxis` | Grouping column contains text or date strings rather than finite numbers | Use a numeric index/period column for OLS-based overlays |
| `StaleMeasureRef` error on `MeasureLine` | `MeasureRef` epoch does not match the current query snapshot epoch | Re-resolve the `MeasureRef` against the active snapshot |
| Line breaks into disconnected segments | Intermediate rows contain `BLANK` or non-finite values | Expected behavior (gaps are not interpolated); filter or handle blanks in DAX if continuity is desired |

## Related Documentation

- [Visualizations Overview](../)
- [Area chart](../area/)
- [Scatter chart](../scatter/)
- [Sparkline](../sparkline/)
