---
title: Text
description: "Reference for the Text static chrome visual (tipoText) in Decode BI, covering verbatim plain text rendering, font bounds, alignment, and limits."
sidebar:
  label: Text
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoText` |
| Wire Name | `text` |
| Category | Static chrome |
| `agrupación por categorías` | `false` |
| `consulta datos` | `false` |
| `elemento estático` | `true` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Text** visual places static headings, annotations, or explanatory prose on a report page. By design, text is stored and drawn verbatim as plain lines and is **never** parsed as HTML markup, Markdown, or DAX expressions (strings like `<b>` or `=SUM(x)` appear literally as typed).

## Required Data and Supported Fields

- **Dimensions:** Must have **0** dimensions. Assigning any `Dimension` returns an invariant error (`"a static element does not group by a dimension"`).
- **Measures:** Must have **0** measures. Passing any measure returns an invariant error (`"a static element takes no measure"`).
- **Chrome specification (`ChromeSpec::Text(TextSpec)`):** Required via `Visual::set_chrome`.
- **Completeness (`Visual::is_complete`):** Returns `true` when `chrome.is_some()`.

## Configuration and Formatting

- **`TextSpec` fields (`modelo de datos/src/chrome.rs`):**
  - `text`: UTF-8 string up to `MAX_CHROME_TEXT_CHARS = 10_000` characters. Control characters are refused except newline (`\n`) and tab (`\t`); NUL (`\0`) is always rejected.
  - `size`: font size in logical units within `MIN_CHROME_FONT_SIZE..=MAX_CHROME_FONT_SIZE` (`8.0..=96.0`, default `16.0`).
  - `align` (`TextAlign`): `Left` (`"left"`, default), `Center` (`"center"`), or `Right` (`"right"`).
  - `color`: optional `Rgb` hex color (`#rrggbb`), falling back to `ChromeTheme::text` when `None`.
- **Wrapping (`draw_text`):** Wraps text word-by-word inside `(width - 16.0) x (height - 16.0)` without mutating characters.
- **Locale and `Measure.format` note:** `Text` issues no queries (`consulta datos() == false`) and performs no locale number formatting or `Measure.format` evaluation.
- **Analytics overlays:** Not supported.

## Interactions

- **`filtro cruzado` / `resaltado cruzado` / `None`:** As static chrome (`consulta datos() == false`), `Text` neither emits `selección` events nor receives cross-filters, slicers, or `grupo de segmentadores sincronizados` updates.
- **Drill-down and bookmarks:** Does not support `DrillHierarchy`. Can be shown or hidden per `Bookmark` via `Page::hidden_visuals`.

## Filters, Restrictions, and Limits

- **No visual filters or queries:** `Page::plan_visual_query` returns `None`.
- **`MAX_CHROME_TEXT_CHARS = 10_000`:** Character count ceiling per text element.
- **Font size bounds:** `8.0` to `96.0` logical units.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "txt-executive-note",
  "kind": "text",
  "title": "",
  "rect": { "x": 24, "y": 16, "width": 600, "height": 48 },
  "chrome": {
    "kind": "text",
    "text": "Executive Summary — Q4 Fiscal Year",
    "size": 24.0,
    "align": "left",
    "color": "#1f2a3b"
  }
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| HTML tags or `{page}` appear literally on screen | `TextSpec` stores and renders strings verbatim without markup/token parsing | Expected behavior; use plain text prose only |
| `set_text` rejected with control-character error | Input contains NUL or control characters other than `\n` and `\t` | Strip non-printable control characters before saving |

## Related Documentation

- [Visualizations Overview](../)
- [Shape](../shape/)
- [Image](../image/)
- [Button](../button/)
