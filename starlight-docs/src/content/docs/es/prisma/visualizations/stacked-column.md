---
title: Gráfico de columnas apiladas
description: Referencia del visual Gráfico de columnas apiladas (VisualKind::StackedColumn) en Prisma V1.0, cubriendo disposición vertical apilada, acumulación StackPosNeg, series de dos claves y límites.
sidebar:
  label: Gráfico de columnas apiladas
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::StackedColumn` |
| Nombre en formato | `stacked_column` |
| Categoría | Comparación |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Gráfico de columnas apiladas** compara totales por categoría y composición por series verticalmente sobre un eje Y anclado en cero. Los valores positivos y negativos se apilan de forma independiente por encima y por debajo de la línea base (`StackPosNeg`).

## Datos requeridos y campos admitidos

- **Dimensiones:** Acepta **1 o 2** columnas de agrupación (`Dimension` de 1 o 2 columnas):
  - 1 columna: agrupa por categoría en el eje X usando `"Series 1"`.
  - 2 columnas (`Dimension::tuple`): la primera columna define las categorías del eje X; la segunda define los segmentos apilados verticalmente.
- **Medidas:** Requiere **al menos 1** `MeasureRequest`. `shape_stacked` acumula valores numéricos finitos de la primera medida (`row.values.first()`).
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `!measures.is_empty()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Apilamiento separado de positivos y negativos (`StackPosNeg`):** Los valores `>= 0` se apilan hacia arriba desde `0.0` y los valores `< 0` hacia abajo desde `0.0`.
- **Escala vertical anclada en cero:** El eje Y utiliza `Scale::anchored_at_zero(min_v, max_v, plot.bottom(), plot.y)` con 4 marcas.
- **Formato regional:** Las marcas del eje Y y las claves numéricas de categoría usan `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`). Las claves en blanco se muestran como `—`.
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Cada segmento apilado indexa un `DatumIdentity` con `[cat, ser_name]` y `series_idx`.
- **`CrossFilter` (predeterminado):** Al hacer clic en un segmento, filtra los visuales destino de la página por `(categoría, serie)`; el gráfico nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Dibuja el subconjunto resaltado cuando es destino, o conserva las columnas apiladas completas cuando actúa como origen.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup`, admite `DrillHierarchy` / `DrillState` y participa en instantáneas `Bookmark`.

## Filtros, restricciones y límites

- **Valores en blanco y no finitos:** Se ignoran al acumular; si no hay valores numéricos finitos, se muestra `EmptyReason::AllBlank`.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "scol-rev-quarter-cat",
  "kind": "stacked_column",
  "title": "Ingresos trimestrales por categoría",
  "rect": { "x": 600, "y": 80, "width": 560, "height": 300 },
  "dimension": { "table": "Sales", "columns": ["Quarter", "Category"] },
  "measures": [
    { "id": "revenue", "label": "Ingresos" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| La columna se extiende por encima y por debajo de `0` | La categoría contiene series positivas y negativas | Comportamiento esperado de `StackPosNeg` |
| Solo aparece un color por columna | Solo se configuró 1 columna de agrupación | Pase una `Dimension::tuple` de 2 columnas para apilar varias series |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Gráfico de barras apiladas](../stacked-bar/)
- [Gráfico de barras](../bar/)
- [Combinado (doble eje)](../combo-dual-axis/)
