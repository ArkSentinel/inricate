---
title: Gráfico de líneas
description: Referencia del visual Gráfico de líneas (VisualKind::Line) en Prisma V1.0, incluyendo escala de tendencia, saltos por blancos, reducción M4, capas analíticas y CrossHighlight.
sidebar:
  label: Gráfico de líneas
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Line` |
| Nombre en formato | `line` |
| Categoría | Tendencia |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | Admitidas (`ConstantLine`, `MeasureLine`, `ErrorBars`, `Forecast`, `Anomaly`) |

## Propósito

El visual **Gráfico de líneas** traza una medida como puntos conectados sobre un eje categórico o numérico ordenado para resaltar tendencias y tasas de cambio. A diferencia de los gráficos de barras y de área, su eje de valores **no** está anclado en cero para que las variaciones relativas sean claramente legibles.

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **1** columna de agrupación (`Dimension` con `columns().len() == 1`). Las agrupaciones de dos columnas son rechazadas (`Visual::set_dimension` devuelve un error de invariante).
- **Medidas:** Requiere **al menos 1** `MeasureRequest`. `shape_line` traza la primera medida (`row.values.first()`).
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `!measures.is_empty()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Escala de valores (`Scale::new`):** Ajustada al rango observado `[min, max]` en lugar de forzar el `0`.
- **Saltos por blancos y valores no finitos:** `QueryValue::Blank` o los valores no finitos interrumpen el segmento (`previous = None`) en lugar de interpolar observaciones inexistentes. Cada punto finito dibuja un marcador cuadrado de `4.0 x 4.0` con una zona de clic de `10.0 x 10.0` (`MARKER_HIT`).
- **Formato regional:** Las marcas del eje Y usan `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas (`VisualAnalyticsSpec`, versión de esquema `1`):** Admitidas mediante `shape_with_analytics`:
  - `ConstantLine`: Línea horizontal en un valor `f64` finito.
  - `MeasureLine`: Línea horizontal a partir de un `MeasureRef` resuelto en la misma `epoch` de instantánea que la serie (si la época difiere devuelve `AnalyticsError::StaleMeasureRef`; si no está resuelto devuelve `MissingMeasureRef`).
  - `ErrorBars`: Barras de error verticales donde `lower <= value <= upper` (desde límites de fila o `error_bar_interval >= 0.0`).
  - `Forecast` (`ols-v1`): Ajuste por mínimos cuadrados ordinarios de `y` sobre `x` con `horizon` entero en `1..=12` (`MAX_FORECAST_HORIZON`). Requiere una columna de agrupación numérica continua (`AnalyticsAxis::Numeric`), al menos `3` pares finitos y valores `x` únicos; los ejes categóricos o de texto se rechazan (`DiscontinuousAxis`). En V1 no se dibuja intervalo de confianza.
  - `Anomaly` (`modified-z-v1`): Puntuación z modificada de los residuos OLS (`abs(residual - median(residual)) / (1.4826 * MAD) >= threshold`, predeterminado `3.5`). Requiere `AnalyticsAxis::Numeric`, al menos `5` pares finitos y valores `x` únicos; una MAD igual a cero emite el diagnóstico `ZeroDispersion`.
  - Nota: En la interfaz de escritorio macOS, `Forecast` y `Anomaly` permanecen ocultos en el panel Inspector hasta el cierre de la puerta de integración C48 (si un documento guardado los contiene, el Inspector muestra el aviso `analytics.hidden_overlay`).

## Interacciones

- **Detección de clics (hit-testing):** Cada punto indexa una caja de clic de `10.0 x 10.0` (`DatumIdentity`) con los `group_keys` de la fila.
- **`CrossFilter` (predeterminado):** Al hacer clic en un punto, filtra los visuales destino de la página; el propio gráfico de líneas nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Compatible con renderizado de opacidad dual (`shape_dimmed_marks`): los marcadores y segmentos no resaltados se atenúan a `0.25` de opacidad (`alpha = 64`), mientras que los marcadores resaltados y los segmentos cuyos dos extremos están resaltados se dibujan a `1.0` (`alpha = 255`).
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup`, admite `DrillHierarchy` / `DrillState` y participa en instantáneas `Bookmark`.

## Filtros, restricciones y límites

- **Reducción de alta densidad (`REDUCTION_THRESHOLD = 10_000`):** Cuando `result.rows().len() > 10_000`, `shape_line` aplica `reduce_m4` por columna física de píxeles dentro de cada tramo finito contiguo (preservando huecos por blancos) exclusivamente sobre las marcas en pantalla. Los cálculos estadísticos y las exportaciones usan siempre el 100 % de los datos.
- **Analítica todo o nada:** Si alguna capa analítica habilitada falla la validación o los prerrequisitos, `compute_with_diagnostics` devuelve un `AnalyticsError` sin marcas parciales.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "line-monthly-rev",
  "kind": "line",
  "title": "Tendencia de ingresos",
  "rect": { "x": 24, "y": 80, "width": 600, "height": 280 },
  "dimension": { "table": "Calendar", "columns": ["PeriodIndex"] },
  "measures": [
    { "id": "revenue", "label": "Ingresos" }
  ],
  "analytics": {
    "schema_version": 1,
    "constant_line": 50000.0,
    "forecast": { "horizon": 3 }
  }
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Previsión o Anomalías fallan con `DiscontinuousAxis` | La columna de agrupación contiene texto o fechas como texto en lugar de números finitos | Use una columna de índice/periodo numérica para capas basadas en OLS |
| Error `StaleMeasureRef` en `MeasureLine` | La `epoch` de `MeasureRef` no coincide con la época de la consulta actual | Vuelva a resolver el `MeasureRef` frente a la instantánea activa |
| La línea se corta en segmentos separados | Existen filas intermedias con `BLANK` o valores no finitos | Comportamiento esperado (no se interpolan huecos); filtre o gestione blancos en DAX si requiere continuidad |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Gráfico de área](../area/)
- [Gráfico de dispersión](../scatter/)
- [Minigráfico](../sparkline/)
