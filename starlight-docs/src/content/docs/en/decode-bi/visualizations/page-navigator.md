---
title: Page navigator
description: "Reference for the Page navigator static chrome visual (tipoPageNavigator) in Decode BI, covering chevron navigation chrome, ControlSpec, ActionSpec, and limits."
sidebar:
  label: Page navigator
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoPageNavigator` |
| Wire Name | `page_navigator` |
| Category | Static chrome |
| `agrupación por categorías` | `false` |
| `consulta datos` | `false` |
| `elemento estático` | `true` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Page navigator** visual provides dedicated report navigation chrome with left/right directional chevrons and a centered label, dispatching a typed `ActionSpec` to move across pages, apply bookmarks, or step backward and forward through navigation history.

## Required Data and Supported Fields

- **Dimensions:** Must have **0** dimensions (`Visual::set_dimension` rejects any dimension).
- **Measures:** Must have **0** measures (`Visual::set_measures` rejects any measure).
- **Chrome specification (`ChromeSpec::Navigator(ControlSpec)`):** Required via `Visual::set_chrome`.
- **Completeness (`Visual::is_complete`):** Returns `true` when `chrome.is_some()`.

## Configuration and Formatting

- **`ControlSpec` fields (`modelo de datos/src/chrome.rs`):**
  - `label`: non-empty visible label up to `MAX_CONTROL_LABEL_CHARS = 120` characters, with no control characters.
  - `action` (`ActionSpec`): `None` (`"none"`, disabled), `NavigatePage(PageId)` (`"navigate_page"`), `NavigateBookmark(String)` (`"navigate_bookmark"`), `Back` (`"back"`), or `Forward` (`"forward"`).
- **Visual rendering (`draw_control(..., button = false)`):** Draws a framed control box with left and right directional chevrons (`draw_chevrons`), centered `13.0`-unit label, and optional `action_diagnostic` text when disabled.
- **Locale and `Measure.format` note:** `PageNavigator` is static chrome (`consulta datos() == false`) and performs no locale number formatting.
- **Analytics overlays:** Not supported.

## Interactions

- **`filtro cruzado` / `resaltado cruzado` / `None`:** Page navigators do not emit `selección` data filters and do not receive cross-filters or slicer updates.
- **Target lifecycle:** Deleting a target `PageId` or `Bookmark` from the report automatically resets the navigator's action to `ActionSpec::None` (`forget_action_page` / `forget_action_bookmark`) so no broken navigation links remain.
- **Bookmarks and visibility:** Can be shown or hidden per `Bookmark` via `Page::hidden_visuals`.

## Filters, Restrictions, and Limits

- **`MAX_CONTROL_LABEL_CHARS = 120`:** Maximum label length; empty, whitespace-only, or control-character labels are refused.
- **Typed actions only:** No arbitrary scripts or external URLs.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "nav-next-overview",
  "kind": "page_navigator",
  "title": "",
  "rect": { "x": 1060, "y": 740, "width": 196, "height": 40 },
  "chrome": {
    "kind": "page_navigator",
    "label": "Regional Breakdown",
    "action": { "type": "navigate_page", "page": "regional-page" }
  }
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| Navigator appears disabled after deleting a page | `forget_action_page` automatically cleared the deleted `PageId` to `ActionSpec::None` | Reconfigure `action` to point to an existing page or bookmark |
| `set_chrome` returns kind mismatch error | A `ChromeSpec::Button` was passed to a `PageNavigator` visual (or vice versa) | Pass `ChromeSpec::Navigator(ControlSpec)` for `tipoPageNavigator` |

## Related Documentation

- [Visualizations Overview](../)
- [Button](../button/)
- [Slicer](../slicer/)
