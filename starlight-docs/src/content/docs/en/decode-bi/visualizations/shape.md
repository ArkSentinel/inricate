---
title: Shape
description: "Reference for the Shape static chrome visual (tipoShape) in Decode BI, covering Rectangle, Ellipse, and Line primitives, stroke/fill rules, and limits."
sidebar:
  label: Shape
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoShape` |
| Wire Name | `shape` |
| Category | Static chrome |
| `agrupación por categorías` | `false` |
| `consulta datos` | `false` |
| `elemento estático` | `true` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Shape** visual draws simple geometric containers, dividers, or callout backdrops on a report page using one of three fixed primitives: `Rectangle`, `Ellipse`, or `Line`. There is no free-form SVG path language.

## Required Data and Supported Fields

- **Dimensions:** Must have **0** dimensions (`Visual::set_dimension` rejects any dimension).
- **Measures:** Must have **0** measures (`Visual::set_measures` rejects any measure).
- **Chrome specification (`ChromeSpec::Shape(ShapeSpec)`):** Required via `Visual::set_chrome`.
- **Completeness (`Visual::is_complete`):** Returns `true` when `chrome.is_some()`.

## Configuration and Formatting

- **Primitives (`ShapeKind`):**
  - `Rectangle` (`"rectangle"`): filled and/or stroked rectangle spanning `rect`.
  - `Ellipse` (`"ellipse"`): filled (32 horizontal slices) and/or stroked (48-segment closed polyline) ellipse inscribed in `rect` for portable deterministic rendering across screen and export backends.
  - `Line` (`"line"`): single stroked line from top-left to bottom-right of `rect`.
- **Paint rules (`ShapeSpec::set_style`):**
  - `fill`: optional `Rgb` (`#rrggbb`). Default for closed shapes is `#f0f2f5`; `Line` refuses any `fill` (`"a line has no fill"`).
  - `stroke`: optional `Rgb` (`#rrggbb`). Default for `Line` is `#787e86`.
  - `stroke_width`: must satisfy `0.0 < stroke_width <= MAX_STROKE_WIDTH` (`24.0` logical units) whenever `stroke.is_some()`.
  - At least one of `fill` or `stroke` must be `Some(...)` (`"a shape needs a fill, a stroke, or both"`).
- **Locale and `Measure.format` note:** `Shape` is static chrome (`consulta datos() == false`) and performs no data formatting.
- **Analytics overlays:** Not supported.

## Interactions

- **`filtro cruzado` / `resaltado cruzado` / `None`:** Static shapes neither emit `selección` events nor receive cross-filters or slicer filters.
- **Drill-down and bookmarks:** Does not support `DrillHierarchy`. Can be shown or hidden per `Bookmark` via `Page::hidden_visuals`.

## Filters, Restrictions, and Limits

- **Fixed primitive vocabulary:** Only `"rectangle"`, `"ellipse"`, and `"line"` parse via `ShapeKind::parse`.
- **`MAX_STROKE_WIDTH = 24.0`:** Maximum stroke width in logical units.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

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

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| `set_style` fails with `"a line has no fill"` | `fill` was passed on `ShapeKind::Line` | Set `fill` to `None` for lines and configure `stroke` and `stroke_width` |
| `set_style` fails with stroke width error | `stroke_width <= 0.0` or `> 24.0` | Set `stroke_width` strictly within `(0.0, 24.0]` |

## Related Documentation

- [Visualizations Overview](../)
- [Text](../text/)
- [Image](../image/)
