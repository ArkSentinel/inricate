---
title: Image
description: "Reference for the Image static chrome visual (tipoImage) in Decode BI, covering local PNG/JPEG assets, pixel and byte limits (8 MiB, 8192 px, 32M pixels), and alt text."
sidebar:
  label: Image
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoImage` |
| Wire Name | `image` |
| Category | Static chrome |
| `agrupación por categorías` | `false` |
| `consulta datos` | `false` |
| `elemento estático` | `true` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Image** visual displays a local PNG or JPEG graphic (such as a company logo or diagram) copied into the project container under `assets/`. Remote HTTP/HTTPS URLs and directory-traversal paths are never accepted, keeping reports self-contained and offline-safe.

## Required Data and Supported Fields

- **Dimensions:** Must have **0** dimensions (`Visual::set_dimension` rejects any dimension).
- **Measures:** Must have **0** measures (`Visual::set_measures` rejects any measure).
- **Chrome specification (`ChromeSpec::Image(ImageSpec)`):** Required via `Visual::set_chrome`.
- **Completeness (`Visual::is_complete`):** Returns `true` when `chrome.is_some()`.

## Configuration and Formatting

- **`ImageSpec` fields (`modelo de datos/src/chrome.rs`):**
  - `asset`: relative path inside `IMAGE_ASSET_DIR` (`"assets/<filename>"`), validated by `validate_asset_path` (no backslashes, no `..`, no absolute paths, no URLs).
  - `width`, `height`: declared pixel dimensions of the image.
  - `byte_len`: admitted asset byte size.
  - `alt`: optional alternative text used for VoiceOver and placeholder rendering, bounded by `MAX_CONTROL_LABEL_CHARS = 120` with no control characters.
- **Supported formats:** **PNG** and **JPEG** only (`ImageError::UnsupportedFormat` for other formats).
- **Missing asset handling (`draw_image`):** When `ChromeContext::image_available` is `false`, `shape_chrome` draws a deterministic crossed-box placeholder displaying `"Image unavailable"` instead of failing the page render.
- **Locale and `Measure.format` note:** `Image` is static chrome (`consulta datos() == false`) and performs no numeric formatting.
- **Analytics overlays:** Not supported.

## Interactions

- **`filtro cruzado` / `resaltado cruzado` / `None`:** Static images neither emit `selección` events nor receive cross-filters or slicer filters.
- **Drill-down and bookmarks:** Does not support `DrillHierarchy`. Can be shown or hidden per `Bookmark` via `Page::hidden_visuals`.

## Filters, Restrictions, and Limits

All asset bounds are enforced at import and construction (`ImageSpec::new`):

- **Supported image codecs:** `PNG` and `JPEG` only.
- **`MAX_IMAGE_BYTES = 8 MiB` (`8 * 1024 * 1024` bytes):** Maximum file size (`ImageError::TooLarge`).
- **`MAX_IMAGE_DIMENSION = 8_192` pixels:** Maximum width or height along either axis (`ImageError::Dimensions`).
- **`MAX_IMAGE_PIXELS = 32M` (`32 * 1024 * 1024` pixels):** Maximum total pixel area `width * height` (`ImageError::Dimensions`).
- **`MAX_CONTROL_LABEL_CHARS = 120`:** Maximum length for `alt` text.
- **Geometry bounds:** Minimum visual size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "img-brand-logo",
  "kind": "image",
  "title": "",
  "rect": { "x": 24, "y": 16, "width": 160, "height": 48 },
  "chrome": {
    "kind": "image",
    "asset": "assets/company-logo.png",
    "width": 640,
    "height": 192,
    "byte_len": 24576,
    "alt": "Company Logo"
  }
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| `ImageError::InvalidAssetPath` | Path points outside `assets/`, uses `\`, `..`, or an `https://` URL | Copy the local file into the project's `assets/` directory using a relative path like `assets/logo.png` |
| `ImageError::Dimensions` on an `8000 x 8000` image | Total area (`64M` pixels) exceeds `MAX_IMAGE_PIXELS` (`32M`) even though each axis is `<= 8192` | Downscale the image so `width * height <= 33,554,432` pixels |
| Placeholder `"Image unavailable"` shown | Referenced file is missing from the project container | Re-import the image asset into the project |

## Related Documentation

- [Visualizations Overview](../)
- [Shape](../shape/)
- [Text](../text/)
