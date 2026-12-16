---
title: Diagrama de caja
description: Referencia del visual Diagrama de caja (VisualKind::Boxplot) en Prisma V1.0, cubriendo cuartiles R-7, cercos de 1.5*IQR, marcadores de valores atípicos y límites.
sidebar:
  label: Diagrama de caja
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Boxplot` |
| Nombre en formato | `boxplot` |
| Categoría | Distribución |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Diagrama de caja** presenta un resumen estadístico de cinco números (`whisker_low`, `Q1`, `median`, `Q3`, `whisker_high`) junto con marcadores individuales para valores atípicos por grupo de categoría. Muestra dispersión, asimetría y valores extremos sin muestreo, operando sobre el 100 % de los valores finitos del resultado.

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **1** columna de agrupación (`Dimension` con `columns().len() == 1`) para agrupar las observaciones de cada caja. Las agrupaciones de dos columnas son rechazadas.
- **Medidas:** Requiere **al menos 1** `MeasureRequest`. `shape_boxplot` agrupa los valores numéricos finitos de la primera medida (`row.values.first()`) por etiqueta de categoría.
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `!measures.is_empty()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Resumen estadístico (`compute_boxplot` en `inricate_statistical`):**
  - **Cuartiles (`Q1`, `median`, `Q3`):** Calculados mediante interpolación lineal exacta **R-7** (`quantile_r7` en `p = 0.25`, `0.50`, `0.75`).
  - **Cercos de bigotes:** `low_fence = Q1 - 1.5 * IQR` y `high_fence = Q3 + 1.5 * IQR`, donde `IQR = Q3 - Q1`. Los bigotes se ajustan al menor valor observado `>= low_fence` y al mayor valor observado `<= high_fence`.
  - **Valores atípicos:** Todos los valores observados `< low_fence` o `> high_fence` se dibujan como marcadores cuadrados de `4.0 x 4.0` (`Color::series(1)`).
- **Escala y geometría de caja:** Usa `Scale::new(min_v, max_v, ...)` (no anclada en cero) con 5 marcas en el eje Y. El ancho de caja se limita a `8.0..=48.0` unidades lógicas (`(band_w * 0.5).clamp(8.0, 48.0)`).
- **Formato regional:** Las marcas del eje Y y las claves numéricas de categoría usan `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Cada rectángulo de caja indexa un `DatumIdentity` con la etiqueta del grupo (`FilterValue::Text(label)`).
- **`CrossFilter` (predeterminado):** Al hacer clic en una caja, filtra los visuales destino de la página; el diagrama de caja nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Muestra el subconjunto resaltado cuando es destino, o conserva las cajas base completas cuando actúa como origen.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup`, admite `DrillHierarchy` / `DrillState` y participa en instantáneas `Bookmark`.

## Filtros, restricciones y límites

- **Sin muestreo:** Todos los cuantiles, cercos y atípicos se calculan sobre el 100 % de los valores finitos.
- **Valores no finitos o en blanco:** Se ignoran por grupo; si no hay valores finitos en ningún grupo, se muestra `EmptyReason::AllBlank`.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "box-latency-region",
  "kind": "boxplot",
  "title": "Distribución de latencia por región",
  "rect": { "x": 24, "y": 80, "width": 520, "height": 300 },
  "dimension": { "table": "Telemetry", "columns": ["Region"] },
  "measures": [
    { "id": "latency_ms", "label": "Latencia (ms)" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Una caja se dibuja como línea horizontal plana sin bigotes | Todas las observaciones de esa categoría tienen el mismo valor (`Q1 == median == Q3`) | Comportamiento esperado cuando la varianza muestral es cero |
| Se muestra `EmptyReason::AllBlank` | La medida devolvió solo `BLANK` o valores no finitos | Verifique la expresión de la medida y los filtros activos de página o segmentador |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Histograma](../histogram/)
- [Gráfico de dispersión](../scatter/)
