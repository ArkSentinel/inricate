---
title: Button
description: "Reference for the Button static chrome visual (tipoButton) in Decode BI, covering ControlSpec, typed ActionSpec navigation/bookmark actions, and limits."
sidebar:
  label: Button
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoButton` |
| Wire Name | `button` |
| Category | Static chrome |
| `agrupación por categorías` | `false` |
| `consulta datos` | `false` |
| `elemento estático` | `true` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Button** visual renders an interactive navigation control on a report page that dispatches a typed `ActionSpec` when activated. Unlike arbitrary hyperlink or script controls, `ActionSpec` is a closed enum validated against the report's pages and bookmarks, preventing arbitrary code or external URL execution.

## Required Data and Supported Fields

- **Dimensions:** Must have **0** dimensions (`Visual::set_dimension` rejects any dimension).
- **Measures:** Must have **0** measures (`Visual::set_measures` rejects any measure).
- **Chrome specification (`ChromeSpec::Button(ControlSpec)`):** Required via `Visual::set_chrome`.
- **Completeness (`Visual::is_complete`):** Returns `true` when `chrome.is_some()`.

## Configuration and Formatting

- **`ControlSpec` fields (`modelo de datos/src/chrome.rs`):**
  - `label`: non-empty visible text up to `MAX_CONTROL_LABEL_CHARS = 120` characters, with no control characters (`char::is_control`). Labels are displayed verbatim without formula or markup interpretation.
  - `action` (`ActionSpec`):
    - `None` (`"none"`, default): control is drawn disabled (`theme.disabled`).
    - `NavigatePage(PageId)` (`"navigate_page"`): switches to another report page.
    - `NavigateBookmark(String)` (`"navigate_bookmark"`): applies a saved report `Bookmark`.
    - `Back` (`"back"`): returns to the previously visited page.
    - `Forward` (`"forward"`): advances to the page left via `Back`.
- **Visual rendering (`draw_control(..., button = true)`):** Draws a raised-surface rectangle (`theme.button` when enabled, `theme.fill` when disabled) with a top white highlight edge, centered `13.0`-unit label, and optional `action_diagnostic` text when disabled.
- **Locale and `Measure.format` note:** `Button` is static chrome (`consulta datos() == false`) and performs no locale number formatting.
- **Analytics overlays:** Not supported.

## Interactions

- **`filtro cruzado` / `resaltado cruzado` / `None`:** Buttons do not emit `selección` data filters and do not receive cross-filters or slicer updates.
- **Target lifecycle:** When a referenced `PageId` or `Bookmark` is deleted from the report, `Visual::forget_action_page` / `forget_action_bookmark` automatically resets the button's action to `ActionSpec::None` (disabled) rather than leaving a dangling reference.
- **Bookmarks and visibility:** Can be hidden or shown via `Bookmark::hidden_visuals`.

## Filters, Restrictions, and Limits

- **`MAX_CONTROL_LABEL_CHARS = 120`:** Maximum label length; empty, whitespace-only, or control-character labels are refused.
- **No scripts or URLs:** `ActionSpec` accepts only typed report navigation and bookmark actions.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "btn-open-details",
  "kind": "button",
  "title": "",
  "rect": { "x": 1080, "y": 16, "width": 176, "height": 40 },
  "chrome": {
    "kind": "button",
    "label": "View Details",
    "action": { "type": "navigate_page", "page": "details-page" }
  }
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| Button renders disabled | `action` is `ActionSpec::None`, or `ChromeContext::action_enabled` is `false` (for example, target page/bookmark was deleted or Back/Forward stack is empty) | Assign a valid target page or bookmark in `ControlSpec` |
| `ControlSpec::new` fails | Label is empty, whitespace-only, contains `\n`, or exceeds `120` characters | Provide a single-line non-empty label of `1..=120` characters |

## Related Documentation

- [Visualizations Overview](../)
- [Page navigator](../page-navigator/)
- [Text](../text/)
