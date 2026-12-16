---
title: Histograma
description: Referencia del visual Histograma (VisualKind::Histogram) en Prisma V1.0, cubriendo intervalos de Freedman-Diaconis y Sturges, cálculo sobre el 100 % de los datos, formato y límites.
sidebar:
  label: Histograma
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Histogram` |
| Nombre en formato | `histogram` |
| Categoría | Distribución |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Histograma** resume la distribución empírica de frecuencias de una medida entre filas agrupadas particionando todos los valores finitos en intervalos contiguos. Calcula los anchos de intervalo de manera determinista y sin muestreo, operando sobre el 100 % de los datos devueltos.

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **1** columna de agrupación (`Dimension` con `columns().len() == 1`) que define las observaciones sobre las cuales se evalúa la medida. Las agrupaciones de dos columnas son rechazadas.
- **Medidas:** Requiere **al menos 1** `MeasureRequest`. `shape_histogram` extrae valores numéricos finitos de la primera medida (`row.values.first()`).
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `!measures.is_empty()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Algoritmo de intervalos (`compute_histogram_bins` en `inricate_statistical`):**
  1. Se ignoran los valores no finitos y en blanco; los restantes se ordenan mediante `f64::total_cmp`.
  2. Si todos los valores son idénticos (`max - min < f64::EPSILON`), se genera un único intervalo `[min - 0.5, max + 0.5]`.
  3. Calcula `IQR = Q3 - Q1` usando cuantiles R-7 (`quantile_r7`).
  4. Cuando `IQR > 0`, aplica la regla de **Freedman-Diaconis**: ancho `2 * IQR * n^(-1/3)`, limitado a `1..=64` intervalos.
  5. Cuando `IQR == 0` (o el ancho no es positivo/finito), recurre a la regla de **Sturges**: `ceil(log2(n) + 1)`, limitado a `1..=64` intervalos.
- **Eje de valores:** El eje de frecuencias se ancla en cero (`Scale::anchored_at_zero(0.0, max_count, ...)`).
- **Formato regional:** Las marcas de frecuencia usan `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Cada barra de intervalo indexa un `DatumIdentity` cuyo `group_keys` contiene `FilterValue::Number(bin.start)`.
- **`CrossFilter` (predeterminado):** Recibe filtros de página, segmentadores y filtros cruzados de otros visuales; hacer clic en una barra emite una selección con `bin.start`.
- **`CrossHighlight`:** Dibuja el subconjunto resaltado cuando es destino, o conserva la distribución base completa cuando actúa como origen.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup`, admite `DrillHierarchy` / `DrillState` y participa en instantáneas `Bookmark`.

## Filtros, restricciones y límites

- **Número máximo de intervalos:** Limitado a `64` intervalos.
- **Sin muestreo:** Todo el cálculo estadístico opera sobre el 100 % de los valores finitos del resultado de consulta.
- **Estados vacíos:** Muestra `EmptyReason::NoData` si no hay filas y `EmptyReason::AllBlank` si no existen valores numéricos finitos.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "hist-order-value",
  "kind": "histogram",
  "title": "Distribución del importe de pedido",
  "rect": { "x": 24, "y": 80, "width": 520, "height": 280 },
  "dimension": { "table": "Orders", "columns": ["OrderId"] },
  "measures": [
    { "id": "order_total", "label": "Importe total" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Solo se dibuja 1 intervalo | Todos los valores finitos de la medida son idénticos | Comportamiento esperado (respaldo de un intervalo `[min - 0.5, max + 0.5]`) |
| Menos intervalos de los esperados con muchos empates | `Q1 == Q3` (`IQR == 0`) activa el respaldo de Sturges `ceil(log2(n) + 1)` | Comportamiento esperado para evitar anchos cero en Freedman-Diaconis |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Diagrama de caja](../boxplot/)
- [Gráfico de barras](../bar/)
