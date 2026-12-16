---
title: Gráfico de dispersión
description: Referencia del visual Gráfico de dispersión (VisualKind::Scatter) en Prisma V1.0, cubriendo asignación XY de dos medidas, reducción LTTB, capas analíticas y CrossHighlight.
sidebar:
  label: Gráfico de dispersión
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Scatter` |
| Nombre en formato | `scatter` |
| Categoría | Correlación |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | Admitidas (`ConstantLine`, `MeasureLine`, `ErrorBars`, `Forecast`, `Anomaly`) |

## Propósito

El visual **Gráfico de dispersión** representa un punto por categoría sobre un plano cartesiano compartido utilizando dos medidas numéricas (primera medida en X, segunda medida en Y). Permite analizar correlaciones, agrupamientos y valores atípicos entre categorías.

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **1** columna de agrupación (`Dimension` con `columns().len() == 1`). Las agrupaciones de dos columnas son rechazadas (`Visual::set_dimension` devuelve un error de invariante).
- **Medidas:** Requiere **exactamente 2** entradas `MeasureRequest` (`measures.len() == 2`):
  - 1.ª medida: eje horizontal X.
  - 2.ª medida: eje vertical Y.
  - Pasar 1 o 3+ medidas es rechazado por `Visual::set_measures` (`"a scatter plot needs exactly two measures, one per axis"`).
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `measures.len() == 2`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Escala de ejes y líneas de cero (`shape_scatter`):** Ambos ejes usan `Scale::new(min, max, ...)` sobre pares finitos `(x, y)`. Cuando `0.0` está dentro del rango X o Y, se dibuja una línea de referencia de cero más oscura (`Color::TEXT`) para destacar los cuadrantes.
- **Pares en blanco y no finitos:** Cualquier fila donde X o Y sea `QueryValue::Blank`, no numérico o no finito se omite para no trazar observaciones inventadas.
- **Marcadores de puntos:** Se dibujan como cuadrados de `4.0 x 4.0` (`MARKER_SIZE`) con cajas de clic de `10.0 x 10.0` (`MARKER_HIT`). Los puntos no muestran etiquetas individuales para evitar colisiones.
- **Formato regional:** Las marcas de los ejes X e Y utilizan `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas (`VisualAnalyticsSpec`, versión de esquema `1`):** Admitidas mediante `shape_with_analytics`:
  - `series_from_visual` asigna la 1.ª medida a `x`, la 2.ª medida a `value` (Y) y establece siempre `AnalyticsAxis::Numeric`.
  - Admite `ConstantLine`, `MeasureLine` (`MeasureRef` de la misma época), `ErrorBars` (`lower <= value <= upper`), `Forecast` (`ols-v1`, horizonte `1..=12`, requiere `>= 3` pares finitos con `x` único) y `Anomaly` (`modified-z-v1`, umbral `> 0.0`, predeterminado `3.5`, requiere `>= 5` pares finitos con `x` único).
  - Nota: En la interfaz de escritorio macOS, `Forecast` y `Anomaly` permanecen ocultos en el Inspector hasta el cierre de la puerta de integración C48 (si un documento guardado los incluye, el Inspector muestra el aviso `analytics.hidden_overlay`).

## Interacciones

- **Detección de clics (hit-testing):** Cada punto indexa una caja de `10.0 x 10.0` (`DatumIdentity`) con los `group_keys` de la categoría.
- **`CrossFilter` (predeterminado):** Al hacer clic en un punto, filtra los visuales destino de la página por esa categoría; el gráfico de dispersión nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Compatible con renderizado de opacidad dual (`shape_dimmed_marks`): los puntos no resaltados se atenúan a `0.25` de opacidad (`alpha = 64`), mientras que los resaltados se dibujan a `1.0` (`alpha = 255`).
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup`, admite `DrillHierarchy` / `DrillState` y participa en instantáneas `Bookmark`.

## Filtros, restricciones y límites

- **Reducción de alta densidad (`REDUCTION_THRESHOLD = 10_000`):** Cuando los pares finitos superan `10,000`, `shape_scatter` aplica `reduce_lttb` (Largest-Triangle-Three-Buckets) a `10,000` marcas en pantalla. Los cálculos estadísticos y las exportaciones operan siempre sobre el 100 % de los datos.
- **Valores X duplicados en analítica:** `Forecast` y `Anomaly` exigen coordenadas `x` estrictamente únicas (error `DuplicateAxisValue` si dos filas comparten el mismo valor X).
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "sct-cost-revenue",
  "kind": "scatter",
  "title": "Coste frente a ingresos por producto",
  "rect": { "x": 640, "y": 80, "width": 600, "height": 340 },
  "dimension": { "table": "Products", "columns": ["ProductName"] },
  "measures": [
    { "id": "total_cost", "label": "Coste total" },
    { "id": "total_revenue", "label": "Ingresos totales" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `set_measures` falla por recuento de medidas | Se indicaron menos o más de 2 medidas | Proporcione exactamente 2 medidas (1.ª = eje X, 2.ª = eje Y) |
| Error `DuplicateAxisValue` al activar Previsión/Anomalías | Dos categorías tienen exactamente el mismo valor en la medida X | Use una medida X con valores únicos o desactive los ajustes OLS |
| El gráfico muestra `AllBlank` aunque hay filas | Una de las dos medidas es `BLANK` en todas las filas | Asegúrese de que ambas medidas X e Y evalúen a números finitos en categorías coincidentes |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Gráfico de líneas](../line/)
- [Diagrama de caja](../boxplot/)
