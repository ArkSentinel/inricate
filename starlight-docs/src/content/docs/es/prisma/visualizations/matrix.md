---
title: Matriz
description: Referencia del visual Matriz (VisualKind::Matrix) en Prisma V1.0, cubriendo pivoteo con dos claves, totales generales no aditivos de Ravel, desbordamiento de columnas y límites.
sidebar:
  label: Matriz
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Matrix` |
| Nombre en formato | `matrix` |
| Categoría | Tabular |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Matriz** muestra una cuadrícula de tabulación cruzada con claves de categoría en las filas y múltiples medidas o una segunda dimensión de agrupación en los encabezados de columna. También admite totales generales no aditivos evaluados directamente por Ravel (`shape_matrix_with_total`) en lugar de sumar filas en la interfaz.

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **1 o 2** columnas de agrupación (`Dimension` de 1 o 2 columnas):
  - **1 columna:** Las filas representan categorías y las columnas corresponden a las medidas del visual (`measures`).
  - **2 columnas (`Dimension::tuple`):** La primera columna define los encabezados de fila y la segunda pivota como encabezados de columna. En modo de dos columnas, `shape_matrix` exige **exactamente 1 medida** (`measures.len() > 1` devuelve `ShapeError::UnsupportedShape`).
- **Medidas:** Requiere **al menos 1** `MeasureRequest` (exactamente 1 cuando se agrupa por 2 columnas).
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `!measures.is_empty()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Tamaño de columnas y desbordamiento (`shape_matrix`):** Reserva el `35 %` (`MATRIX_LABEL_SHARE = 0.35`) del ancho interior para etiquetas de fila y exige un ancho mínimo de columna de `MATRIX_COLUMN = 56.0` unidades lógicas. Si hay más columnas de las que caben, las excedentes se omiten y se contabilizan en un encabezado `+N more`.
- **Fila de total general (`shape_matrix_with_total`):** `Page::plan_visual_query` emite una consulta `grand_total` sin agrupar (`dimension = None`) para que las medidas no aditivas (como ratios o recuentos distintos) muestren el total exacto calculado por Ravel.
- **Formato regional:** Las celdas numéricas utilizan `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`). `BLANK` y los valores no finitos se muestran como `—`; los encabezados y etiquetas largas se truncan con puntos suspensivos Unicode (`…`).
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Cada celda poblada indexa un `DatumIdentity` con `[row_key]` (modo de una clave, con `series_idx` identificando la columna de medida) o `[row_key, col_key]` (modo de dos claves). Las celdas vacías no dibujan ni indexan nada.
- **`CrossFilter` (predeterminado):** Al hacer clic en una celda, filtra los visuales destino por la clave de fila o la tupla `(row_key, col_key)`; la matriz nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Muestra el subconjunto resaltado cuando es destino, o conserva su matriz base completa cuando actúa como origen.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup`, admite `DrillHierarchy` / `DrillState` y participa en instantáneas `Bookmark`.

## Filtros, restricciones y límites

- **Restricción de medida con dos claves:** Combinar una `Dimension` de 2 columnas con `measures().len() > 1` devuelve `ShapeError::UnsupportedShape("a matrix with a two-column grouping shows one measure per cell")`.
- **Recorte de filas y columnas:** Columnas más estrechas que `56.0` unidades activan `+N more`; las filas se recortan al espacio vertical disponible (`ROW_HEIGHT = 22.0`).
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "mtx-region-quarter",
  "kind": "matrix",
  "title": "Ventas por región y trimestre",
  "rect": { "x": 24, "y": 80, "width": 640, "height": 340 },
  "dimension": { "table": "Sales", "columns": ["Region", "Quarter"] },
  "measures": [
    { "id": "revenue", "label": "Ingresos" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Error `UnsupportedShape` con 2 columnas | Se añadieron varias medidas junto con una agrupación de 2 columnas | Conserve una sola medida para pivotar por 2 columnas, o use 1 columna de dimensión para múltiples medidas |
| El encabezado muestra `+N more` | El ancho del visual no admite todas las columnas con al menos `56.0` unidades cada una | Ensanche la matriz o filtre la segunda columna de dimensión |
| El total general difiere de la suma de las filas | La medida es no aditiva (por ejemplo, `DISTINCTCOUNT` o ratio) | Comportamiento esperado: `grand_total` lo calcula directamente Ravel |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Tabla](../table/)
- [Gráfico de barras](../bar/)
