---
title: Filters and Interactions
description: Filter report data in Decode BI with filter cards, slicers, cross-filtering, cross-highlighting and interaction settings — plus bookmarks and saved filter state.
sidebar:
  label: Filters and Interactions
  order: 8
---

Reports become useful when the reader can narrow the data. Decode BI offers three layers of filtering: persistent filters (report, page or visual scope), slicers on the page, and live clicking between visuals (cross-filter or cross-highlight).

![Report page of Decode BI with a slicer and two visuals; clicking one visual filters the other](/docs/bi/images/docs/report-en.webp)

## Filter cards (report, page and visual)

Open the **Filters** pane in the right dock (or the **Filters** tab of the inspector, `Option+Cmd+4`). Each filter is a card with its own scope.

1. Choose the **Scope**: **Report** (all pages), **Page** (current page) or **Visual** (one visual on the page).
2. Choose the **Filter column** and the **Operator**.
3. Complete the value and apply:
   - Text operators: **Is**, **Is not**, **Contains**, **Does not contain**, **Starts with**, **Ends with**, **Is blank**, **Is not blank**.
   - Numeric and date operators: **= Equals**, **> Greater**, **>= Greater or equal**, **< Less**, **<= Less or equal**.
   - Value lists: tick values in **Values** (use **Search values** to narrow long lists) and click **Include selected** or **Exclude selected**; **Apply blank filter** filters blank values.
4. Click **Apply filter**. The card shows **Applied** and the filter is added to the query for that scope.
5. Manage cards: **Lock** prevents clearing the filter until you **Unlock** it; **Hide** keeps the filter active but hides its card; **Clear all filters** removes the filters in that scope.

> A filter card is persistent: it is saved with the project and applied whenever the report is opened.

## Slicers

A slicer is a visual that filters other visuals on the same page.

1. Add a visual and choose **Slicer** (category **KPI & Tables** or from the gallery).
2. Bind one column in **Category** — for example `Products[Category]` — and place the visual.
3. Click one or more values in the slicer to filter the visuals on the page. Clear the selection to show all values again.
4. Select the slicer to adjust its options (for example selection mode or formatting) in the **Visualizations** pane.
5. Slicers bound to the same column and data type on different pages stay synchronized when they share a sync group, so a choice made on one page can carry to another.

## Cross-filter and cross-highlight

Clicking a mark, bar, point, table row or matrix cell in a visual selects it and affects other visuals on the same page:

| Mode | What the target visual does |
|---|---|
| **Cross-filter** (default) | Shows only the data matching the selection |
| **Cross-highlight** | Keeps the full visual and highlights the matching subset; single-series bar, line and scatter visuals dim the rest |
| **None** | Ignores selections from the source visual |

A visual never filters itself. To clear a live selection, click empty canvas space or press `Escape`.

## Configure interactions

You can choose per pair of visuals how one affects the other.

### Edit Interactions mode

1. In the **Report** view, click **Edit Interactions** in the canvas banner (or use the **Interactions** submenu of a visual's context menu).
2. Click a visual to choose it as the **source**. A coloured border marks it.
3. Click each target visual to cycle its mode: **Cross-filter**, **Cross-highlight** and **None**. The canvas shows a confirmation such as `Source → Target: Cross-filter`.
4. Click **Done** or press `Escape` to finish.

### From the Format pane

1. Select the source visual and open the **Visualizations** pane on the right.
2. Under **Visual Interactions** (or **Interactions**), choose the **Target visual** and the **Mode**.
3. Click **Apply Interaction**. Use **Reset Interaction** in the context menu to return a pair to the default.

## Drill, sort and layers

- **Drill** — on categorical visuals with a configured **Drill hierarchy**, use **Drill down**, **Drill up** and **Reset drill** in the Visualizations pane or the visual's context menu.
- **Sort** — right-click a table or matrix and use the **Sort** submenu (**Ascending**, **Descending**, **Clear Sort**) on a column or measure.
- **Selection pane** — `Option+Cmd+L` opens **Selection** with the page visuals back to front; use **Show**, **Hide**, **Lock**, **Unlock**, **Bring Forward**, **Send Backward**, **Group** and **Ungroup**.
- **Edit vs View** — the canvas banner switches between **Edit** and **View** modes; use **View** to test the report as a reader would.

## Bookmarks and presentations

Bookmarks capture the state of a page so you can return to it or present it.

1. Choose **View > Bookmarks > Save Bookmark…**.
2. Give the bookmark a **Bookmark name** and optionally a **Folder or group**, then save.
3. Apply a bookmark from the **Bookmarks** submenu; remove it with **Remove Bookmark**.

A bookmark stores the page filters, per-visual drill states and hidden visuals. For a guided presentation, open **Presentation** (`Shift+Cmd+P`) — or **View > Presentation** — and add pages and bookmarks as stops, choose manual advance or an automatic interval (5–3600 seconds) and start the presentation.

## How state is saved

| State | Where it lives | When it is cleared |
|---|---|---|
| Report, page and visual filter cards | Saved in the project with the page | Removed with **Clear all filters**, **clear** on a card, or the card's context menu |
| Slicer selection | Live selection on the page | Clear the slicer selection or click **Clear** where offered |
| Cross-filter / cross-highlight selection | Live selection for the current view | Click empty canvas or press `Escape` |
| Interaction modes (Cross-filter, Cross-highlight, None) | Saved in the page definition for each source/target pair | **Reset Interaction** or setting the mode back to the default |
| Bookmarks | Saved in the project | **Remove Bookmark** |

## Common messages

| Message | Cause | What to do |
|---|---|---|
| “Enter a value to compare.” | Text or numeric filter without a value | Type a value or pick values from the list |
| “Enter a number for this column.” | A non-numeric value was typed for a numeric column | Type a number |
| “Check at least one value to exclude.” | Exclude filter with no values ticked | Tick at least one value |
| “Select at least one value.” | Value-list filter applied with nothing selected | Select one or more values |
| “No values: import the table's rows first.” | The column has no loaded values | Import or refresh the table |
| “Add another visual to configure interactions.” | Interaction requested on a page with one visual | Add a second visual |
| “This operator needs an engine capability that is not available.” | Operator not supported for that column | Use a supported operator |

## Next steps

- [Visualizations](../visualizations/)
- [Semantic Model and DAX Measures](../semantic-modeling/)
- [Exporting and Printing](../exporting/)
- [Keyboard Shortcuts](../shortcuts/)
