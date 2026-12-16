---
title: Combinado (doble eje)
description: Referencia del visual Combinado (doble eje) (VisualKind::ComboDualAxis) en Prisma V1.0, cubriendo DualLinearScale, barras + línea, formato y límites.
sidebar:
  label: Combinado (doble eje)
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::ComboDualAxis` |
| Nombre en formato | `combo_dual_axis` |
| Categoría | Comparación |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Combinado (doble eje)** superpone dos medidas con escalas o unidades distintas sobre el mismo eje de categorías: la medida principal se dibuja como barras frente a un eje Y izquierdo independiente, y la medida secundaria se dibuja como una línea con marcadores frente a un eje Y derecho independiente.

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **1** columna de agrupación (`Dimension` con `columns().len() == 1`). Las agrupaciones de dos columnas son rechazadas (`Visual::set_dimension` devuelve un error de invariante).
- **Medidas:** Requiere **al menos 1** `MeasureRequest` (se recomiendan 2 medidas):
  - 1.ª medida (`row.values.first()`): se dibuja como barras verticales (`Color::series(0)`) escaladas al eje Y izquierdo.
  - 2.ª medida (`row.values.get(1)`): se dibuja como línea con marcadores cuadrados de `6.0 x 6.0` (`Color::series(1)`) escalados al eje Y derecho. Si solo hay 1 medida, se dibujan únicamente las barras.
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `!measures.is_empty()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Escalas duales independientes (`DualLinearScale`):** Reserva `56.0` unidades lógicas en los márgenes izquierdo y derecho. Tanto `left` como `right` usan `Scale::anchored_at_zero`, con marcas izquierdas en `Color::series(0)` y marcas derechas en `Color::series(1)`.
- **Saltos por blancos:** Los valores secundarios faltantes o no finitos cortan el segmento de línea (`prev_line = None`) sin interpolar.
- **Formato regional:** Las marcas de ambos ejes Y y las claves numéricas de categoría usan `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Cada barra principal indexa un `DatumIdentity` con `[cat]` (`series_idx: 0`).
- **`CrossFilter` (predeterminado):** Al hacer clic en una barra, filtra los visuales destino de la página por esa categoría; el gráfico combinado nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Dibuja el subconjunto resaltado cuando es destino, o conserva el gráfico de doble eje completo cuando actúa como origen.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup`, admite `DrillHierarchy` / `DrillState` y participa en instantáneas `Bookmark`.

## Filtros, restricciones y límites

- **Dimensiones de dos columnas rechazadas:** Solo se admite agrupación por una única columna de categoría.
- **Estados vacíos:** Si tanto la medida principal como la secundaria son blancas o no finitas en todas las filas, se muestra `EmptyReason::AllBlank`.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0` (se recomienda un ancho holgado para ambos márgenes de `56.0` unidades).

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "cmb-rev-margin",
  "kind": "combo_dual_axis",
  "title": "Ingresos (barras) y margen % (línea)",
  "rect": { "x": 24, "y": 80, "width": 640, "height": 300 },
  "dimension": { "table": "Calendar", "columns": ["Month"] },
  "measures": [
    { "id": "revenue", "label": "Ingresos" },
    { "id": "margin_pct", "label": "Margen %" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| No aparece la línea secundaria | Solo se configuró 1 medida en el visual | Añada una segunda medida para la línea del eje Y derecho |
| Las marcas del eje no muestran `%` ni `$` | `Measure.format` es solo metadato descriptivo | Indique las unidades en el título del visual o en las etiquetas de las medidas |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Gráfico de barras](../bar/)
- [Gráfico de líneas](../line/)
