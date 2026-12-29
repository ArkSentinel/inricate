---
title: Exporting and Printing
description: Export pages and data from Decode BI — PNG, raster and vector PDF, SVG, paginated PDF, print, Excel workbook, PowerPoint presentation and CSV, with steps, limits, platform notes and sensitive-content confirmation.
sidebar:
  label: Exporting and Printing
  order: 9
---

Exports write a copy of your report to a file on your device (Mac or Windows PC). Decode BI exports the current page as an image or PDF, the whole report as a workbook or presentation, and the current table as CSV. A sensitive-content check asks for confirmation before exporting labelled data.

> **Platform note:** The screenshots and menu paths on this page describe the macOS app. The export formats are produced by the shared local engine. In the Windows desktop shell, use the export commands from the File/backstage menu or the command palette, with `Ctrl` shortcuts where verified (for example `Ctrl+E` for Export current page). Windows-specific print dialogs and any remaining menu differences will be documented when the Microsoft Store release is published. See [Platforms and Windows Installation](../platforms/).

![File menu of Decode BI showing the export options for page, workbook, presentation, CSV and print](/docs/bi/images/docs/export-en.webp)

## Export formats

| Format | Where to find it | What you get | Notes and limits |
|---|---|---|---|
| **PNG** | **File > Export Page as PNG…** (`Shift+Cmd+E`) | The current page as a raster image | Choose **Resolution** 1x, 2x or 3x (default 3x); optional **Transparent background**; capped at 64,000,000 pixels |
| **PDF** (raster) | **File > Export Page as PDF…** (`Option+Cmd+E`) | One-page PDF with the page embedded as an image | Text is not selectable. Use Vector PDF when you need selectable text. Choose 1x, 2x or 3x |
| **Vector PDF** | **File > Export Page as Vector PDF…** (`Option+Shift+Cmd+E`) | One-page PDF with vector shapes and selectable text | Text uses WinAnsi encoding with a Unicode map; some non-Latin glyphs may not render as expected |
| **SVG** | **File > Export Page as SVG…** (ribbon **SVG**) | The current page as a scalable vector image | Resolution-free; suited for web and print workflows |
| **Paginated report (PDF)** | **File > Export Paginated Report (PDF)...** | Multi-page PDF with repeated headers and page footers | Set **Title:**, **Headers (CSV):** and **Rows per page:** (default 25) in the dialog; click **Export PDF** |
| **Print** | **File > Print Page…** (`Cmd+P`, macOS) | The page sent to a macOS printer or saved as PDF from the print dialog | Uses the page's **Paper**, **Orientation**, **Margin (pt)**, **Header** and **Footer** settings from the Format pane when defined; landscape by default |
| **Excel workbook** | **File > Export Workbook (XLSX)…** | `.xlsx` with one sheet per queryable visual and its real numeric values | Default file name `Report.xlsx`; static visuals are not included |
| **PowerPoint presentation** | **File > Export Presentation (PPTX)…** | `.pptx` with one slide per report page | Each slide is a picture of the page, so text and charts are not editable in PowerPoint. Default file name `Report.pptx` |
| **CSV** | **File > Export Full Table as CSV…** (in the **Data** view) | The current table as comma-separated values | Also available from a matrix visual with **Export CSV...**; use Excel export for all visuals at once |
| **Web page** | **File > Export Web Page (.html)…** | A standalone HTML page of the report | Advanced output; review it in a browser before sharing |
| **Web code bundle** | **File > Export Web Code Bundle…** | Files for embedding or hosting the report on a website | Advanced output; contains code and assets |
| **Matrix XLSX / CSV** | Select a matrix visual; **Export XLSX...** / **Export CSV...** in Format | The matrix values for that visual | Available for matrix visuals only |
| **Theme** | **View > Report Theme > Export Theme…** | Power BI-compatible theme JSON | Native-only tokens are omitted; a warning lists them |
| **Formats for other tools** | **File > Export Format** | TMDL folder, `model.bim`, PBIP + PBIR, PBIT template, OBID, `.prismat` template | See [Interoperability and Formats](../interoperability/) |

## Export the current page

1. Open the **Report** view (`Cmd+1`) and select the page you want to export.
2. Choose the export command from the **File** menu, or press its shortcut:
   - **Export Page as PNG…** (`Shift+Cmd+E`)
   - **Export Page as PDF…** (`Option+Cmd+E`)
   - **Export Page as Vector PDF…** (`Option+Shift+Cmd+E`)
   - **Export Page as SVG…**
3. In the save panel, choose the folder and file name.
   - For PNG and raster PDF, choose **Resolution** (1x, 2x or 3x).
   - For PNG, tick **Transparent background** if you need a transparent canvas.
4. Click **Export**. A status message confirms **Exported name** when the file is written. The export appears in the **Activity** panel while it runs.

> For PDF exports, read the note shown in the save panel: raster PDF embeds the page as an image, while Vector PDF keeps text selectable. For readable text in copied reports, prefer Vector PDF.

## Export a multi-page report or presentation

- **Paginated report (PDF):** Choose **File > Export Paginated Report (PDF)...**, set the **Title:**, **Headers (CSV):** and **Rows per page:**, then click **Export PDF**. The result is a multi-page PDF with repeated headers and page numbers in the footer.
- **Workbook (XLSX):** Choose **File > Export Workbook (XLSX)…** and pick a destination. Each queryable visual becomes a sheet with its numeric values; the default file name is `Report.xlsx`.
- **Presentation (PPTX):** Choose **File > Export Presentation (PPTX)…**. Each report page becomes one slide as a picture; the default file name is `Report.pptx`. Text and charts are not editable in PowerPoint.

## Print a page

1. Select the page and choose **File > Print Page…** (`Cmd+P`).
2. On macOS, in the macOS print dialog, choose the printer or **Save as PDF** and confirm. Windows print behavior is not documented until the Microsoft Store release is published.

Page print layout settings are in the **Visualizations** pane on the right under **Format** (with no visual selected on the canvas, the page options are shown): **Page Canvas**, **Paper**, **Orientation**, **Margin (pt)**, **Header**, **Footer** (placeholders such as `&Page of &Pages`) and a **Phone canvas** preview for arranging a mobile layout without touching the desktop layout.

## Export data from the Data view or a matrix

- **Full table as CSV:** Open the **Data** view (`Cmd+2`), select the table, then choose **File > Export Full Table as CSV…**. The current table is written as CSV.
- **Matrix values:** Select a matrix visual, open **Format** and use **Export XLSX...** or **Export CSV...** to export that matrix's values.

## Sensitive content confirmation

If the project has objects labelled **Confidential** or higher, exporting asks for confirmation in a **Sensitive export** dialog. Clicking **Export anyway** proceeds with the export; the confirmation is recorded in the audit log. Exported copies are no longer controlled by Decode BI. See [Security and Privacy](../security/) and [Governance for Users](../governance/).

## Troubleshooting exports

| Message | Cause | What to do |
|---|---|---|
| “Open a project before exporting a page.” | No project is open | Open or create a project |
| “There is no page to export.” | The report has no page | Add a page with **File > New Page…** |
| “There are no queryable visuals to export.” | The page has only static elements (text, shapes) | Add a data visual or export an image of the page |
| “Cannot export the page: visual … is not ready.” | A visual has no result yet (query failed or refresh pending) | Fix the visual or refresh the data, then export again |
| “Choose a file path for the export.” | The destination path is empty | Pick a folder and file name in the save panel |
| Export button does nothing / export refused | The sensitive-content confirmation was cancelled or a query error blocks the visual | Confirm the sensitive-content dialog or review the error banner |
| Vector PDF shows missing glyphs | Text outside the supported character set | Use raster PDF or PNG for those characters |

## Next steps

- [Interoperability and Formats](../interoperability/)
- [Filters and Interactions](../filtering-interactions/)
- [Security and Privacy](../security/)
- [Platforms and Windows Installation](../platforms/)
- [Troubleshooting](../troubleshooting/)
