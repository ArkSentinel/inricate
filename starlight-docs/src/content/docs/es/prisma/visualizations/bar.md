---
title: Gráfico de barras
description: Referencia del visual Gráfico de barras (VisualKind::Bar) en Prisma V1.0, cubriendo barras simples y agrupadas, eje anclado en cero, opacidad dual en CrossHighlight y límites.
sidebar:
  label: Gráfico de barras
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Bar` |
| Nombre en formato | `bar` |
| Categoría | Comparación |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Gráfico de barras** compara magnitudes de medidas entre categorías mediante barras rectangulares verticales ancladas en cero. Cuando recibe una dimensión de agrupación de dos columnas, dibuja automáticamente barras agrupadas por categoría con una leyenda codificada por color a la derecha.

## Datos requeridos y campos admitidos

- **Dimensiones:** Requiere **1 o 2** columnas de agrupación (`Dimension` de 1 o 2 columnas):
  - 1 columna: dibuja una barra por categoría.
  - 2 columnas (`Dimension::tuple`): la primera columna define las categorías del eje X y la segunda define las series agrupadas en la leyenda.
- **Medidas:** Requiere **al menos 1** `MeasureRequest`. `shape_bar` traza la primera medida (`row.values.first()`).
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `!measures.is_empty()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Eje de valores anclado en cero (`Scale::anchored_at_zero`):** El eje Y vertical siempre incluye `0` para que la longitud de las barras sea proporcional y no se exageren diferencias por truncamiento del eje. Los valores negativos se dibujan hacia abajo desde la línea base.
- **Manejo de blancos y no finitos:** Las filas con `QueryValue::Blank` o valores no finitos se omiten en lugar de dibujarse como barras de longitud cero. Si todas las filas están en blanco, se muestra `EmptyReason::AllBlank`.
- **Formato de categorías y valores:** Las marcas del eje y las claves numéricas utilizan `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`). Las etiquetas de categoría se truncan al espacio disponible con puntos suspensivos Unicode (`…`).
- **Desbordamiento de leyenda:** En modo de dos claves, se reserva una franja de `96.0` unidades a la derecha. Si hay más series de las que caben verticalmente, la leyenda muestra un indicador `+N more` en lugar de omitir series en silencio.
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Cada barra indexa un `DatumIdentity` con los `group_keys` de la fila (1 clave para serie única, 2 claves `[categoría, serie]` para barras agrupadas).
- **`CrossFilter` (predeterminado):** Al hacer clic en una barra, se filtran los visuales destino de la página por la categoría seleccionada (o la tupla `(categoría, serie)`). El gráfico origen nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:**
  - En modo de una clave (`single_key`), `Bar` admite resaltado con opacidad dual (`shape_bar_highlighted`): las barras base no resaltadas se dibujan con opacidad `0.25` (`alpha = 64`) y las resaltadas encima con opacidad `1.0` (`alpha = 255`), emitiendo nodos `AccessibilityNode` (`role: "bar"`).
  - En modo agrupado de dos claves, recurre al filtrado de subconjunto cuando es destino o mantiene su gráfico base completo cuando es origen.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup`, admite `DrillHierarchy` / `DrillState` y conserva filtros y estado de drill en instantáneas `Bookmark`.

## Filtros, restricciones y límites

- **Medidas no numéricas:** Los valores de medida no numéricos y no blancos devuelven `ShapeError::NonNumericMeasure`.
- **Claves de categoría en blanco:** Se muestran como `(blank)` en modo estándar (o `—` en modo resaltado).
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "bar-rev-region",
  "kind": "bar",
  "title": "Ingresos por región y canal",
  "rect": { "x": 24, "y": 160, "width": 560, "height": 300 },
  "dimension": { "table": "Sales", "columns": ["Region", "Channel"] },
  "measures": [
    { "id": "revenue", "label": "Ingresos" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| La leyenda muestra `+N more` | La altura del visual no permite mostrar todas las series | Aumente la altura del visual o filtre las series principales |
| Falta una barra para cierta categoría | La medida evaluó a `BLANK` (se omite deliberadamente) | Revise los datos del modelo o use `COALESCE` si debe trazarse un cero |
| El resaltado cruzado filtra en vez de atenuar barras | Hay una agrupación de dos columnas activa (`single_key == false`) | Use una única columna de agrupación para opacidad dual `0.25`/`1.0` |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Gráfico de barras apiladas](../stacked-bar/)
- [Gráfico de columnas apiladas](../stacked-column/)
- [Combinado (doble eje)](../combo-dual-axis/)
