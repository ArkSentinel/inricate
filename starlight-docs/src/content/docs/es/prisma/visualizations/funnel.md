---
title: Gráfico de embudo
description: Referencia del visual Gráfico de embudo (VisualKind::Funnel) en Prisma V1.0, cubriendo barras proporcionales centradas por etapa, formato, interacciones y límites.
sidebar:
  label: Gráfico de embudo
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Funnel` |
| Nombre en formato | `funnel` |
| Categoría | Parte-todo |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Gráfico de embudo** muestra etapas secuenciales de conversión o embudo como barras proporcionales centradas horizontalmente y escaladas respecto a la etapa mayor.

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **1** columna de agrupación (`Dimension` con `columns().len() == 1`) que representa las etapas del embudo. Las agrupaciones de dos columnas son rechazadas (`Visual::set_dimension` devuelve un error de invariante).
- **Medidas:** Requiere **al menos 1** `MeasureRequest`. `shape_gauge_or_funnel` evalúa la primera medida (`row.values.first()`).
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `!measures.is_empty()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Barras proporcionales centradas (`shape_gauge_or_funnel(..., is_gauge = false)`):**
  - Recoge las filas cuya primera medida es finita y `>= 0.0` (se omiten filas en blanco, negativas o no finitas).
  - Calcula `max_v = max(stage_values).max(1.0)` y dibuja cada barra de etapa centrada horizontalmente con ancho `((val / max_v) * plot.width).max(2.0)` y `Color::series(idx)`.
  - Las etiquetas de etapa se centran dentro de cada barra en `Color::WHITE` con tamaño `10.0`.
- **Formato regional:** Las claves numéricas de etapa usan `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Cada barra de etapa indexa un `DatumIdentity` con `FilterValue::Text(label)` y `series_idx: idx`.
- **`CrossFilter` (predeterminado):** Al hacer clic en una etapa, filtra los visuales destino de la página por esa etapa; el gráfico de embudo nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Dibuja el subconjunto resaltado cuando es destino, o conserva el embudo completo cuando actúa como origen.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup`, admite `DrillHierarchy` / `DrillState` y participa en instantáneas `Bookmark`.

## Filtros, restricciones y límites

- **Solo etapas no negativas:** Las filas con valores negativos, en blanco o no finitos se omiten; si no quedan etapas válidas, se muestra `EmptyReason::AllBlank`.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "fnl-sales-pipeline",
  "kind": "funnel",
  "title": "Embudo de conversión de ventas",
  "rect": { "x": 24, "y": 80, "width": 440, "height": 320 },
  "dimension": { "table": "Pipeline", "columns": ["Stage"] },
  "measures": [
    { "id": "lead_count", "label": "Prospectos" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Las etapas no aparecen ordenadas de mayor a menor | El resultado se ordenó alfabéticamente por etiqueta de etapa | Ordene la columna de etapa o añada un prefijo numérico |
| Se muestra `EmptyReason::AllBlank` | Todos los valores son negativos, `BLANK` o no finitos | Revise la fórmula de la medida y los filtros activos |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Indicador](../gauge/)
- [Gráfico de barras](../bar/)
