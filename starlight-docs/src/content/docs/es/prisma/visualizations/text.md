---
title: Texto
description: Referencia del visual de cromo estático Texto (VisualKind::Text) en Prisma V1.0, cubriendo renderizado literal sin marcado, límites de fuente, alineación y restricciones.
sidebar:
  label: Texto
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Text` |
| Nombre en formato | `text` |
| Categoría | Cromo estático |
| `is_categorical` | `false` |
| `is_queryable` | `false` |
| `is_static` | `true` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Texto** coloca encabezados estáticos, anotaciones o texto explicativo en una página de informe. Por diseño, el texto se almacena y se dibuja literalmente como líneas planas y **nunca** se interpreta como marcado HTML, Markdown ni expresiones DAX (cadenas como `<b>` o `=SUM(x)` aparecen exactamente como se escribieron).

## Datos requeridos y campos admitidos

- **Dimensiones:** Debe tener **0** dimensiones. Asignar cualquier `Dimension` devuelve un error de invariante (`"a static element does not group by a dimension"`).
- **Medidas:** Debe tener **0** medidas. Pasar cualquier medida devuelve un error de invariante (`"a static element takes no measure"`).
- **Especificación de cromo (`ChromeSpec::Text(TextSpec)`):** Requerida mediante `Visual::set_chrome`.
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `chrome.is_some()`.

## Configuración y formato

- **Campos de `TextSpec` (`bi-domain/src/chrome.rs`):**
  - `text`: cadena UTF-8 de hasta `MAX_CHROME_TEXT_CHARS = 10_000` caracteres. Se rechazan caracteres de control salvo salto de línea (`\n`) y tabulación (`\t`); el carácter NUL (`\0`) siempre se rechaza.
  - `size`: tamaño de fuente en unidades lógicas dentro de `MIN_CHROME_FONT_SIZE..=MAX_CHROME_FONT_SIZE` (`8.0..=96.0`, predeterminado `16.0`).
  - `align` (`TextAlign`): `Left` (`"left"`, predeterminada), `Center` (`"center"`) o `Right` (`"right"`).
  - `color`: color `Rgb` hexadecimal opcional (`#rrggbb`); si es `None`, usa `ChromeTheme::text`.
- **Ajuste de línea (`draw_text`):** Ajusta el texto palabra por palabra dentro de `(width - 16.0) x (height - 16.0)` sin modificar ningún carácter.
- **Nota sobre idioma y `Measure.format`:** `Text` no ejecuta consultas (`is_queryable() == false`) ni aplica formato numérico regional ni `Measure.format`.
- **Capas analíticas:** No admitidas.

## Interacciones

- **`CrossFilter` / `CrossHighlight` / `None`:** Como cromo estático (`is_queryable() == false`), `Text` no emite selecciones `CrossSelection` ni recibe filtros cruzados, segmentadores o actualizaciones de `SlicerSyncGroup`.
- **Drill-down y marcadores:** No admite `DrillHierarchy`. Puede mostrarse u ocultarse por `Bookmark` mediante `Page::hidden_visuals`.

## Filtros, restricciones y límites

- **Sin filtros visuales ni consultas:** `Page::plan_visual_query` devuelve `None`.
- **`MAX_CHROME_TEXT_CHARS = 10_000`:** Límite máximo de caracteres por elemento de texto.
- **Límites de tamaño de fuente:** Entre `8.0` y `96.0` unidades lógicas.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "txt-executive-note",
  "kind": "text",
  "title": "",
  "rect": { "x": 24, "y": 16, "width": 600, "height": 48 },
  "chrome": {
    "kind": "text",
    "text": "Resumen ejecutivo — Q4 año fiscal",
    "size": 24.0,
    "align": "left",
    "color": "#1f2a3b"
  }
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Etiquetas HTML o `{page}` aparecen literalmente en pantalla | `TextSpec` guarda y renderiza cadenas de forma literal sin analizar marcado ni tokens | Comportamiento esperado; utilice texto plano |
| `set_text` falla por caracteres de control | El texto contiene `\0` o caracteres de control distintos de `\n` y `\t` | Elimine caracteres de control no imprimibles antes de guardar |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Forma](../shape/)
- [Imagen](../image/)
- [Botón](../button/)
