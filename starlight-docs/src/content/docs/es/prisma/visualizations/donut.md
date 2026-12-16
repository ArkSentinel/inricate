---
title: Gráfico de dona
description: Referencia del visual Gráfico de dona (VisualKind::Donut) en Prisma V1.0, cubriendo geometría de anillo, rechazo de negativos, formato, interacciones y límites.
sidebar:
  label: Gráfico de dona
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Donut` |
| Nombre en formato | `donut` |
| Categoría | Parte-todo |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Gráfico de dona** muestra proporciones parte-todo de una medida positiva entre categorías en forma de anillo (`inner_r = outer_r * 0.52`). Comparte el mismo motor de trazado polar determinista y las mismas reglas de validación que el [Gráfico circular](../pie/).

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **1** columna de agrupación (`Dimension` con `columns().len() == 1`). Las agrupaciones de dos columnas son rechazadas (`Visual::set_dimension` devuelve un error de invariante).
- **Medidas:** Requiere **al menos 1** `MeasureRequest`. `shape_pie_or_donut` traza la primera medida (`row.values.first()`).
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `!measures.is_empty()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Geometría de anillo (`shape_pie_or_donut(..., is_donut = true)`):** Dibuja segmentos de arco exteriores (`outer_r = (plot.width.min(plot.height) * 0.42).max(12.0)`) e interiores (`inner_r = outer_r * 0.52`) comenzando en `-π/2`, con divisores radiales blancos.
- **Valores negativos y cero:**
  - Los valores finitos negativos (`< 0.0`) se rechazan explícitamente con `ShapeError::NonNumericMeasure { kind: "negative", ... }`.
  - Los valores iguales a cero (`0.0`), en blanco o no finitos se omiten; si no quedan sectores positivos, se muestra `EmptyReason::AllBlank`.
- **Etiquetas y formato regional:** Las etiquetas de categoría se ubican en `outer_r + 12.0` sobre el ángulo medio del sector; las claves numéricas usan `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Cada segmento indexa una caja de `16.0 x 16.0` (`DatumIdentity`) en el radio medio del anillo `(outer_r + inner_r) * 0.5` con `FilterValue::Text(label)` y `series_idx`.
- **`CrossFilter` (predeterminado):** Al hacer clic en un segmento, filtra los visuales destino de la página; el gráfico de dona nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Dibuja el subconjunto resaltado cuando es destino, o conserva el gráfico completo cuando actúa como origen.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup`, admite `DrillHierarchy` / `DrillState` y participa en instantáneas `Bookmark`.

## Filtros, restricciones y límites

- **Sin valores negativos:** Las filas de medida negativas devuelven `ShapeError::NonNumericMeasure`.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "donut-expense-dept",
  "kind": "donut",
  "title": "Gasto operativo por departamento",
  "rect": { "x": 400, "y": 80, "width": 360, "height": 300 },
  "dimension": { "table": "Expenses", "columns": ["Department"] },
  "measures": [
    { "id": "opex", "label": "Gasto operativo" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Error `NonNumericMeasure (negative)` | Una categoría evaluó a un valor `< 0.0` | Filtre los ajustes negativos o cambie a [Gráfico de barras](../bar/) |
| Se muestra `EmptyReason::AllBlank` | Todos los valores son `0.0`, `BLANK` o no finitos | Verifique los filtros activos y confirme que existan valores positivos |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Gráfico circular](../pie/)
- [Mapa de árbol](../treemap/)
