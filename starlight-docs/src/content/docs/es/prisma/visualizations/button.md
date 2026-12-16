---
title: Botón
description: Referencia del visual de cromo estático Botón (VisualKind::Button) en Prisma V1.0, cubriendo ControlSpec, acciones tipadas ActionSpec de navegación y marcadores, y límites.
sidebar:
  label: Botón
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::Button` |
| Nombre en formato | `button` |
| Categoría | Cromo estático |
| `is_categorical` | `false` |
| `is_queryable` | `false` |
| `is_static` | `true` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Botón** dibuja un control interactivo de navegación en una página de informe que ejecuta una acción tipada `ActionSpec` al activarse. A diferencia de controles con scripts o enlaces arbitrarios, `ActionSpec` es una enumeración cerrada validada contra las páginas y marcadores del informe, evitando la ejecución de código arbitrario o URLs externas.

## Datos requeridos y campos admitidos

- **Dimensiones:** Debe tener **0** dimensiones (`Visual::set_dimension` rechaza cualquier dimensión).
- **Medidas:** Debe tener **0** medidas (`Visual::set_measures` rechaza cualquier medida).
- **Especificación de cromo (`ChromeSpec::Button(ControlSpec)`):** Requerida mediante `Visual::set_chrome`.
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `chrome.is_some()`.

## Configuración y formato

- **Campos de `ControlSpec` (`bi-domain/src/chrome.rs`):**
  - `label`: texto visible no vacío de hasta `MAX_CONTROL_LABEL_CHARS = 120` caracteres, sin caracteres de control (`char::is_control`). Las etiquetas se muestran literalmente sin interpretar fórmulas ni marcado.
  - `action` (`ActionSpec`):
    - `None` (`"none"`, predeterminada): el control se dibuja deshabilitado (`theme.disabled`).
    - `NavigatePage(PageId)` (`"navigate_page"`): navega a otra página del informe.
    - `NavigateBookmark(String)` (`"navigate_bookmark"`): aplica un marcador (`Bookmark`) guardado en el informe.
    - `Back` (`"back"`): vuelve a la página visitada anteriormente.
    - `Forward` (`"forward"`): avanza a la página dejada mediante `Back`.
- **Renderizado visual (`draw_control(..., button = true)`):** Dibuja un rectángulo con relieve (`theme.button` habilitado, `theme.fill` deshabilitado) con borde superior iluminado en blanco, etiqueta centrada de tamaño `13.0` y texto opcional `action_diagnostic` cuando está deshabilitado.
- **Nota sobre idioma y `Measure.format`:** `Button` es cromo estático (`is_queryable() == false`) y no realiza formateo numérico regional.
- **Capas analíticas:** No admitidas.

## Interacciones

- **`CrossFilter` / `CrossHighlight` / `None`:** Los botones no emiten selecciones `CrossSelection` ni reciben filtros cruzados o de segmentadores.
- **Ciclo de vida del destino:** Cuando se elimina del informe una `PageId` o `Bookmark` referenciada, `Visual::forget_action_page` / `forget_action_bookmark` restablece automáticamente la acción a `ActionSpec::None` (deshabilitada) en lugar de mantener una referencia rota.
- **Marcadores y visibilidad:** Puede ocultarse o mostrarse mediante `Bookmark::hidden_visuals`.

## Filtros, restricciones y límites

- **`MAX_CONTROL_LABEL_CHARS = 120`:** Longitud máxima de etiqueta; se rechazan etiquetas vacías, de solo espacios o con caracteres de control.
- **Sin scripts ni URLs:** `ActionSpec` solo acepta acciones tipadas de navegación y marcadores del informe.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "btn-open-details",
  "kind": "button",
  "title": "",
  "rect": { "x": 1080, "y": 16, "width": 176, "height": 40 },
  "chrome": {
    "kind": "button",
    "label": "Ver detalles",
    "action": { "type": "navigate_page", "page": "details-page" }
  }
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| El botón aparece deshabilitado | `action` es `ActionSpec::None` o `ChromeContext::action_enabled` es `false` (por ejemplo, se borró la página/marcador destino o la pila Atrás/Adelante está vacía) | Asigne una página o marcador válido en `ControlSpec` |
| Falla `ControlSpec::new` | La etiqueta está vacía, contiene solo espacios, incluye `\n` o supera `120` caracteres | Indique una etiqueta de una sola línea entre `1` y `120` caracteres |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Navegador de páginas](../page-navigator/)
- [Texto](../text/)
