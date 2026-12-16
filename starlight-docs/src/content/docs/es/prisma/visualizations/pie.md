---
title: Gráfico circular
description: Referencia del visual Gráfico circular (VisualKind::Pie) en Prisma V1.0, cubriendo geometría polar por sectores, rechazo de negativos, formato, interacciones y límites.
sidebar:
  label: Gráfico circular
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Pie` |
| Nombre en formato | `pie` |
| Categoría | Parte-todo |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Gráfico circular** representa proporciones parte-todo de una medida positiva entre categorías mediante sectores angulares que parten del centro (`inner_r = 0.0`).

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **1** columna de agrupación (`Dimension` con `columns().len() == 1`). Las agrupaciones de dos columnas son rechazadas (`Visual::set_dimension` devuelve un error de invariante).
- **Medidas:** Requiere **al menos 1** `MeasureRequest`. `shape_pie_or_donut` traza la primera medida (`row.values.first()`).
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `!measures.is_empty()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Geometría polar (`shape_pie_or_donut`):** Partiendo de `-π/2` (las 12 en punto), cada categoría con valor finito positivo (`> 0.0`) recibe un ángulo `(val / total) * 2π`, renderizado de manera determinista mediante líneas radiales y segmentos de arco (`outer_r = (plot.width.min(plot.height) * 0.42).max(12.0)`).
- **Valores negativos y cero:**
  - Cualquier valor finito negativo (`< 0.0`) es rechazado explícitamente con `ShapeError::NonNumericMeasure { kind: "negative", ... }`, ya que las magnitudes negativas no tienen proporción angular válida.
  - Los valores exactamente iguales a cero (`0.0`), en blanco o no finitos se omiten; si no quedan sectores positivos, se muestra `EmptyReason::AllBlank`.
- **Etiquetas y formato regional:** Las etiquetas de categoría se colocan en `outer_r + 12.0` a lo largo del ángulo medio de cada sector; las claves numéricas usan `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Cada sector indexa una caja centroide de `16.0 x 16.0` (`DatumIdentity`) con `FilterValue::Text(label)` y `series_idx`.
- **`CrossFilter` (predeterminado):** Al hacer clic en un sector, filtra los visuales destino de la página; el gráfico circular nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Dibuja el subconjunto resaltado cuando es destino, o conserva el gráfico completo cuando actúa como origen.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup`, admite `DrillHierarchy` / `DrillState` y participa en instantáneas `Bookmark`.

## Filtros, restricciones y límites

- **Sin valores negativos:** Las filas de medida negativas provocan `ShapeError::NonNumericMeasure`.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "pie-channel-share",
  "kind": "pie",
  "title": "Cuota de ventas por canal",
  "rect": { "x": 24, "y": 80, "width": 360, "height": 300 },
  "dimension": { "table": "Sales", "columns": ["Channel"] },
  "measures": [
    { "id": "revenue", "label": "Ingresos" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Error `NonNumericMeasure (negative)` | Al menos una categoría devolvió un valor `< 0.0` | Filtre los valores negativos o cambie a [Gráfico de barras](../bar/) / [Gráfico de cascada](../waterfall/) |
| Las etiquetas de sectores se solapan | Hay demasiados sectores pequeños o un marco reducido | Filtre a las categorías principales o use [Gráfico de barras](../bar/) o [Mapa de árbol](../treemap/) |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Gráfico de dona](../donut/)
- [Mapa de árbol](../treemap/)
