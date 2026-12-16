---
title: Forma
description: Referencia del visual de cromo estático Forma (VisualKind::Shape) en Prisma V1.0, cubriendo primitivas Rectangle, Ellipse y Line, reglas de relleno y trazo, y límites.
sidebar:
  label: Forma
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Shape` |
| Nombre en formato | `shape` |
| Categoría | Cromo estático |
| `is_categorical` | `false` |
| `is_queryable` | `false` |
| `is_static` | `true` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Forma** dibuja contenedores geométricos sencillos, separadores o fondos visuales en una página de informe mediante una de tres primitivas fijas: `Rectangle`, `Ellipse` o `Line`. No existe un lenguaje libre de trazados SVG.

## Datos requeridos y campos admitidos

- **Dimensiones:** Debe tener **0** dimensiones (`Visual::set_dimension` rechaza cualquier dimensión).
- **Medidas:** Debe tener **0** medidas (`Visual::set_measures` rechaza cualquier medida).
- **Especificación de cromo (`ChromeSpec::Shape(ShapeSpec)`):** Requerida mediante `Visual::set_chrome`.
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `chrome.is_some()`.

## Configuración y formato

- **Primitivas (`ShapeKind`):**
  - `Rectangle` (`"rectangle"`): rectángulo con relleno y/o contorno ajustado a `rect`.
  - `Ellipse` (`"ellipse"`): elipse inscrita en `rect`, rellena con 32 franjas horizontales y contorneada con una polilínea cerrada de 48 segmentos para garantizar determinismo en todos los backends.
  - `Line` (`"line"`): línea con trazo desde la esquina superior izquierda hasta la inferior derecha de `rect`.
- **Reglas de pintura (`ShapeSpec::set_style`):**
  - `fill`: color `Rgb` hexadecimal opcional (`#rrggbb`). Por defecto `#f0f2f5` en formas cerradas; `Line` rechaza cualquier `fill` (`"a line has no fill"`).
  - `stroke`: color `Rgb` opcional (`#rrggbb`). Por defecto `#787e86` en `Line`.
  - `stroke_width`: debe cumplir `0.0 < stroke_width <= MAX_STROKE_WIDTH` (`24.0` unidades lógicas) cuando `stroke.is_some()`.
  - Al menos uno de `fill` o `stroke` debe ser `Some(...)` (`"a shape needs a fill, a stroke, or both"`).
- **Nota sobre idioma y `Measure.format`:** `Shape` es cromo estático (`is_queryable() == false`) y no realiza formateo de datos.
- **Capas analíticas:** No admitidas.

## Interacciones

- **`CrossFilter` / `CrossHighlight` / `None`:** Las formas estáticas no emiten `CrossSelection` ni reciben filtros cruzados o de segmentadores.
- **Drill-down y marcadores:** No admite `DrillHierarchy`. Puede mostrarse u ocultarse por `Bookmark` mediante `Page::hidden_visuals`.

## Filtros, restricciones y límites

- **Vocabulario fijo de primitivas:** Solo `"rectangle"`, `"ellipse"` y `"line"` son aceptados por `ShapeKind::parse`.
- **`MAX_STROKE_WIDTH = 24.0`:** Grosor máximo de trazo en unidades lógicas.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "shp-header-divider",
  "kind": "shape",
  "title": "",
  "rect": { "x": 24, "y": 68, "width": 1232, "height": 40 },
  "chrome": {
    "kind": "shape",
    "shape": "line",
    "fill": null,
    "stroke": "#787e86",
    "stroke_width": 2.0
  }
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `set_style` falla con `"a line has no fill"` | Se pasó un `fill` en `ShapeKind::Line` | Establezca `fill` en `None` para líneas y configure `stroke` y `stroke_width` |
| `set_style` falla por grosor de trazo | `stroke_width <= 0.0` o `> 24.0` | Indique un `stroke_width` dentro de `(0.0, 24.0]` |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Texto](../text/)
- [Imagen](../image/)
