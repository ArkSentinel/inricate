---
title: Indicador
description: Referencia del visual Indicador (VisualKind::Gauge) en Prisma V1.0, cubriendo barra de progreso acotada respecto al objetivo, comportamiento no categórico, formato y límites.
sidebar:
  label: Indicador
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Gauge` |
| Nombre en formato | `gauge` |
| Categoría | KPI |
| `is_categorical` | `false` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Indicador** compara una medida escalar real frente a una escala objetivo mediante un medidor de progreso acotado `[0, target]` con lectura numérica centrada. Al igual que [Tarjeta (KPI)](../kpi/), no agrupa por una dimensión de categoría.

## Datos requeridos y campos admitidos

- **Dimensiones:** No debe tener dimensión de agrupación (`dimension == None`). Asignar cualquier `Dimension` devuelve un error de invariante porque `is_categorical()` es `false`.
- **Medidas:** Requiere **al menos 1** `MeasureRequest` (usa hasta 2):
  - 1.ª medida (`row.values.first()`): valor actual (`val`).
  - 2.ª medida (`row.values.get(1)`, opcional): objetivo máximo (`target`, debe ser finito y `> 0.0`). Si se omite, no es finito o es `<= 0.0`, el objetivo toma por defecto `val.abs().max(100.0)`.
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `!measures.is_empty()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Disposición del medidor (`shape_gauge_or_funnel(..., is_gauge = true)`):** Dibuja una pista de fondo de ancho completo (`Color::GRID`, alto `20.0`) y una barra de progreso rellena (`Color::series(0)`) de ancho `(plot.width * (val / target).clamp(0.0, 1.0)).max(1.0)`, con el valor `val` formateado centrado encima a tamaño `16.0`.
- **Formato regional:** La lectura escalar utiliza `format_number(val, locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **Manejo de blancos y no finitos:** Si el valor de la medida principal es `BLANK` o no finito, se muestra `EmptyReason::AllBlank`.
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Indexa un `DatumIdentity` en la barra de progreso con `group_keys: vec![]` y `series_idx: 0`. Al no poseer claves de categoría, no impulsa filtrado cruzado por categorías hacia otros visuales.
- **`CrossFilter` (predeterminado):** Reacciona a filtros de página, segmentadores (`SlicerSyncGroup`) y filtros cruzados de visuales categóricos.
- **`CrossHighlight`:** Muestra el valor escalar y objetivo filtrado cuando es destino.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Drill-down y marcadores:** No admite `DrillHierarchy` (sin dimensión), pero respeta los filtros de página y `hidden_visuals` de un `Bookmark`.

## Filtros, restricciones y límites

- **Sin dimensión de agrupación:** Rechaza `set_dimension(Some(...))`.
- **Acotación de la proporción:** La proporción `(val / target)` se acota a `[0.0, 1.0]`; los valores que superan `target` llenan el 100 % de la barra mostrando el `val` numérico real.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "gauge-quota-attainment",
  "kind": "gauge",
  "title": "Cumplimiento de cuota trimestral",
  "rect": { "x": 280, "y": 24, "width": 260, "height": 140 },
  "dimension": null,
  "measures": [
    { "id": "ytd_sales", "label": "Ventas acumuladas" },
    { "id": "sales_quota", "label": "Objetivo de cuota" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Falla al asignar una dimensión | `Gauge` no es categórico (`is_categorical() == false`) | Elimine la dimensión de agrupación o use [Gráfico de barras](../bar/) |
| El progreso usa una escala por defecto de `100` | No se indicó una 2.ª medida (o su valor fue `<= 0`) | Añada una medida objetivo positiva como segundo elemento en `measures` |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Tarjeta (KPI)](../kpi/)
- [Gráfico de embudo](../funnel/)
