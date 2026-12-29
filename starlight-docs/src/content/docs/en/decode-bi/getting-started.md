---
title: Getting Started
description: Install Decode BI from the Mac App Store or Microsoft Store when available (macOS and Windows), create a project, import a CSV, write a first measure, build a visual, save and export — step by step.
sidebar:
  label: Getting Started
  order: 2
---

This guide takes you from first launch to an exported page in a few minutes. It does not require a terminal, an account or a network connection for local work.

> **Not published yet:** Decode BI is coming soon to the Mac App Store and Microsoft Store at USD 19.99 (one-time purchase). The installation steps below apply when each store release becomes available. There is no download link, DMG, ZIP or MSIX until then. Platform details are in [Platforms and Windows Installation](../platforms/).

The numbered steps, menu labels and screenshots in this guide describe the macOS app. The Windows desktop shell shares the project format and core workflow but uses `Ctrl` instead of `Cmd` for its verified shortcuts (for example `Ctrl+N`, `Ctrl+O`, `Ctrl+S`, `Ctrl+1` to `Ctrl+5`) and some labels differ; see [Platforms and Windows Installation](../platforms/) for the verified Windows shortcut list and differences.

## 1. What you need

| Requirement | Notes |
|---|---|
| Mac with macOS 14.0 (Sonoma) or later, Apple Silicon (arm64) | Mac App Store channel; native macOS app |
| Windows 10 version 2004 (build 19041) or later / Windows 11 x64 | Microsoft Store channel (coming soon); MSIX desktop package |
| Mac App Store or Microsoft Store | For purchase, installation and updates once published |
| Data to analyse | A CSV file is enough for this guide; Excel, Parquet, JSON, SQLite and databases are also supported |
| No account | Decode BI has no sign-in, cloud storage or telemetry |

## 2. Install from your store (coming soon)

### macOS: install from the Mac App Store

When Decode BI is available on the Mac App Store:

1. Open **App Store** on your Mac.
2. Search for **Decode BI** and open its product page.
3. Check the price: **USD 19.99**, one-time purchase. There are no in-app purchases, no subscription and no trial.
4. Click the price button and confirm with your Apple Account.
5. Click **Open** when the installation finishes, or launch **Decode BI** from **Applications** or Launchpad later.

Updates are delivered through the Mac App Store, in **App Store > Updates** or automatically depending on your App Store settings. See [Licensing](../licensing/) for purchase and receipt details.

### Windows: install from Microsoft Store (coming soon)

When Decode BI is available on Microsoft Store:

1. On a PC with Windows 10 version 2004 (build 19041) or later, or Windows 11 x64, open **Microsoft Store**.
2. Search for **Decode BI** and open its product page (use the official link that will appear on the website once the app is live).
3. Check the price: **USD 19.99**, one-time purchase. There are no in-app purchases, no subscription and no trial.
4. Confirm with your Microsoft account and click **Install** (or **Get**).
5. Open **Decode BI** from **Start** when the installation finishes.

Updates are delivered through Microsoft Store; the Store build has no separate updater and no ODBC drivers. Source credentials are stored in Windows Credential Manager, and local configuration lives under `%APPDATA%\DecodeBI`. See [Platforms and Windows Installation](../platforms/) and [Licensing](../licensing/) for details.

## 3. Create a project

A project is a folder on your Mac that holds your report, model, queries and cached data.

1. On first launch the Welcome window opens. Click **New Project…** (you can also use **File > New Project…** or `Cmd+N`).
2. In the save panel, choose the folder and enter a name for the project.
3. Click **Create**. Decode BI creates the project folder and opens an empty report with **Page 1**.

Your recent projects appear in the Welcome window in **Recent Projects**. To open one later, click it in the list, use **File > Open…** (`Cmd+O`) or **File > Open Recent**.

![Welcome window of Decode BI with New Project, Open Project, Import Data and the Recent Projects list](/docs/bi/images/docs/launcher-en.webp)

## 4. Import a CSV file

1. With the project open, choose **File > Import Data…** (`Shift+Cmd+I`) or click the **Get data** button in the ribbon. The **Get data** gallery opens.
2. Under **Files**, choose **CSV / TSV**. To configure the import directly instead of the guided flow, choose **Use quick import**.
3. Click **Choose…** and select your CSV file.
4. Check the options: **Delimiter**, **Encoding** and **First row has headers**. Set the **Table name**, for example `Sales`.
5. Click **Preview** to inspect the inferred columns and the first rows, then click **Import**.
6. Wait for the import to finish. The table appears in the sidebar and in the **Data** view; the status bar shows the updated table count.

![Import data dialog with the source type, file path, preview and table name](/docs/bi/images/docs/import-data-en.webp)

Repeat the import for every table you need. If a table is not tabular enough, or needs cleaning, use [Prepare Data with DataPrep and DTL](../etl-editor/). For every source type and its limits, see [Import Data and Connectors](../connectors/).

## 5. Check your data and create a first measure

1. Switch to the **Data** view from the left rail (`Cmd+2`) to browse the imported rows and column types.
2. Switch to the **Report** or **Model** view (`Cmd+1` or `Cmd+3`). In the sidebar, right-click **Measures** and choose **New Measure…** (you can also use **New measure** in the ribbon).
3. In the **New Measure** sheet, enter a **Name**, for example `Total Sales`.
4. In **Formula**, type a DAX expression such as:

   ```dax
   SUM(Sales[Amount])
   ```

   Replace `Sales` and `Amount` with your table and numeric column names.
5. Optionally pick a **Quick measure** template (for example **Sum of a column** or **Count of rows**) to generate a starting formula you can edit.
6. Click **Validate** to check the formula against the model, then click **Save**.

The measure now appears under **Measures** in the sidebar. See [Semantic Model and DAX Measures](../semantic-modeling/) for relationships, date tables and more examples.

## 6. Build your first visual

1. Open the **Report** view (`Cmd+1`).
2. Click **Add Visual** in the toolbar, or choose **Add > Add Visual** (`Option+Cmd+N`). The **Add visual** sheet opens.
3. Pick a category on the left (for example **KPI & Tables** or **Comparison**) and choose a visual such as **Card** or **Clustered column chart**.
4. In **Fields**, choose the column for **Category** (for example `Products[Category]` or `Sales[Region]`) and the measure for **Values** (for example `Total Sales`). Some visuals accept a **Legend** column or a second measure.
5. Click **Place visual**. The visual appears on the page.
6. Drag the visual to move it and drag its edges to resize it. Select it to edit its title and formatting in the **Visualizations** pane on the right under **Format**.

![Visualizations pane with the Build visual tab and the fields X-axis / Category, Y-axis / Values and Legend / Series](/docs/bi/images/docs/visuals-en.webp)

The main window brings these pieces together: the view rail on the left, the sidebar with tables and pages, the centre canvas, and the **Filters**, **Visualizations** and **Data** panes on the right.

![Main window of Decode BI showing the view rail, sidebar, report canvas and Visualizations pane](/docs/bi/images/docs/workspace-en.webp)

To add a second page, choose **File > New Page…** (`Shift+Cmd+N`) or use the page strip at the bottom of the canvas. To make pages interactive, see [Filters and Interactions](../filtering-interactions/).

## 7. Save and export

1. Decode BI saves automatically a couple of seconds after you stop editing (you can change or turn this off in [Settings](../settings/)). Press `Cmd+S` at any time to save immediately.
2. To export the current page, choose **File > Export Page as PDF…** (`Option+Cmd+E`), **Export Page as Vector PDF…** (`Option+Shift+Cmd+E`) or **Export Page as PNG…** (`Shift+Cmd+E`).
3. Pick a destination in the save panel and click **Export**. PNG and raster PDF let you choose a **Resolution** (1x, 2x or 3x); PNG also offers **Transparent background**.
4. For a shareable workbook or deck, use **File > Export Workbook (XLSX)…** or **File > Export Presentation (PPTX)…**.

![File menu of Decode BI showing the export options for page, workbook, presentation, CSV and print](/docs/bi/images/docs/export-en.webp)

See [Exporting and Printing](../exporting/) for every format and its limits.

## 8. Try the templates and demos

- **New Project…** and **Data > Template Gallery…** offer business templates to start a project with a ready-made structure.
- The Welcome window lists **Commercial templates** when available on your installation.
- The [Tutorials](../../tutorials/) section includes guided exercises and sample datasets.

## Common first-time messages

| Message | What it means | What to do |
|---|---|---|
| “Choose a file first.” | You clicked Preview or Import before selecting a file | Click **Choose…** and pick the file |
| “Name the table the file is imported as.” | The table name field is empty | Enter a table name such as `Sales` |
| “Enter a connection string first.” | A database source was chosen without a connection string | Enter the connection string without an embedded password |
| “Mark a date table to use time intelligence.” | A time-intelligence quick measure needs a date table | Mark your date table as described in [Semantic Model and DAX Measures](../semantic-modeling/) |
| “A measure named … already exists.” | Measure names are unique, ignoring case and accents | Choose a different name |

More solutions are in [Troubleshooting](../troubleshooting/).

## Next steps

- [Platforms and Windows Installation](../platforms/) — macOS and Windows requirements, installation, shortcuts and differences.
- [Projects and Files](../projects/) — autosave, recent projects and recovery.
- [Import Data and Connectors](../connectors/) — all source types and limits.
- [Prepare Data with DataPrep and DTL](../etl-editor/) — clean and combine tables.
- [Semantic Model and DAX Measures](../semantic-modeling/) — relationships and DAX.
- [Visualizations](../visualizations/) — choose the right visual.
- [Exporting and Printing](../exporting/) — share your report.
