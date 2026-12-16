---
title: Segmentador
description: Referencia del visual Segmentador (VisualKind::Slicer) en Prisma V1.0, cubriendo las cinco presentaciones (Tile, List, Dropdown, Range, RelativeDate), DROPDOWN_THRESHOLD = 20 y SlicerSyncGroup.
sidebar:
  label: Segmentador
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Slicer` |
| Nombre en formato | `slicer` |
| Categoría | Control de filtro |
| `is_categorical` | `true` |
| `is_queryable` | `false` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Segmentador** proporciona un control interactivo de filtro de página vinculado a una única columna del modelo. A diferencia de los gráficos, un segmentador no consulta al motor de agregación Ravel (`is_queryable() == false`): lee los valores distintos de las filas cargadas y genera predicados `Filter` de ámbito de página (`F_slicers`) que filtran los visuales consultables de la página (y entre páginas mediante `SlicerSyncGroup`).

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **1** columna de agrupación (`Dimension` con `columns().len() == 1`). Las agrupaciones de dos columnas son rechazadas.
- **Medidas:** Debe tener **0** medidas (`measures.is_empty()`). Pasar cualquier medida a `Visual::set_measures` devuelve un error de invariante (`"a slicer takes no measure; it filters by its column"`).
- **Completitud (`Visual::is_complete`):** Devuelve `true` en cuanto `dimension.is_some()`.
- **Especificación del segmentador (`SlicerSpec`):** Se configura mediante `Visual::set_slicer(spec, data_type)`, que valida la compatibilidad con el `FilterDataType` de la columna.

## Configuración y formato

### Presentaciones (`SlicerPresentation`)

| Presentación | Nombre en formato | `FilterDataType` admitidos | Comportamiento |
|---|---|---|---|
| `Tile` (predeterminada) | `tile` | Todos (`Text`, `Number`, `Date`, `Boolean`, `Unknown`) | Mosaicos rectangulares seleccionables con pie de estado |
| `List` | `list` | Todos (`Text`, `Number`, `Date`, `Boolean`, `Unknown`) | Filas compactas con casilla y pie de estado |
| `Dropdown` | `dropdown` | Todos (`Text`, `Number`, `Date`, `Boolean`, `Unknown`) | Campo desplegable cerrado con lista buscable (`search`) |
| `Range` | `range` | `Number`, `Date`, `Unknown` | Límites inferior y superior inclusivos (`RangeBounds` con filtros `>=` y `<=`) |
| `RelativeDate` | `relative_date` | `Date`, `Unknown` | Ventana de calendario relativa (`RelativeDateSpec`) resuelta con zona IANA explícita y `SlicerClock` |

- **Recomendación automática de desplegable (`DROPDOWN_THRESHOLD = 20`):** Cuando un segmentador `Tile` o `List` supera `20` valores distintos, `SlicerPresentation::recommended` lo renderiza como `Dropdown` en la escena (`shape_slicer`) sin sobreescribir el `SlicerSpec` guardado en el documento.
- **Periodos de fecha relativa (`RelativePeriod`):** Admite `last_days` (`1..=1200`), `last_weeks` (`1..=1200`), `last_months` (`1..=1200`), `this_month`, `this_year` y `last_year`, con una zona IANA explícita (`UTC` o `Area/Location`). `MAX_RELATIVE_COUNT = 1_200`.
- **Formato regional:** Los recuentos del pie utilizan `format_number(..., locale, NumberPolicy::Grid)` y localizan las frases de estado (`"All values"` / `"Todos los valores"`, `"No values"` / `"Ningún valor"`, `"X of Y selected"` / `"X de Y seleccionados"`), además de `RelativePeriod::label(locale)`.
- **Nota sobre `Measure.format`:** No aplica directamente porque el segmentador no lleva medidas; `bi_domain::locale` no reescribe cadenas de fecha ni texto formateado.
- **Capas analíticas:** No admitidas.

## Interacciones

- **Emisión de filtros (`SlicerSelection`):**
  - `SlicerSelection::None`: Sin filtro aplicado (`Todos los valores`).
  - `SlicerSelection::Values(vec![])`: Selección vacía explícita que no coincide con ninguna fila (`Ningún valor`), diferenciada intencionadamente de `None`.
  - `SlicerSelection::Values(vec![...])`: Filtro de pertenencia canónico, ordenado y sin duplicados.
- **Sincronización entre páginas (`SlicerSyncGroup`):** Agrupa entradas `SlicerSyncMember { page, visual }` entre páginas que comparten el mismo `ColumnRef` (sin distinción de mayúsculas en la columna) y `FilterDataType`. Se rechazan miembros duplicados, grupos vacíos o segmentadores vinculados a otra columna o tipo (`SlicerError`).
- **`CrossFilter` / `CrossHighlight` / `None`:** El segmentador aporta filtros de página (`F_slicers`) en lugar de emitir `CrossSelection` visual-a-visual.
- **Marcadores:** `Bookmark::page_filters` captura el estado de filtro de los segmentadores en las páginas.

## Filtros, restricciones y límites

- **`DROPDOWN_THRESHOLD = 20`:** Más de `20` valores distintos provocan el renderizado como `Dropdown` para `Tile` y `List`.
- **`MAX_RELATIVE_COUNT = 1_200`:** Cantidad máxima para `LastDays`, `LastWeeks` y `LastMonths` (también se rechaza `0` con `InvalidRelativePeriod`).
- **Compatibilidad de tipos (`SlicerError::UnsupportedPresentation`):** `Range` rechaza columnas `Text` y `Boolean`; `RelativeDate` rechaza columnas `Number`, `Text` y `Boolean`.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "slc-region",
  "kind": "slicer",
  "title": "Región",
  "rect": { "x": 24, "y": 24, "width": 220, "height": 240 },
  "dimension": { "table": "Sales", "columns": ["Region"] },
  "measures": [],
  "slicer": {
    "presentation": "list"
  }
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| El segmentador `Tile` o `List` se dibuja como desplegable | La columna supera `DROPDOWN_THRESHOLD` (`20`) valores distintos | Comportamiento esperado por usabilidad; la especificación guardada permanece intacta |
| Error `UnsupportedPresentation` en `Range` o `RelativeDate` | El `FilterDataType` de la columna es incompatible (por ejemplo, `Text` en `Range` o `Number` en `RelativeDate`) | Use `Tile`, `List` o `Dropdown` para columnas categóricas, o una columna `Date` para `RelativeDate` |
| Error `InvalidTimeZone` en `RelativeDate` | La zona está vacía o no tiene formato `UTC` ni `Area/Location` | Indique una zona IANA válida como `"UTC"` o `"Europe/Madrid"` |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Tabla](../table/)
- [Navegador de páginas](../page-navigator/)
