---
title: Mapa
description: Referencia del visual Mapa (VisualKind::Map) en Prisma V1.0, cubriendo activos GeoJSON WGS84 sin conexión, modos Choropleth y Outline, diagnósticos de unión NFC y límites V1.
sidebar:
  label: Mapa
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Map` |
| Nombre en formato | `map` |
| Categoría | Geoespacial |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Mapa** renderiza límites geográficos sin conexión a partir de un activo local `FeatureCollection` GeoJSON en WGS84 incrustado en el proyecto, uniendo cada entidad geográfica con una columna de agrupación del modelo y rellenando o perfilando regiones según una medida. V1 es estrictamente sin conexión: sin teselas externas, sin geocodificación en línea y sin credenciales de proveedores.

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **1** columna de agrupación (`Dimension` con `columns().len() == 1`) usada como clave de unión frente a la propiedad GeoJSON. Las agrupaciones de dos columnas son rechazadas.
- **Medidas:** Requiere **exactamente 1** `MeasureRequest` (`measures.len() == 1`). Pasar 0 o 2+ medidas devuelve un error de invariante (`"a map fills exactly one measure"`).
- **Configuración de mapa (`MapSpec`):** Requerida mediante `Visual::set_map(Some(MapSpec))`:
  - `asset`: `MapAssetId` que referencia un `MapAsset` importado en el proyecto.
  - `feature_property`: nombre de propiedad GeoJSON no vacío y sin caracteres de control que coincide con la columna de dimensión.
  - `mode` (`MapMode`): `Choropleth` (formato `"choropleth"`, predeterminado) o `Outline` (formato `"outline"`).
- **Completitud (`Visual::is_complete`):** Devuelve `true` solo cuando `dimension.is_some()`, `measures.len() == 1` **y** `map.is_some()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Sistema de coordenadas y geometría:** Acepta documentos GeoJSON `FeatureCollection` en **WGS84 (`EPSG:4326`)** con geometrías **`Polygon`** y **`MultiPolygon`**, anillos cerrados no degenerados y sin cruces del antimeridiano (los saltos de longitud `> 180°` son rechazados por `bi-project::map_asset`). Las coordenadas se proyectan a metros Web Mercator para ajustar el diseño.
- **Modos de dibujo (`MapMode`):**
  - `Choropleth`: rellena los polígonos coincidentes según una rampa secuencial escalada entre los valores finitos `[low, high]` observados, con una leyenda (`LEGEND_WIDTH`) a la derecha.
  - `Outline`: dibuja únicamente el contorno de las entidades sin relleno coroplético.
- **Semántica de unión y diagnósticos (`MapDiagnostics`):**
  - Las claves se comparan mediante normalización **Unicode NFC** (composición de caracteres base Latin-1 / Latin Extended-A con diacríticos combinados; sin recorte de espacios ni plegado de mayúsculas/minúsculas).
  - Las claves normalizadas duplicadas en el GeoJSON (`MapError::DuplicateFeatureKey`) o en el modelo (`MapError::DuplicateModelKey`) rechazan el mapa en lugar de asignar colores arbitrarios.
  - Emite `MapDiagnostics` estructurados (`feature_count`, `matched_features`, `unmatched_model_values`, `unmatched_feature_keys`) para que las filas o regiones sin coincidencia sean siempre visibles.
- **Formato regional:** Los límites de la leyenda y los valores de accesibilidad (`role: "map"`) usan `format_number(..., locale, NumberPolicy::Axis)` / `NumberPolicy::Grid` en `en-US`, `en-GB` y `es-ES`.
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Cada entidad indexa su caja delimitadora (`DatumIdentity`) con el `FilterValue` del modelo coincidente (o el texto de la clave de entidad si no hubo coincidencia).
- **`CrossFilter` (predeterminado):** Al hacer clic en una región, filtra los visuales destino de la página; el mapa nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Dibuja el subconjunto resaltado cuando es destino, o conserva toda la geometría base cuando actúa como origen.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup`, admite `DrillHierarchy` / `DrillState` y participa en instantáneas `Bookmark`.

## Filtros, restricciones y límites

- **`MAX_MAP_ASSET_BYTES = 8 MiB` (`8 * 1024 * 1024` bytes):** Tamaño máximo por activo GeoJSON incrustado en el documento del proyecto.
- **`MAX_MAP_ASSETS = 8`:** Número máximo de activos `MapAsset` por proyecto.
- **`MAX_MAP_FEATURES = 10_000`:** Máximo de entidades por colección GeoJSON (`MapError::TooManyFeatures`).
- **`MAX_MAP_MARKS = 40_000`:** Máximo de primitivas de dibujo (franjas de relleno y segmentos de contorno) emitidas en una escena; superarlo rechaza la escena (`MapError::TooManyMarks`) en lugar de dibujar un mapa truncado.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "map-sales-country",
  "kind": "map",
  "title": "Ingresos por país",
  "rect": { "x": 24, "y": 80, "width": 640, "height": 420 },
  "dimension": { "table": "Geography", "columns": ["IsoCode"] },
  "measures": [
    { "id": "revenue", "label": "Ingresos" }
  ],
  "map": {
    "asset": "world-countries",
    "feature_property": "iso_a2",
    "mode": "choropleth"
  }
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Error `UnsupportedCrs` al importar GeoJSON | El archivo declara un CRS distinto de WGS84 (`EPSG:4326`) | Reproyecte el GeoJSON a WGS84 (`EPSG:4326`) antes de importarlo |
| Error `DuplicateModelKey` o `DuplicateFeatureKey` | Múltiples filas o entidades normalizan a la misma clave | Asegure claves únicas por región tanto en la propiedad GeoJSON como en la columna agrupada |
| Error `TooManyMarks` | La geometría de polígonos supera `40,000` marcas de relleno/contorno | Simplifique los vértices del polígono antes de importar o cambie al modo `Outline` |
| Regiones sin color y muchos `unmatched_model_values` | Diferencia de mayúsculas o espacios (la comparación NFC exacta no recorta ni pliega mayúsculas) | Alinee mayúsculas y elimine espacios en transformaciones ETL/M antes de unir |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Mapa de árbol](../treemap/)
- [Tabla](../table/)
