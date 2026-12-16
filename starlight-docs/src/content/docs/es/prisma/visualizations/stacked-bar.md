---
title: Gráfico de barras apiladas
description: Referencia del visual Gráfico de barras apiladas (VisualKind::StackedBar) en Prisma V1.0, cubriendo disposición horizontal apilada, acumulación StackPosNeg, series de dos claves y límites.
sidebar:
  label: Gráfico de barras apiladas
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::StackedBar` |
| Nombre en formato | `stacked_bar` |
| Categoría | Comparación |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Gráfico de barras apiladas** compara tanto los totales por categoría como el desglose por series de forma horizontal sobre un eje de valores anclado en cero. Las contribuciones positivas y negativas se acumulan por separado para que los valores negativos nunca colapsen las barras positivas.

## Datos requeridos y campos admitidos

- **Dimensiones:** Acepta **1 o 2** columnas de agrupación (`Dimension` de 1 o 2 columnas):
  - 1 columna: agrupa por categoría usando una única serie implícita `"Series 1"`.
  - 2 columnas (`Dimension::tuple`): la primera columna define las bandas verticales de categoría; la segunda define los segmentos de serie apilados horizontalmente.
- **Medidas:** Requiere **al menos 1** `MeasureRequest`. `shape_stacked` acumula los valores numéricos finitos de la primera medida (`row.values.first()`).
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `!measures.is_empty()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Apilamiento separado de positivos y negativos (`StackPosNeg`):** Para cada categoría, los valores `>= 0` se apilan hacia la derecha desde `pos_base = 0.0`, mientras que los valores `< 0` se apilan hacia la izquierda desde `neg_base = 0.0`, evitando que las series negativas reduzcan o oculten las barras positivas.
- **Escala horizontal anclada en cero:** El eje X usa `Scale::anchored_at_zero(min_v, max_v, plot.x, plot.right())` sobre los extremos acumulados.
- **Formato regional:** Las marcas del eje X y las claves numéricas de categoría usan `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`). Las claves en blanco se muestran como `—`.
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Cada segmento apilado indexa un `DatumIdentity` con `[cat, ser_name]` y `series_idx`.
- **`CrossFilter` (predeterminado):** Al hacer clic en un segmento, filtra los visuales destino de la página por la tupla `(categoría, serie)`; el gráfico nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Dibuja el subconjunto resaltado cuando es destino, o conserva el gráfico apilado completo cuando actúa como origen.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup`, admite `DrillHierarchy` / `DrillState` y participa en instantáneas `Bookmark`.

## Filtros, restricciones y límites

- **Valores en blanco y no finitos:** Se ignoran al acumular; si no hay valores numéricos finitos, se muestra `EmptyReason::AllBlank`.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "sbar-rev-region-seg",
  "kind": "stacked_bar",
  "title": "Ingresos por región y segmento",
  "rect": { "x": 24, "y": 80, "width": 560, "height": 300 },
  "dimension": { "table": "Sales", "columns": ["Region", "Segment"] },
  "measures": [
    { "id": "revenue", "label": "Ingresos" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Una barra aparece a ambos lados de `0` | La categoría tiene valores positivos y negativos en sus series | Comportamiento esperado de `StackPosNeg` para preservar la visibilidad del total positivo |
| Solo se ve un color por barra | Solo hay 1 columna de agrupación asignada (`"Series 1"` por defecto) | Pase una `Dimension::tuple` de 2 columnas para apilar series |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Gráfico de columnas apiladas](../stacked-column/)
- [Gráfico de barras](../bar/)
