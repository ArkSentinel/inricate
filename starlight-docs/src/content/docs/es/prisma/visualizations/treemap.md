---
title: Mapa de árbol
description: Referencia del visual Mapa de árbol (VisualKind::Treemap) en Prisma V1.0, cubriendo disposición squarified O(N log N), aviso de exclusión de valores no positivos, formato y límites.
sidebar:
  label: Mapa de árbol
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Treemap` |
| Nombre en formato | `treemap` |
| Categoría | Parte-todo |
| `is_categorical` | `true` |
| `is_queryable` | `true` |
| `is_static` | `false` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Mapa de árbol** representa proporciones parte-todo mediante rectángulos anidados que llenan el espacio disponible, con áreas proporcionales a una medida positiva. Utiliza un algoritmo **squarified treemap** `O(N log N)` (`compute_squarified_treemap`) para minimizar relaciones de aspecto alargadas en miles de categorías.

## Datos requeridos y campos admitidos

- **Dimensiones:** Acepta **1 o 2** columnas de agrupación en `Visual::set_dimension`. (`shape_treemap` etiqueta los mosaicos usando la primera clave `r.keys.first()`.)
- **Medidas:** Requiere **al menos 1** `MeasureRequest`. `shape_treemap` dimensiona los rectángulos según la primera medida (`row.values.first()`).
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `dimension.is_some()` y `!measures.is_empty()`.
- **Filtros de ámbito visual:** Acepta entradas `Filter` con `FilterScope::Visual`.

## Configuración y formato

- **Disposición squarified (`compute_squarified_treemap`):**
  - Ordena los elementos válidos de forma descendente por valor (`b.1.total_cmp(&a.1)`) y empaqueta filas recursivamente a lo largo del lado corto restante para optimizar las proporciones.
  - **Exclusión de valores no positivos y no finitos:** Cualquier valor `<= 0.0` o no finito (`NaN`, `Infinity`) se excluye porque un área negativa o cero no puede representarse proporcionalmente. Cuando `excluded > 0`, `shape_treemap` muestra explícitamente `"{excluded} non-positive excluded"` arriba a la derecha para no ocultar omisiones.
- **Etiquetado de mosaicos:** Las etiquetas se dibujan dentro de los rectángulos solo cuando `tile.rect.width > 36.0` y `tile.rect.height > 18.0`, truncando con `"..."` si excede el ancho disponible.
- **Formato regional:** Las claves numéricas de categoría usan `format_number(..., locale, NumberPolicy::Axis)` (`en-US`, `en-GB`, `es-ES`).
- **Nota sobre `Measure.format`:** `Measure.format` es texto de metadatos almacenado y **no** se interpreta ni aplica como formato de moneda o porcentaje en `bi_domain::locale`.
- **Capas analíticas:** No admitidas (`AnalyticsSceneError::UnsupportedVisual`).

## Interacciones

- **Detección de clics (hit-testing):** Cada mosaico indexa un `DatumIdentity` con `FilterValue::Text(tile.label)`.
- **`CrossFilter` (predeterminado):** Al hacer clic en un mosaico, filtra los visuales destino de la página por esa categoría; el mapa de árbol nunca se autofiltra (`S -> S`).
- **`CrossHighlight`:** Dibuja el subconjunto resaltado cuando es destino, o conserva el mapa completo cuando actúa como origen.
- **`None`:** Ignora las selecciones del visual origen configurado.
- **Segmentadores, drill-down y marcadores:** Recibe filtros de `Slicer` / `SlicerSyncGroup`, admite `DrillHierarchy` / `DrillState` y participa en instantáneas `Bookmark`.

## Filtros, restricciones y límites

- **Solo valores positivos:** Los valores `<= 0` o no finitos se excluyen y se contabilizan en el aviso en escena. Si todos son no positivos o en blanco (`tiles.is_empty()`), se muestra `EmptyReason::AllBlank`.
- **Umbral de visibilidad de etiqueta:** Los mosaicos con ancho `<= 36.0` o alto `<= 18.0` omiten el texto para evitar solapamientos.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "tm-sales-subcat",
  "kind": "treemap",
  "title": "Cuota de ingresos por subcategoría",
  "rect": { "x": 24, "y": 80, "width": 560, "height": 320 },
  "dimension": { "table": "Products", "columns": ["Subcategory"] },
  "measures": [
    { "id": "revenue", "label": "Ingresos" }
  ]
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Aparece `N non-positive excluded` arriba a la derecha | Algunas categorías tienen valores `<= 0` o no finitos | Aviso esperado: filtre pérdidas/devoluciones o use [Gráfico de barras](../bar/) / [Gráfico de cascada](../waterfall/) para ver negativos |
| Los mosaicos pequeños no muestran etiquetas | Sus dimensiones son `<= 36.0 x 18.0` unidades lógicas | Aumente el tamaño del visual o filtre a las categorías principales |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Gráfico circular](../pie/)
- [Gráfico de dona](../donut/)
