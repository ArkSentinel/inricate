---
title: Múltiplos pequeños
description: Referencia del visual Múltiplos pequeños (VisualKind::SmallMultiples) en Prisma V1.0, cubriendo cuadrícula de paneles, escalas compartidas o por panel y límites V1 (12 columnas, 24 paneles, 2000 marcas).
sidebar:
  label: Múltiplos pequeños
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::SmallMultiples` |
| Nombre en formato | `small_multiples` |
| Categoría | Tendencia |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Múltiplos pequeños** organiza una cuadrícula de paneles de tendencia comparables dentro del rectángulo del visual —un panel por categoría de la primera columna de agrupación— a partir de una única consulta agrupada (`shape_sparklines`). Permite comparar tendencias lado a lado sin consultas N+1.

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **exactamente 2** columnas de agrupación (`Dimension::tuple` con `columns().len() == 2`):
  1. **Columna de panel** (primera clave): particiona la cuadrícula en paneles.
  2. **Columna de punto** (segunda clave): define las posiciones ordenadas dentro de cada panel.
- **Medidas:** Requiere **exactamente 1** `MeasureRequest` (`measures.len() == 1`).
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `measures.len() == 1`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Especificación de presentación (`SparklineSpec`):**
  - `scale`: `SparklineScale::Shared` (predeterminada, alturas comparables entre todos los paneles) o `SparklineScale::PerPanel` (cada panel escala a sus extremos locales).
  - `order`: `SparklineOrder::Ascending` (predeterminado) o `SparklineOrder::Descending`, con claves `BLANK` siempre al final.
- **Disposición de cuadrícula (`SparklineOptions`):** `columns` configurable (`1..=12`, predeterminado `4`) y `gap` (`8.0` por defecto).
- **Huecos por blancos:** Los valores `BLANK` y no finitos cortan la línea del panel en lugar de trazar `0`.
- **Formato regional:** Los nodos de accesibilidad de cada panel formatean valores con `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Cada punto de cada panel indexa un `DatumIdentity` con `[panel_key, point_key]`.
- **`CrossFilter` (predeterminado):** Al hacer clic en un punto, filtra los visuales destino de la página por `(panel, punto)`; el visual nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Dibuja el subconjunto resaltado cuando es destino, o conserva toda la cuadrícula cuando actúa como origen.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup` y participa en instantáneas `Bookmark`.

## Filtros, restricciones y límites

Todos los límites V1 de `bi-visuals/src/sparkline.rs` aplican de forma idéntica a `SmallMultiples`:

- **`MAX_SPARKLINE_COLUMNS = 12`:** Columnas de cuadrícula válidas `1..=12` (`SparklineError::InvalidColumns`).
- **`MAX_SPARKLINE_PANELS = 24`:** Máximo de paneles por visual (`SparklineError::TooManyPanels`).
- **`MAX_SPARKLINE_MARKS = 2000`:** Máximo de puntos finitos trazados en total (`SparklineError::TooManyMarks`).
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`; el rectángulo debe permitir dimensiones de panel positivas (`SparklineError::LayoutTooSmall`).

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "sm-category-quarter",
  "kind": "small_multiples",
  "title": "Tendencias por categoría y trimestre",
  "rect": { "x": 24, "y": 80, "width": 720, "height": 420 },
  "dimension": { "table": "Sales", "columns": ["Category", "Quarter"] },
  "measures": [
    { "id": "units_sold", "label": "Unidades vendidas" }
  ],
  "sparkline": {
    "scale": "per_panel",
    "order": "ascending"
  }
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Error `TooManyPanels` | La columna de panel produce `> 24` categorías distintas | Filtre la columna de panel con un filtro de página o un [Segmentador](../slicer/) |
| Error `LayoutTooSmall` | El ancho o alto del visual no permite acomodar la cuadrícula con `gap` | Amplíe el rectángulo del visual o ajuste `columns` |
| Las tendencias de valores bajos se ven planas | `SparklineScale::Shared` está activo junto a una categoría mucho mayor | Cambie `scale` a `PerPanel` para inspeccionar la forma de cada categoría |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Minigráfico](../sparkline/)
- [Gráfico de líneas](../line/)
