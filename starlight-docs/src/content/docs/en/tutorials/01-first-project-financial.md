---
title: "01. Your First Report in 15 Minutes"
description: Create a Decode BI project, import financial_sample.csv, add three DAX measures, build a card and a column chart, save the project, and export a PDF.
sidebar:
  label: "01. First Report (15 min)"
---

| Level | Estimated time | Requirements | Final result |
|---|---|---|---|
| Beginner | 15 min | macOS 14+ (Mac App Store, coming soon) or Windows 10 build 19041+ / Windows 11 x64 (Microsoft Store, coming soon) with Decode BI installed | A saved project with a card, a column chart, and a PDF export |

**Platform note:** the steps and screenshots use the macOS app (including `Cmd` shortcuts and macOS menu labels). On Windows the desktop shell uses `Ctrl` and its own shortcut set; see [Platforms and Windows Installation](../../decode-bi/platforms/).

**Prerequisites:** no prior BI experience. Download the dataset first and keep it in a folder you can find, for example `Documents/Decode BI practice/`.

**What you will build:** a one-page financial summary that shows total gross sales, total profit, and profit margin, broken down by business segment.

## Dataset

Download [`financial_sample.csv`](/docs/bi/datasets/financial_sample.csv) (12 rows, synthetic data, January–June 2025).

| Column | Type | Example |
|---|---|---|
| `Segment` | Text | `Government` |
| `Country` | Text | `Canada` |
| `Product` | Text | `Velo` |
| `Date` | Date | `2025-01-01` |
| `UnitsSold` | Number | `100` |
| `GrossSales` | Number | `2000.00` |
| `COGS` | Number | `1000.00` |
| `Profit` | Number | `1000.00` |

## Steps

1. [Create the project](#step-1)
2. [Import the CSV](#step-2)
3. [Create three DAX measures](#step-3)
4. [Build the report page](#step-4)
5. [Save the project](#step-5)
6. [Export to PDF](#step-6)

<a id="step-1"></a>
### Step 1: Create the project

**Goal:** start a new local project.

1. Open Decode BI. If the welcome window appears, choose **New project…**; otherwise choose **File > New Project…** (`⌘N`).
2. In the save panel, choose a folder you control and type the name `Financial Intro`.
3. Click **Create**.

![New project dialog with the project name field](/docs/bi/images/docs/launcher-en.webp)

*Figure 1. The New Project panel asks for a folder and a name. Nothing leaves your Mac.*

**Expected result:** the main window opens with an empty report page and a `Financial Intro` project.

**Common error / undo:** if the name is empty you will see “Enter a name for the project.” Type a name and click **Create** again. If you pick an existing project folder, go back and choose a different name.

<a id="step-2"></a>
### Step 2: Import the CSV

**Goal:** load `financial_sample.csv` as the table `Financials`.

1. In the **Home** ribbon, click **Get data**. If the connection gallery opens, choose **CSV** (or click **Use quick import**).
2. Click **Choose…** and select `financial_sample.csv`.
3. Set **Table name** to `Financials`.
4. Click **Preview** to check the columns and rows, then click **Import**.

![Get data import sheet with preview of financial_sample.csv](/docs/bi/images/docs/import-data-en.webp)

*Figure 2. Preview the 12 rows and 8 columns before importing. The table is named `Financials`.*

**Expected result:** a banner confirms “Imported `Financials` with 12.” The table appears in **Model** and in the field list.

**Common error / undo:** if the header row looks shifted, make sure the file is the downloaded CSV and not an Excel copy. If you typed the wrong table name, import again with the right name or remove the table in **Model** and repeat the import.

<a id="step-3"></a>
### Step 3: Create three DAX measures

**Goal:** define reusable calculations for your report.

1. Open the **Model** view from the left rail.
2. Click **New measure** in the ribbon (or right-click the **Measures** heading and choose **New Measure…**).
3. In the **New Measure** sheet, type **Name** `Total Sales`, **Format** `#,##0.00`, and this **Formula**:

   ```dax
   Total Sales = SUM('Financials'[GrossSales])
   ```

4. Click **Validate**. When you see “The formula is valid.”, click **Save**.
5. Repeat for a second measure named `Total Profit`, format `#,##0.00`:

   ```dax
   Total Profit = SUM('Financials'[Profit])
   ```

6. Repeat for a third measure named `Profit Margin %`, format `0.0%`:

   ```dax
   Profit Margin % = DIVIDE([Total Profit], [Total Sales])
   ```

![Measure editor with a validated DAX formula](/docs/bi/images/docs/measure-en.webp)

*Figure 3. Use Validate before Save to catch typos in table or column names.*

**Expected result:** the **Measures** list shows the three measures. `Total Sales` returns 45,000.00, `Total Profit` returns 13,600.00, and `Profit Margin %` returns 30.2%.

**Common error / undo:** a validation error usually means the table or column name does not match the model exactly (`Financials[GrossSales]`). Edit the formula and validate again. To remove a measure, right-click it and choose **Delete**.

<a id="step-4"></a>
### Step 4: Build the report page

**Goal:** add a KPI card and a column chart.

1. Switch to the **Report** view from the left rail.
2. In the **Visualizations** pane on the right, click **Card** (the KPI card). In the setup sheet choose measure `Total Sales` and click **Place visual**.
3. Click the **New visual** button in the ribbon, then choose **Clustered column chart** in the gallery. Set **Category** to `Financials[Segment]` and **Measure** to `Total Sales`, then click **Place visual**.
4. Drag the visuals on the canvas so the card sits at the top and the chart below it.

![Report canvas with a card and a column chart by segment](/docs/bi/images/docs/report-en.webp)

*Figure 4. The report page with a total sales card and sales by segment.*

**Expected result:** the card shows 45,000.00 and the chart shows four bars, one per segment (Government, Midmarket, Enterprise, Small Business).

**Common error / undo:** if you do not see `Financials[Segment]` in the category list, you are adding the visual before the import finished or in the wrong project. Use **Undo** (`⌘Z`) to remove a visual you do not want, or select it and press Delete.

<a id="step-5"></a>
### Step 5: Save the project

**Goal:** persist the project on disk.

1. Choose **File > Save** (`⌘S`).
2. Confirm the project folder; Decode BI shows `Saved` in the status bar.

**Expected result:** the title bar no longer shows “unsaved” and the project can be reopened from **File > Open Recent**.

**Common error / undo:** if saving fails, check that the folder is writable (not a read-only volume). Use **File > Save As…** (`⇧⌘S`) to save a copy in another folder.

<a id="step-6"></a>
### Step 6: Export to PDF

**Goal:** produce a shareable PDF of the page.

1. Make sure no visual is selected and you are in **Report** view.
2. Choose **File > Export Page as PDF…** (`⌘⌥E`). If you want selectable text, choose **File > Export Page as Vector PDF…** instead.
3. In the **Export page** dialog, choose the **File path**, keep the default resolution, and click **Export**.

![Export page dialog with PDF format and file path](/docs/bi/images/docs/export-en.webp)

*Figure 5. Export Page as PDF embeds the page as an image; Vector PDF keeps text selectable.*

**Expected result:** a confirmation “Exported …” appears and the PDF opens with the card and chart.

**Common error / undo:** if the export button reports there is no page, switch back to **Report** view and select the report page. The regular PDF is an image; re-export with **Export Page as Vector PDF…** when you need searchable text.

## Checklist: you made it

- [ ] Project `Financial Intro` exists on disk.
- [ ] Table `Financials` has 12 rows and 8 columns.
- [ ] Measures `Total Sales` (45,000.00), `Total Profit` (13,600.00), and `Profit Margin %` (30.2%) are saved.
- [ ] Report page has a **Card** and a **Clustered column chart**.
- [ ] PDF exported.

## Optional challenge

Add a **Line chart** with `Financials[Date]` as category and `Total Sales` as measure, then click a segment bar to check that the line cross-filters to that segment. Add a **Slicer** on `Financials[Country]` and try the “Dropdown with search” presentation.

## Next tutorial

[02. Sales Star Schema](../02-sales-star-schema/) — connect two tables with a relationship and write measures that use `CALCULATE` and `DIVIDE`.
