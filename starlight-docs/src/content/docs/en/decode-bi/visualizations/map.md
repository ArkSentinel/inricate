---
title: Map
description: "Reference for the Map visual (tipoMap) in Decode BI, covering offline WGS84 GeoJSON assets, Choropleth and Outline modes, NFC join diagnostics, and V1 limits."
sidebar:
  label: Map
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoMap` |
| Wire Name | `map` |
| Category | Geospatial |
| `agrupación por categorías` | `true` |
| `consulta datos` | `true` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Map** visual renders offline geographic boundaries from a local WGS84 GeoJSON `FeatureCollection` asset embedded in the project, joining each geometry feature to a single model grouping column and coloring or outlining regions based on a measure. V1 is strictly offline: no external map tiles, no online geocoding, and no provider credentials.

## Required Data and Supported Fields

- **Dimensions:** Requires **1** grouping column (`Dimension` with `columns().len() == 1`) used as the join key against the GeoJSON feature property. Two-column groupings are rejected.
- **Measures:** Requires **exactly 1** `MeasureRequest` (`measures.len() == 1`). Passing 0 or 2+ measures returns an invariant error (`"a map fills exactly one measure"`).
- **Map configuration (`MapSpec`):** Required via `Visual::set_map(Some(MapSpec))`:
  - `asset`: `MapAssetId` referencing an imported project `MapAsset`.
  - `feature_property`: non-empty, control-character-free GeoJSON feature property name to join against the dimension column.
  - `mode` (`MapMode`): `Choropleth` (wire `"choropleth"`, default) or `Outline` (wire `"outline"`).
- **Completeness (`Visual::is_complete`):** Returns `true` only when `dimension.is_some()`, `measures.len() == 1`, **and** `map.is_some()`.
- **Visual-scoped filters:** Accepts `Filter` entries with `FilterScope::Visual`.

## Configuration and Formatting

- **Coordinate system and geometry:** Accepts **WGS84 (`EPSG:4326`)** GeoJSON `FeatureCollection` documents containing **`Polygon`** and **`MultiPolygon`** geometries with closed, non-degenerate rings and no antimeridian crossings (`> 180°` longitude jump refused by `bi-project::map_asset`). Coordinates are projected to Web Mercator metres for layout fitting.
- **Drawing modes (`MapMode`):**
  - `Choropleth`: fills matched polygons along a sequential color ramp scaled between the observed `[low, high]` finite values, with a legend strip (`LEGEND_WIDTH`) on the right.
  - `Outline`: draws feature outlines without a choropleth fill ramp.
- **Join semantics and diagnostics (`MapDiagnostics`):**
  - Join keys are compared using **Unicode NFC** normalization (Latin-1 and Latin Extended-A combining sequences composed; no whitespace trimming and no case folding).
  - Duplicate normalized keys on either the GeoJSON side (`MapError::DuplicateFeatureKey`) or the model side (`MapError::DuplicateModelKey`) refuse the map rather than guessing a color.
  - Emits structured `MapDiagnostics` (`feature_count`, `matched_features`, `unmatched_model_values`, `unmatched_feature_keys`) so unjoined rows or regions are always visible.
- **Locale formatting:** Legend bounds and accessibility node values (`role: "map"`) use `format_number(..., locale, NumberPolicy::Axis)` / `NumberPolicy::Grid` across `en-US`, `en-GB`, and `es-ES`.
- **`Measure.format` note:** `Measure.format` is stored metadata text and is **not** parsed or applied as a currency or percentage formatter by `bi_domain::locale`.
- **Analytics overlays:** Not supported (`AnalyticsescenaError::UnsupportedVisual`).

## Interactions

- **Hit-testing:** Each feature indexes its bounding box (`punto de datos`) carrying the matched model `valor de filtro` (or feature key text when unmatched).
- **`filtro cruzado` (default):** Clicking a map region filters target visuals on the page; the map never self-filters (`S -> S`).
- **`resaltado cruzado`:** Renders the highlighted subset when targeted, or preserves its full base geometry when acting as the selection source.
- **`None`:** Ignores selections from the configured source visual.
- **Slicers, drill-down, and bookmarks:** Receives `Slicer` / `grupo de segmentadores sincronizados` filters, supports `DrillHierarchy` / `DrillState`, and participates in `Bookmark` snapshots.

## Filters, Restrictions, and Limits

- **`MAX_MAP_ASSET_BYTES = 8 MiB` (`8 * 1024 * 1024` bytes):** Maximum size per GeoJSON asset embedded in the project document.
- **`MAX_MAP_ASSETS = 8`:** Maximum number of `MapAsset` entries per project.
- **`MAX_MAP_FEATURES = 10_000`:** Maximum features per GeoJSON collection (`MapError::TooManyFeatures`).
- **`MAX_MAP_MARKS = 40_000`:** Maximum drawing primitives (scanline fill spans and outline segments) emitted in one map scene; exceeding it refuses the scene (`MapError::TooManyMarks`) instead of drawing a truncated map.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "map-sales-country",
  "kind": "map",
  "title": "Revenue by Country",
  "rect": { "x": 24, "y": 80, "width": 640, "height": 420 },
  "dimension": { "table": "Geography", "columns": ["IsoCode"] },
  "measures": [
    { "id": "revenue", "label": "Revenue" }
  ],
  "map": {
    "asset": "world-countries",
    "feature_property": "iso_a2",
    "mode": "choropleth"
  }
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| `UnsupportedCrs` on GeoJSON import | File declares a CRS other than WGS84 (`EPSG:4326`) | Reproject the GeoJSON to WGS84 (`EPSG:4326`) before importing |
| `DuplicateModelKey` or `DuplicateFeatureKey` | Multiple rows or features normalize to the same join key | Ensure unique keys per region in both the GeoJSON property and grouped model column |
| `TooManyMarks` error | High-detail polygon geometry exceeds `40,000` scanline/outline marks | Simplify polygon vertices before importing or switch to `Outline` mode |
| Regions appear uncolored with high `unmatched_model_values` | Case or whitespace mismatch (exact NFC comparison performs no trim or case folding) | Align casing and trim whitespace in ETL/M transforms before joining |

## Related Documentation

- [Visualizations Overview](../)
- [Treemap](../treemap/)
- [Table](../table/)
