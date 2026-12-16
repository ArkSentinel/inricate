---
title: Tarjeta (KPI)
description: Referencia del visual Tarjeta / KPI (VisualKind::KpiCard) en Prisma V1.0, incluyendo visualización de cifra principal, manejo de BLANK, formato regional y límites.
sidebar:
  label: Tarjeta (KPI)
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::KpiCard` |
| Nombre en formato | `kpi` |
| Categoría | KPI |
| `is_categorical` | `false` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Tarjeta (KPI)** muestra un único número titular sin agrupar centrado en una tarjeta, junto con un título opcional y la etiqueta de la medida. Ofrece un resumen ejecutivo inmediato de una medida escalar sin abreviar magnitudes ni convertir valores ausentes en `0`.

## Datos requeridos y campos admitidos

- **Dimensiones:** No debe tener dimensión de agrupación (`dimension == None`). Asignar cualquier `Dimension` devuelve un error de invariante (`"a KPI card must not group by a dimension"`).
- **Medidas:** Requiere **al menos 1** `MeasureRequest` (`measures().len() >= 1`). `shape_kpi` lee el primer valor de medida de la primera fila (`result.rows().first().and_then(|row| row.values.first())`) y muestra la etiqueta de la primera medida en la parte inferior.
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `!measures.is_empty()` (`is_categorical()` es `false`).
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Renderizado titular (`shape_kpi`):** Dibuja el título opcional arriba a la izquierda, la cifra principal centrada con tamaño `KPI_SIZE = 34.0` unidades lógicas y la etiqueta de la medida centrada cerca del borde inferior.
- **Formato regional:** Los números finitos se formatean con `format_number(n, locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`). Los números dentro de `1e-4..1e9` conservan todos sus dígitos enteros con separadores regionales de miles y hasta 4 decimales sin ceros finales; fuera de ese rango cambian a notación científica.
- **Comportamiento con BLANK y no finitos:** `QueryValue::Blank`, `None` (resultado vacío) o números no finitos se muestran como un guion largo (`—`), **nunca** `0`, diferenciando la ausencia de datos de un cero medido.
- **Valores de texto y booleanos:** `QueryValue::Text` se muestra literalmente; `QueryValue::Boolean` se muestra como `TRUE` o `FALSE`.
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Emisión de selecciones:** Dado que `KpiCard` no es categórico (`is_categorical() == false`) y no indexa `DatumIdentity` por categoría en `shape_kpi`, no emite eventos `CrossSelection`.
- **Recepción de `CrossFilter` (predeterminado):** Reacciona a filtros de página, segmentadores (`SlicerSyncGroup`) y filtros cruzados de visuales categóricos de la misma página.
- **Recepción de `CrossHighlight`:** Muestra el resultado escalar filtrado o resaltado cuando es destino de un origen `CrossHighlight`.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Drill-down y marcadores:** No admite `DrillHierarchy` (sin dimensión), pero respeta los filtros de página y la visibilidad `hidden_visuals` de un `Bookmark`.

## Filtros, restricciones y límites

- **Sin dimensión de agrupación:** Rechaza `set_dimension(Some(...))`.
- **Sin abreviación de magnitud:** No abrevia valores con sufijos `K`/`M`/`B`; mantiene la magnitud exacta (usando notación científica solo en `>= 1e9` o `< 1e-4` según `NumberPolicy::Axis`).
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "kpi-net-revenue",
  "kind": "kpi",
  "title": "Ingresos netos",
  "rect": { "x": 24, "y": 24, "width": 240, "height": 120 },
  "dimension": null,
  "measures": [
    { "id": "net_revenue", "label": "Ingresos netos (USD)" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| La tarjeta muestra `—` en lugar de un número | Los filtros activos no devuelven filas o la medida evalúa a `BLANK` / no finito | Revise los filtros de página/segmentador o envuelva la medida DAX con `COALESCE(..., 0)` si desea mostrar cero |
| Falla al asignar una columna | `KpiCard` no admite dimensión de agrupación | Use [Tabla](../table/), [Gráfico de barras](../bar/) o [Matriz](../matrix/) para valores agrupados |
| No aparece el símbolo de moneda | `Measure.format` se guarda como texto y no se evalúa | Indique la moneda o unidad en el título o en la etiqueta de la medida |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Indicador](../gauge/)
- [Tabla](../table/)
