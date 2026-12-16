---
title: Navegador de páginas
description: Referencia del visual de cromo estático Navegador de páginas (VisualKind::PageNavigator) en Prisma V1.0, cubriendo cheurones de navegación, ControlSpec, ActionSpec y límites.
sidebar:
  label: Navegador de páginas
---

| Propiedad | Valor |
|---|---|
| `VisualKind` | `VisualKind::PageNavigator` |
| Nombre en formato | `page_navigator` |
| Categoría | Cromo estático |
| `is_categorical` | `false` |
| `is_queryable` | `false` |
| `is_static` | `true` |
| Capas analíticas | No admitidas (solo `Line` y `Scatter`) |

## Propósito

El visual **Navegador de páginas** proporciona un control dedicado de navegación de informe con cheurones direccionales a izquierda y derecha y una etiqueta centrada, ejecutando una acción tipada `ActionSpec` para cambiar de página, aplicar marcadores o retroceder y avanzar en el historial de navegación.

## Datos requeridos y campos admitidos

- **Dimensiones:** Debe tener **0** dimensiones (`Visual::set_dimension` rechaza cualquier dimensión).
- **Medidas:** Debe tener **0** medidas (`Visual::set_measures` rechaza cualquier medida).
- **Especificación de cromo (`ChromeSpec::Navigator(ControlSpec)`):** Requerida mediante `Visual::set_chrome`.
- **Completitud (`Visual::is_complete`):** Devuelve `true` cuando `chrome.is_some()`.

## Configuración y formato

- **Campos de `ControlSpec` (`bi-domain/src/chrome.rs`):**
  - `label`: etiqueta visible no vacía de hasta `MAX_CONTROL_LABEL_CHARS = 120` caracteres, sin caracteres de control.
  - `action` (`ActionSpec`): `None` (`"none"`, deshabilitada), `NavigatePage(PageId)` (`"navigate_page"`), `NavigateBookmark(String)` (`"navigate_bookmark"`), `Back` (`"back"`) o `Forward` (`"forward"`).
- **Renderizado visual (`draw_control(..., button = false)`):** Dibuja un cuadro enmarcado con cheurones direccionales izquierdo y derecho (`draw_chevrons`), etiqueta centrada de tamaño `13.0` y texto opcional `action_diagnostic` cuando está deshabilitado.
- **Nota sobre idioma y `Measure.format`:** `PageNavigator` es cromo estático (`is_queryable() == false`) y no realiza formateo numérico regional.
- **Capas analíticas:** No admitidas.

## Interacciones

- **`CrossFilter` / `CrossHighlight` / `None`:** Los navegadores de páginas no emiten selecciones `CrossSelection` ni reciben filtros cruzados o de segmentadores.
- **Ciclo de vida del destino:** Eliminar una `PageId` o `Bookmark` referenciada restablece automáticamente la acción del navegador a `ActionSpec::None` (`forget_action_page` / `forget_action_bookmark`) para no dejar enlaces rotos.
- **Marcadores y visibilidad:** Puede mostrarse u ocultarse por `Bookmark` mediante `Page::hidden_visuals`.

## Filtros, restricciones y límites

- **`MAX_CONTROL_LABEL_CHARS = 120`:** Longitud máxima de etiqueta; se rechazan etiquetas vacías, de solo espacios o con caracteres de control.
- **Solo acciones tipadas:** No admite scripts ni URLs externas.
- **Límites geométricos:** Tamaño mínimo `40.0 x 40.0` unidades lógicas en una página de `1280.0 x 800.0`.

## Ejemplos de uso y problemas comunes

### Ejemplo de configuración

```json
{
  "id": "nav-next-overview",
  "kind": "page_navigator",
  "title": "",
  "rect": { "x": 1060, "y": 740, "width": 196, "height": 40 },
  "chrome": {
    "kind": "page_navigator",
    "label": "Desglose regional",
    "action": { "type": "navigate_page", "page": "regional-page" }
  }
}
```

### Problemas comunes

| Síntoma | Causa | Solución |
|---|---|---|
| El navegador aparece deshabilitado tras borrar una página | `forget_action_page` restableció el `PageId` eliminado a `ActionSpec::None` | Reconfigure `action` hacia una página o marcador existente |
| `set_chrome` devuelve error de tipo incompatible | Se pasó un `ChromeSpec::Button` a un visual `PageNavigator` (o viceversa) | Pase `ChromeSpec::Navigator(ControlSpec)` para `VisualKind::PageNavigator` |

## Documentación relacionada

- [Descripción general de visualizaciones](../)
- [Botón](../button/)
- [Segmentador](../slicer/)
