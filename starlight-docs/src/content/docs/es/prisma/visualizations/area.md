---
title: Gráfico de área
description: Referencia del visual Gráfico de área (VisualKind::Area) en Prisma V1.0, cubriendo relleno anclado en cero, preservación de huecos, formato, interacciones y límites.
sidebar:
  label: Gráfico de área
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Area` |
| Nombre en formato | `area` |
| Categoría | Tendencia |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Gráfico de área** destaca la magnitud acumulada a lo largo de una secuencia de categorías rellenando la región entre la línea de tendencia y la línea base cero. A diferencia del gráfico de líneas, su eje de valores siempre se ancla en cero para que el área rellena represente fielmente la magnitud.

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **1** columna de agrupación (`Dimension` con `columns().len() == 1`). Las agrupaciones de dos columnas son rechazadas (`Visual::set_dimension` devuelve un error de invariante).
- **Medidas:** Requiere **al menos 1** `MeasureRequest`. `shape_area` traza la primera medida (`row.values.first()`).
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `!measures.is_empty()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Eje de valores anclado en cero (`Scale::anchored_at_zero`):** Incluye siempre `0.0` para evitar distorsiones de magnitud. La línea base se dibuja después del relleno para mantener un borde nítido.
- **Franjas verticales de relleno (`fill_strips`):** Rellena la banda entre el segmento y la línea base mediante franjas verticales de una unidad lógica (hasta `1024` pasos por segmento), omitiendo franjas menores de `0.5` unidades.
- **Huecos por blancos y valores no finitos:** Cualquier `QueryValue::Blank` o valor no finito corta tanto la línea como el relleno (punto `None`) sin interpolar datos faltantes.
- **Formato regional:** Las marcas del eje Y utilizan `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Cada punto finito indexa una zona de clic de `10.0 x 10.0` (`DatumIdentity`) con los `group_keys` de la fila.
- **`CrossFilter` (predeterminado):** Al hacer clic en un punto, filtra los visuales destino de la página; el gráfico de área nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Dado que `Area` no dispone de renderizado de opacidad dual, cuando recibe un resaltado cruzado dibuja el subconjunto resaltado directamente; cuando actúa como origen conserva su gráfico base completo.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup`, admite `DrillHierarchy` / `DrillState` y participa en instantáneas `Bookmark`.

## Filtros, restricciones y límites

- **Medidas no numéricas:** Los valores de medida no numéricos y no blancos devuelven `ShapeError::NonNumericMeasure`.
- **Pasos de relleno por segmento:** Limitados al rango `1.0..=1024.0` en `fill_strips`.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "area-daily-volume",
  "kind": "area",
  "title": "Volumen diario",
  "rect": { "x": 24, "y": 380, "width": 560, "height": 260 },
  "dimension": { "table": "Orders", "columns": ["OrderMonth"] },
  "measures": [
    { "id": "order_volume", "label": "Volumen" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| La tendencia luce más plana que en un gráfico de líneas | El eje se ancla en `0` para representar la magnitud real del área | Use [Gráfico de líneas](../line/) si necesita inspeccionar variaciones sin anclaje en cero |
| Las capas analíticas fallan con `UnsupportedVisual` | Las superposiciones solo están implementadas para `Line` y `Scatter` | Cambie el tipo de visual a [Gráfico de líneas](../line/) para usar líneas de referencia o previsiones |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Gráfico de líneas](../line/)
- [Gráfico de columnas apiladas](../stacked-column/)
