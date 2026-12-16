---
title: Tabla
description: Referencia del visual Tabla (VisualKind::Table) en Prisma V1.0, incluyendo disposición tabular multimedida, totales generales, formato, interacciones y límites.
sidebar:
  label: Tabla
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Table` |
| Nombre en formato | `table` |
| Categoría | Tabular |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Tabla** presenta un listado tabular fila por fila con una columna de agrupación a la izquierda y una o más columnas de medidas evaluadas a la derecha. Está diseñado para la consulta exacta de valores, la comparación de múltiples medidas entre categorías y el cálculo autoritativo de totales generales no aditivos directamente en Ravel.

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **1** columna de agrupación (`Dimension` con `columns().len() == 1`). Las agrupaciones de dos columnas son rechazadas (`Visual::set_dimension` devuelve un error de invariante).
- **Medidas:** Requiere **al menos 1** `MeasureRequest` (`measures().len() >= 1`). Varias medidas se muestran como columnas adicionales lado a lado.
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `!measures.is_empty()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual` (como máximo un filtro por `(tabla, columna)`).

## Configuración y formato

- **Disposición de columnas (`shape_table`):** Columnas de ancho uniforme (`(rect.width - PADDING) / (1 + measures.len())`) bajo una fila de encabezado separada por una línea horizontal (`ROW_HEIGHT = 22.0`).
- **Alineación:** Las claves de categoría y los valores de medida de tipo texto o booleano se alinean a la izquierda; los números finitos, los valores no finitos (`—`) y `BLANK` (`—`) se alinean a la derecha para facilitar la comparación vertical de dígitos.
- **Formato regional:** Las celdas numéricas utilizan `format_number(..., locale, NumberPolicy::Axis)` en `en-US`, `en-GB` y `es-ES` (hasta 4 decimales sin ceros finales, notación científica fuera de `1e-4..1e9`). Las etiquetas regionales desconocidas recurren a `en-US`.
- **Formato de booleanos y blancos:** Los booleanos se muestran como `TRUE` o `FALSE`; `BLANK` y los números no finitos se muestran como `—`.
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se analiza ni aplica como formato de moneda o porcentaje en `bi_domain::locale`. Los valores de texto literales como `"12%"` se conservan intactos.
- **Capas analíticas:** Intentar aplicar `VisualAnalyticsSpec` mediante `shape_with_analytics` devuelve `AnalyticsSceneError::UnsupportedVisual`.

## Interacciones

- **Detección de clics (hit-testing):** Cada fila visible indexa toda la banda horizontal (`DatumIdentity` con los `group_keys` de la fila), de modo que hacer clic en cualquier punto de la fila emite una `CrossSelection`.
- **`CrossFilter` (predeterminado):** Seleccionar una fila filtra los demás visuales destino en la página mediante `F_cross`; la propia tabla nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Dado que `Table` no utiliza atenuación de opacidad dual (`0.25`/`1.0`), cuando recibe un resaltado cruzado dibuja directamente el subconjunto resaltado; cuando actúa como origen, conserva su resultado base completo.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Consulta de total general (`VisualQueryPlan::grand_total`):** `Page::plan_visual_query` emite una consulta `grand_total` sin agrupar (`dimension = None`) junto con `base` para que Ravel calcule las medidas no aditivas (como `DISTINCTCOUNT` o ratios) en lugar de sumarlas en la interfaz.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` y `SlicerSyncGroup` de la página. Admite `DrillHierarchy` / `DrillState` (reemplazando la columna de agrupación activa y fijando `path_filters` de ancestros) y participa en instantáneas `Bookmark` (`page_filters`, `drill_states`, `hidden_visuals`).

## Filtros, restricciones y límites

- **Capacidad de filas:** `shape_table` dibuja únicamente las filas que caben dentro de `rect.height` (`((rect.height - top - PADDING) / ROW_HEIGHT).floor()`), deteniéndose en el marco del visual sin desbordar.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.
- **Estados vacíos:** Muestra `EmptyReason::NoData` si `result.rows()` está vacío, o `EmptyReason::Incomplete` si faltan medidas o dimensión.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "tbl-sales-category",
  "kind": "table",
  "title": "Ingresos y margen por categoría",
  "rect": { "x": 24, "y": 80, "width": 560, "height": 320 },
  "dimension": { "table": "Products", "columns": ["Category"] },
  "measures": [
    { "id": "total_revenue", "label": "Ingresos totales" },
    { "id": "gross_margin", "label": "Margen bruto" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Se rechaza una agrupación de dos columnas | `Table` solo acepta una columna de agrupación | Use [Matriz](../matrix/) para pivotar filas y columnas con dos claves |
| No se ven las filas inferiores | La altura del marco es menor que `ROW_HEIGHT * num_filas` | Aumente la altura del visual o filtre filas con un [Segmentador](../slicer/) |
| Falta el símbolo de moneda en los números | `Measure.format` es solo metadato descriptivo | Incluya la unidad en la etiqueta de la medida o en el título del visual |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Matriz](../matrix/)
- [Segmentador](../slicer/)
