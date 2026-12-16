---
title: Minigráfico
description: Referencia del visual Minigráfico (VisualKind::Sparkline) en Prisma V1.0, cubriendo particionado en una sola consulta con dos columnas, SparklineSpec y límites V1 (12 columnas, 24 paneles, 2000 marcas).
sidebar:
  label: Minigráfico
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Sparkline` |
| Nombre en formato | `sparkline` |
| Categoría | Tendencia |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Minigráfico** dibuja líneas de tendencia compactas —un panel por cada valor de categoría— a partir de un único resultado de consulta agrupado, evitando consultas N+1. Cada panel conserva la `DatumIdentity` de su tupla `(panel, punto)` para que los clics resuelvan a las filas de origen exactas.

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **exactamente 2** columnas de agrupación (`Dimension::tuple` con `columns().len() == 2`), en orden estricto:
  1. **Columna de panel** (primera clave): divide el resultado en paneles individuales.
  2. **Columna de punto** (segunda clave): define las posiciones ordenadas en el eje horizontal de cada panel.
  - Pasar 1 columna o 3+ columnas devuelve un error de invariante (`"a sparkline groups by a panel column and a point column, in that order"`).
- **Medidas:** Requiere **exactamente 1** `MeasureRequest` (`measures.len() == 1`). Pasar 0 o 2+ medidas devuelve un error de invariante (`"a sparkline plots exactly one measure"`).
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `measures.len() == 1`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Especificación de presentación (`SparklineSpec`):**
  - `scale` (`SparklineScale`):
    - `Shared` (predeterminada): un dominio de valores compartido entre todos los paneles para comparar magnitudes directamente.
    - `PerPanel`: dominio Y independiente por panel para que cada tendencia llene su propio marco.
  - `order` (`SparklineOrder`): orden categórico `Ascending` (predeterminado) o `Descending`. Las claves `BLANK` quedan siempre al final en ambas direcciones.
- **Opciones de cuadrícula (`SparklineOptions`):**
  - `columns`: paneles por fila de cuadrícula (`1..=MAX_SPARKLINE_COLUMNS`, predeterminado `4`).
  - `gap`: separación lógica entre paneles (`DEFAULT_GAP = 8.0`).
- **Valores ausentes:** Los valores `BLANK` o no finitos crean huecos que cortan la línea en lugar de trazar cero. Un panel sin valores válidos conserva su marco y un nodo de accesibilidad.
- **Formato regional:** Los valores de accesibilidad usan `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Cada punto finito indexa un `DatumIdentity` con los `group_keys` originales de dos columnas (`[panel_key, point_key]`).
- **`CrossFilter` (predeterminado):** Al hacer clic en un punto, filtra los visuales destino de la página por la tupla `(panel, punto)`; el minigráfico nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Dibuja el subconjunto resaltado cuando es destino, o conserva todos sus paneles cuando actúa como origen.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup` y participa en instantáneas `Bookmark`. Admite cancelación cooperativa mediante `shape_sparklines_cancellable`.

## Filtros, restricciones y límites

Todos los límites V1 en `bi-visuals/src/sparkline.rs` se verifican antes de emitir primitivas; superar cualquier límite rechaza la escena completa con un `SparklineError` tipado sin truncar en silencio:

- **`MAX_SPARKLINE_COLUMNS = 12`:** Las columnas de la cuadrícula deben estar en `1..=12` (`SparklineError::InvalidColumns`).
- **`MAX_SPARKLINE_PANELS = 24`:** Máximo de paneles renderizados por visual (`SparklineError::TooManyPanels`).
- **`MAX_SPARKLINE_MARKS = 2000`:** Máximo de valores finitos trazados entre todos los paneles (`SparklineError::TooManyMarks`).
- **Mínimo de diseño:** El rectángulo del visual debe producir `panel_width` y `panel_height` positivos (`SparklineError::LayoutTooSmall`).
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "spk-region-month",
  "kind": "sparkline",
  "title": "Tendencia mensual por región",
  "rect": { "x": 24, "y": 80, "width": 640, "height": 280 },
  "dimension": { "table": "Sales", "columns": ["Region", "Month"] },
  "measures": [
    { "id": "revenue", "label": "Ingresos" }
  ],
  "sparkline": {
    "scale": "shared",
    "order": "ascending"
  }
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Error `TooManyPanels` (`> 24` paneles) | La primera columna de agrupación supera 24 categorías distintas bajo los filtros activos | Aplique un filtro Top-N o segmentador para limitar a `<= 24` paneles |
| Error `TooManyMarks` (`> 2000` marcas) | `paneles * puntos_por_panel` supera `2,000` valores finitos | Agregue la columna de punto a una granularidad mayor (por ejemplo, mes en lugar de día) |
| Falla `set_dimension` por número de columnas | Solo se indicó 1 columna | Proporcione una `Dimension::tuple([panel_col, point_col])` de 2 columnas |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Múltiplos pequeños](../small-multiples/)
- [Gráfico de líneas](../line/)
