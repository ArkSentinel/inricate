---
title: Slicer
description: "Reference for the Slicer visual (tipoSlicer) in Decode BI, covering all five presentations (Tile, List, Dropdown, Range, RelativeDate), DROPDOWN_THRESHOLD = 20, and grupo de segmentadores sincronizados."
sidebar:
  label: Slicer
---

| Property | Value |
|---|---|
| `VisualKind` | `tipoSlicer` |
| Wire Name | `slicer` |
| Category | Filter control |
| `agrupación por categorías` | `true` |
| `consulta datos` | `false` |
| `elemento estático` | `false` |
| Analytics Overlays | Not supported (`Line` and `Scatter` only) |

## Purpose

The **Slicer** visual presents an interactive page-filter control bound to a single model column. Unlike chart visuals, a slicer does not query the Ravel aggregation engine (`consulta datos() == false`): it reads distinct values from loaded table rows and writes page-level `Filter` predicates (`F_slicers`) that filter queryable visuals on the page (and across pages when linked via `grupo de segmentadores sincronizados`).

## Required Data and Supported Fields

- **Dimensions:** Requires **1** grouping column (`Dimension` with `columns().len() == 1`). Two-column groupings are rejected.
- **Measures:** Must have **0** measures (`measures.is_empty()`). Passing any measure to `Visual::set_measures` returns an invariant error (`"a slicer takes no measure; it filters by its column"`).
- **Completeness (`Visual::is_complete`):** Returns `true` as soon as `dimension.is_some()`.
- **Slicer specification (`SlicerSpec`):** Configured via `Visual::set_slicer(spec, data_type)` which validates compatibility against the column's `FilterDataType`.

## Configuration and Formatting

### Presentations (`SlicerPresentation`)

| Presentation | Wire Name | Supported `FilterDataType` | Behavior |
|---|---|---|---|
| `Tile` (default) | `tile` | All (`Text`, `Number`, `Date`, `Boolean`, `Unknown`) | Selectable rectangular tiles with selection footer |
| `List` | `list` | All (`Text`, `Number`, `Date`, `Boolean`, `Unknown`) | Compact checkbox rows with selection footer |
| `Dropdown` | `dropdown` | All (`Text`, `Number`, `Date`, `Boolean`, `Unknown`) | Closed summary field with searchable option list (`search` substring filter) |
| `Range` | `range` | `Number`, `Date`, `Unknown` | Inclusive lower/upper bounds (`RangeBounds` producing `>=` and `<=` filters) |
| `RelativeDate` | `relative_date` | `Date`, `Unknown` | Relative calendar window (`RelativeDateSpec`) resolved against an explicit IANA time zone and `SlicerClock` |

- **Automatic dropdown recommendation (`DROPDOWN_THRESHOLD = 20`):** When a `Tile` or `List` slicer has more than `20` distinct values, `SlicerPresentation::recommended` renders it as `Dropdown` in the scene (`shape_slicer`) without overwriting the persisted `SlicerSpec` in the document.
- **Relative date periods (`RelativePeriod`):** Supports `last_days` (`1..=1200`), `last_weeks` (`1..=1200`), `last_months` (`1..=1200`), `this_month`, `this_year`, and `last_year`, with an explicit IANA zone (`UTC` or `Area/Location`). `MAX_RELATIVE_COUNT = 1_200`.
- **Locale formatting:** Selection footer counts use `format_number(..., locale, NumberPolicy::Grid)` and localize status sentences (`"All values"` / `"Todos los valores"`, `"No values"` / `"Ningún valor"`, `"X of Y selected"` / `"X de Y seleccionados"`), as well as `RelativePeriod::label(locale)`.
- **`Measure.format` note:** Not applicable directly because a slicer carries no measures; `bi_domain::locale` does not rewrite date or formatted text strings.
- **Analytics overlays:** Not supported.

## Interactions

- **Filter emission (`SlicerSelection`):**
  - `SlicerSelection::None`: No filter applied (`All values` / `Todos los valores`).
  - `SlicerSelection::Values(vec![])`: Explicit empty selection matching zero rows (`No values` / `Ningún valor`), deliberately distinct from `None`.
  - `SlicerSelection::Values(vec![...])`: Canonical sorted, deduplicated membership filter.
- **Cross-page synchronization (`grupo de segmentadores sincronizados`):** Groups `SlicerSyncMember { page, visual }` entries across report pages that share the same `ColumnRef` (case-insensitive column match) and `FilterDataType`. Duplicate members, empty groups, or slicers bound to a different column/type are refused (`SlicerError`).
- **`filtro cruzado` / `resaltado cruzado` / `None`:** A slicer drives page filters (`F_slicers`) rather than visual-to-visual `selección`.
- **Bookmarks:** `Bookmark::page_filters` captures active slicer filter state across pages.

## Filters, Restrictions, and Limits

- **`DROPDOWN_THRESHOLD = 20`:** Distinct value counts `> 20` automatically display as `Dropdown` for `Tile` and `List` slicers.
- **`MAX_RELATIVE_COUNT = 1_200`:** Maximum count for `LastDays`, `LastWeeks`, and `LastMonths` (`0` is also rejected with `InvalidRelativePeriod`).
- **Type compatibility (`SlicerError::UnsupportedPresentation`):** `Range` refuses `Text` and `Boolean` columns; `RelativeDate` refuses `Number`, `Text`, and `Boolean` columns.
- **Geometry bounds:** Minimum size `40.0 x 40.0` logical units on a `1280.0 x 800.0` page.

## Usage Examples and Common Issues

### Example Configuration

```json
{
  "id": "slc-region",
  "kind": "slicer",
  "title": "Region",
  "rect": { "x": 24, "y": 24, "width": 220, "height": 240 },
  "dimension": { "table": "Sales", "columns": ["Region"] },
  "measures": [],
  "slicer": {
    "presentation": "list"
  }
}
```

### Common Issues

| Symptom | Cause | Resolution |
|---|---|---|
| `Tile` or `List` slicer renders as a dropdown | Column has more than `DROPDOWN_THRESHOLD` (`20`) distinct values | Expected behavior for usability; persisted spec remains unchanged |
| `UnsupportedPresentation` error on `Range` or `RelativeDate` | Column `FilterDataType` is incompatible (e.g., `Text` for `Range`, or `Number` for `RelativeDate`) | Use `Tile`, `List`, or `Dropdown` for categorical columns, or use a `Date` column for `RelativeDate` |
| `InvalidTimeZone` error in `RelativeDate` | Zone string is empty or not `UTC` / `Area/Location` | Provide a valid IANA time zone such as `"UTC"` or `"Europe/Madrid"` |

## Related Documentation

- [Visualizations Overview](../)
- [Table](../table/)
- [Page navigator](../page-navigator/)
