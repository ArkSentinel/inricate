---
title: Getting started with Decode BI
description: "Create a project, import data, prepare tables, create measures and visuals, filter, save, and export your first report."
sidebar:
  label: Getting started
---

This guide walks through building your first report in Decode BI. The same steps work on **macOS** and **iPad**.

## 1. Create a project

1. Open Decode BI and choose **New Project** (or **File > New Project…**).
2. Enter a name and choose where to save it.
3. An empty project opens with one report page.

Each project stores the model, data, reports, and history in a local folder. You can reopen it later from **Recent** or the file picker.

## 2. Import your data

1. Choose **Import data** (or **File > Import…**).
2. Pick the source: **CSV**, **Excel**, **SQLite**, **Parquet**, or **JSON**.
3. Check the preview of the inferred schema and first rows.
4. Enter a table name and choose **Import**.

You can also type small tables by hand with **Enter data**.

## 3. Prepare tables (optional)

If you need to clean or combine tables, open **Prepare data**:

1. Pick a table or create a new query.
2. Add steps: **Select columns**, **Filter rows**, **Rename column**, **Change type**, **Group**, or **Join**.
3. Use **Preview** to check the result.
4. Choose **Apply** to save the changes as a model table.

## 4. Create relationships

1. Switch to **Model** view.
2. Drag a fact column (for example `Sales[product_id]`) onto the matching dimension key (`Products[id]`).
3. A **many-to-one** relationship is created and filters flow from the dimension to the fact table.

For time intelligence, mark your calendar table as a **date table** from its context menu.

## 5. Create your first measure

1. In the data pane, open the **Measures** context menu and choose **New measure**.
2. Enter a name, for example `Net sales`, and a DAX formula:
   ```dax
   SUMX(Sales, Sales[quantity] * Sales[unit_price])
   ```
3. Choose **Validate**, then **Save**.

You can build richer measures with `CALCULATE`, `DIVIDE`, `TOTALYTD`, `SAMEPERIODLASTYEAR`, and the functions in the [DAX reference](/docs/bi/en/ravel/functions/).

## 6. Add visuals

1. Go back to **Report** view.
2. In the right panel choose **New visual** and select a type: **KPI card**, **Line**, **Bar**, **Column**, **Matrix**, **Table**, **Donut**, **Funnel**, **Slicer**, and more.
3. Drag fields into the wells: **X-axis / Category**, **Legend / Series**, **Values / Measures**.
4. Change title, formatting, colors, labels, and legend on the **Format** tab.

Tip: start with a few visuals and one clear question per page. A KPI card answers “how much?”; a line chart, “how does it change?”; a bar chart, “which category stands out?”.

## 7. Add filters

- **Slicer:** add a **Slicer** visual to the page. On macOS click a value to filter; on iPad tap it. With a keyboard, Cmd/Ctrl+click adds or removes values for multi-select. Tap the only selected value again to show everything.
- **Filters:** use the Filters panel to filter by report, page, or visual.

## 8. Save and export

- **Save:** `Cmd+S` on macOS or the Save button on iPad. The project stays on your device.
- **Export:** open **Export** and choose **PNG**, **PDF**, **Vector PDF**, **SVG**, **Excel**, or **CSV**.
- On macOS you can also print or export the page to PDF from the **File** menu.

## 9. Try the demo

Open the **Commercial Control Tower** demo project to see a complete example: four KPI cards with targets, a monthly chart with target and prior year, compliance by KPI, and filters for year, category, and segment.

## Next steps

- [Visualizations](../visualizations/)
- [Modeling and DAX measures](../semantic-modeling/)
- [DAX compatibility](/docs/bi/en/ravel/compatibility/)
- [Support](../support/)
