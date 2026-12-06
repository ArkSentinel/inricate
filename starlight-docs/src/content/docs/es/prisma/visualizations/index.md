---
title: Referencia de Visualizaciones
description: Catálogo completo y referencia técnica de las 27 variantes de VisualKind en Prisma V1.0, incluyendo requisitos de campos, formato, interacciones, analítica y límites.
sidebar:
  label: Descripción general
---

Prisma V1.0 ofrece 27 tipos de visuales declarativos definidos por `VisualKind` en `Applications/Prisma/crates/bi-domain/src/visual.rs`. Cada visual separa su especificación declarativa (`Visual`) de la construcción pura de escena (`bi-visuals` y `graphics-scene`) y del renderizado en pantalla o exportación (`bi-render`). Al ser la construcción de escena pura y determinista, especificaciones y resultados de consulta idénticos producen escenas idénticas en pantalla y en exportaciones PDF, PNG o vectoriales.

## Arquitectura y flujo de renderizado

```mermaid
flowchart LR
    Spec["Visual (bi-domain)"] --> Plan["Page::plan_visual_query"]
    Plan --> Engine["Evaluación de consulta Ravel"]
    Engine --> Shaper["bi-visuals + graphics-scene"]
    Spec --> Shaper
    Shaper --> Scene["Escena determinista (unidades lógicas)"]
    Scene --> Render["bi-render (Pantalla / PDF / PNG)"]
```

- **Coordenadas lógicas del lienzo:** Cada página de informe tiene dimensiones lógicas fijas de `1280.0 x 800.0` unidades (`PAGE_WIDTH = 1280.0`, `PAGE_HEIGHT = 800.0`).
- **Restricciones de tamaño y ajuste:** Los visuales no pueden redimensionarse por debajo de `MIN_VISUAL_SIZE = 40.0` unidades lógicas. Al mover o redimensionar, los bordes y centros se ajustan a la página o a visuales vecinos dentro de `SNAP_DISTANCE = 6.0` o a la cuadrícula `GRID_STEP = 8.0`.
- **Títulos:** Un título vacío o compuesto solo por espacios no dibuja título; cualquier título no vacío debe cumplir `validate_name` (sin caracteres de control como saltos de línea).

## Catálogo maestro de tipos de visual

| # | Visual | Nombre en formato | Variante | Categoría | `is_categorical` | `is_queryable` | `is_static` | Dimensiones | Medidas |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [Tabla](./table/) | `table` | `Table` | Tabular | Sí | Sí | No | 1 columna | 1+ |
| 2 | [Tarjeta (KPI)](./kpi/) | `kpi` | `KpiCard` | KPI | No | Sí | No | 0 | 1+ (se muestra la primera) |
| 3 | [Gráfico de barras](./bar/) | `bar` | `Bar` | Comparación | Sí | Sí | No | 1 o 2 columnas | 1+ (se traza la primera) |
| 4 | [Gráfico de líneas](./line/) | `line` | `Line` | Tendencia | Sí | Sí | No | 1 columna | 1+ (se traza la primera) |
| 5 | [Gráfico de área](./area/) | `area` | `Area` | Tendencia | Sí | Sí | No | 1 columna | 1+ (se traza la primera) |
| 6 | [Matriz](./matrix/) | `matrix` | `Matrix` | Tabular | Sí | Sí | No | 1 o 2 columnas | 1+ (1 si hay 2 col.) |
| 7 | [Gráfico de dispersión](./scatter/) | `scatter` | `Scatter` | Correlación | Sí | Sí | No | 1 columna | Exactamente 2 |
| 8 | [Segmentador](./slicer/) | `slicer` | `Slicer` | Control de filtro | Sí | No | No | 1 columna | 0 |
| 9 | [Histograma](./histogram/) | `histogram` | `Histogram` | Distribución | Sí | Sí | No | 1 columna | 1+ (se agrupa la primera) |
| 10 | [Diagrama de caja](./boxplot/) | `boxplot` | `Boxplot` | Distribución | Sí | Sí | No | 1 columna | 1+ (se resume la primera) |
| 11 | [Gráfico de cascada](./waterfall/) | `waterfall` | `Waterfall` | Comparación | Sí | Sí | No | 1 columna | 1+ (se acumula la primera) |
| 12 | [Mapa de árbol](./treemap/) | `treemap` | `Treemap` | Parte-todo | Sí | Sí | No | 1 o 2 columnas | 1+ (se dimensiona la primera) |
| 13 | [Gráfico de barras apiladas](./stacked-bar/) | `stacked_bar` | `StackedBar` | Comparación | Sí | Sí | No | 1 o 2 columnas | 1+ (se apila la primera) |
| 14 | [Gráfico de columnas apiladas](./stacked-column/) | `stacked_column` | `StackedColumn` | Comparación | Sí | Sí | No | 1 o 2 columnas | 1+ (se apila la primera) |
| 15 | [Combinado (doble eje)](./combo-dual-axis/) | `combo_dual_axis` | `ComboDualAxis` | Comparación | Sí | Sí | No | 1 columna | 1+ (2 recomendadas) |
| 16 | [Gráfico circular](./pie/) | `pie` | `Pie` | Parte-todo | Sí | Sí | No | 1 columna | 1+ (se traza la primera) |
| 17 | [Gráfico de dona](./donut/) | `donut` | `Donut` | Parte-todo | Sí | Sí | No | 1 columna | 1+ (se traza la primera) |
| 18 | [Indicador](./gauge/) | `gauge` | `Gauge` | KPI | No | Sí | No | 0 | 1+ (usa hasta 2) |
| 19 | [Gráfico de embudo](./funnel/) | `funnel` | `Funnel` | Parte-todo | Sí | Sí | No | 1 columna | 1+ (se traza la primera) |
| 20 | [Minigráfico](./sparkline/) | `sparkline` | `Sparkline` | Tendencia | Sí | Sí | No | Exactamente 2 columnas | Exactamente 1 |
| 21 | [Múltiplos pequeños](./small-multiples/) | `small_multiples` | `SmallMultiples` | Tendencia | Sí | Sí | No | Exactamente 2 columnas | Exactamente 1 |
| 22 | [Mapa](./map/) | `map` | `Map` | Geoespacial | Sí | Sí | No | 1 columna | Exactamente 1 |
| 23 | [Texto](./text/) | `text` | `Text` | Cromo estático | No | No | Sí | 0 | 0 |
| 24 | [Forma](./shape/) | `shape` | `Shape` | Cromo estático | No | No | Sí | 0 | 0 |
| 25 | [Imagen](./image/) | `image` | `Image` | Cromo estático | No | No | Sí | 0 | 0 |
| 26 | [Botón](./button/) | `button` | `Button` | Cromo estático | No | No | Sí | 0 | 0 |
| 27 | [Navegador de páginas](./page-navigator/) | `page_navigator` | `PageNavigator` | Cromo estático | No | No | Sí | 0 | 0 |

## Reglas compartidas de formato y configuración regional

El formateo numérico en todos los visuales se rige por `bi_domain::locale::format_number`:

- **Regiones admitidas:** `en-US` (respaldo predeterminado; agrupamiento `,`, decimal `.`), `en-GB` (agrupamiento `,`, decimal `.`) y `es-ES` (agrupamiento `.`, decimal `,`). Las etiquetas POSIX o con guion bajo (`es_ES.UTF-8`, `en_gb`) se normalizan automáticamente; las etiquetas desconocidas recurren a `en-US` sin error.
- **Políticas de formato:**
  - `NumberPolicy::Axis` (usada en ejes de gráficos, tarjetas KPI, celdas de tabla, celdas de matriz y lecturas de indicador): muestra hasta 4 decimales eliminando ceros finales, usa notación científica fuera de `1e-4..1e9` y representa valores no finitos como `—`.
  - `NumberPolicy::Grid` (usada en cuadrículas de datos y pies de conteo del segmentador): conserva la precisión exacta con los separadores regionales sin inventar decimales ni exponentes.
- **Comportamiento de `Measure.format`:** `Measure.format` (`Option<String>`) se almacena como texto descriptivo en los metadatos de la medida. `bi_domain::locale` **no** analiza ni ejecuta cadenas de formato de moneda o porcentaje ni inserta símbolos automáticamente.

## Semántica compartida de interacciones

Para los visuales consultables, `Page::plan_visual_query` calcula el contexto de filtro efectivo:

`F_eff(V) = F_report ∪ F_page ∪ F_slicers ∪ F_cross(P, V) ∪ F_visual ∪ F_drill(V)`

- **Modos de interacción (`InteractionMode`):**
  - `CrossFilter` (predeterminado): Las selecciones en un visual origen filtran los visuales destino de la misma página. Un visual nunca se autofiltra (`S -> S`).
  - `CrossHighlight`: Los visuales de una sola serie `Bar`, `Line` y `Scatter` renderizan escenas de opacidad dual (`0.25` alfa para marcas no resaltadas, `1.0` alfa para marcas resaltadas). Otros visuales consultables dibujan el subconjunto resaltado cuando son destino o conservan su resultado base completo cuando actúan como origen.
  - `None`: Las selecciones en el visual origen no afectan al visual destino.
- **Sincronización de segmentadores:** `SlicerSyncGroup` sincroniza selecciones entre páginas para visuales `Slicer` vinculados al mismo `ColumnRef` y `FilterDataType`.
- **Obtención de detalles (drill-down) y marcadores:** Los visuales consultables categóricos admiten `DrillHierarchy` / `DrillState` (sustituyendo la columna de agrupación activa y añadiendo `path_filters` de ancestros). `Bookmark` captura filtros de página, estados de drill por visual y visuales ocultos sin duplicar datos.

## Capas analíticas y reducción de alta densidad

- **Capas analíticas (`VisualAnalyticsSpec`, versión de esquema `1`):** Compatibles únicamente con [Gráfico de líneas](./line/) y [Gráfico de dispersión](./scatter/). Permiten `ConstantLine`, `MeasureLine` (`MeasureRef` vinculado a una época), `ErrorBars`, `Forecast` (`ols-v1`, horizonte `1..=12` sobre ejes numéricos continuos) y `Anomaly` (`modified-z-v1` sobre residuos OLS).
- **Reducción visual de alta densidad (`REDUCTION_THRESHOLD = 10_000`):** Cuando el recuento de filas renderizadas supera `10,000`, `Line` aplica reducción M4 (`reduce_m4`) y `Scatter` aplica LTTB (`reduce_lttb`) exclusivamente sobre las marcas en pantalla. Los cálculos estadísticos y las exportaciones operan siempre sobre el 100 % de los datos.
