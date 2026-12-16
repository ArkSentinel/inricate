---
title: Gráfico de cascada
description: Referencia del visual Gráfico de cascada (VisualKind::Waterfall) en Prisma V1.0, cubriendo intervalos acumulados, barra Total anclada en cero, formato y límites.
sidebar:
  label: Gráfico de cascada
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Waterfall` |
| Nombre en formato | `waterfall` |
| Categoría | Comparación |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Gráfico de cascada** ilustra cómo se acumulan contribuciones positivas y negativas secuenciales desde cero hasta un total final. Cada categoría se dibuja como una barra flotante en el intervalo `[prev_sum, prev_sum + delta]`, seguida de una barra final `"Total"` anclada en `0.0`.

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **1** columna de agrupación (`Dimension` con `columns().len() == 1`) que define la secuencia ordenada de pasos. Las agrupaciones de dos columnas son rechazadas.
- **Medidas:** Requiere **al menos 1** `MeasureRequest`. `shape_waterfall` utiliza la primera medida (`row.values.first()`) como el `delta` de cada paso.
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `!measures.is_empty()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Disposición acumulada (`compute_waterfall` y `shape_waterfall`):**
  - Los deltas positivos (`delta >= 0.0`) usan `Color::series(2)`; los negativos usan `Color::series(1)`; la barra final `"Total"` (`start = 0.0`, `end = running_sum`) usa `Color::series(0)`.
  - Líneas conectoras horizontales (`Color::GRID`) enlazan el nivel acumulado final (`y1`) de cada barra con la barra siguiente.
  - El eje Y se ancla en cero (`Scale::anchored_at_zero(min_v, max_v, ...)`), abarcando todos los extremos acumulados intermedios.
- **Valores en blanco y no finitos:** Las filas cuya medida es `BLANK` o no finita se excluyen antes de acumular (`compute_waterfall`); si no quedan elementos finitos, se muestra `EmptyReason::AllBlank`.
- **Formato regional:** Las marcas del eje Y y las claves numéricas de categoría usan `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Cada barra (incluida la barra `"Total"`) indexa un `DatumIdentity` con `FilterValue::Text(bar.label)`.
- **`CrossFilter` (predeterminado):** Al hacer clic en una barra de variación, filtra los visuales destino de la página; el gráfico de cascada nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Dibuja el subconjunto resaltado cuando es destino, o conserva el gráfico acumulado completo cuando actúa como origen.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup`, admite `DrillHierarchy` / `DrillState` y participa en instantáneas `Bookmark`.

## Filtros, restricciones y límites

- **Etiqueta de la barra total:** La barra de resumen final utiliza siempre `"Total"` como etiqueta en `compute_waterfall`.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "wf-ebitda-bridge",
  "kind": "waterfall",
  "title": "Puente de beneficio por trimestre",
  "rect": { "x": 24, "y": 80, "width": 600, "height": 300 },
  "dimension": { "table": "Finance", "columns": ["BridgeStep"] },
  "measures": [
    { "id": "net_variance", "label": "Variación" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Los pasos aparecen en orden alfabético en vez de secuencial | La columna de agrupación se ordena lexicográficamente | Añada un prefijo numérico a los pasos o use una columna ordenada |
| Se muestra `EmptyReason::AllBlank` | Todas las filas devolvieron `BLANK` o valores no finitos para la medida | Revise la fórmula de la medida y los filtros activos |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Gráfico de barras](../bar/)
- [Gráfico de columnas apiladas](../stacked-column/)
