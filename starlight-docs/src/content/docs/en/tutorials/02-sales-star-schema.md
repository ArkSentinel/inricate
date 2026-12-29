---
title: "02. Sales Star Schema"
description: Import sales.csv and products.csv, create a *:1 relationship, mark a date table, write CALCULATE and DIVIDE measures, and add category slicers to a report.
sidebar:
  label: "02. Sales Star Schema (25 min)"
---

| Level | Estimated time | Requirements | Final result |
|---|---|---|---|
| Beginner–Intermediate | 25 min | Decode BI open; datasets downloaded | A two-table star schema with a relationship, a date table, measured discount and category revenue, and a slicer-driven report |

**Prerequisites:** you can create a project and import a CSV (see [01. Your First Report in 15 Minutes](../01-first-project-financial/)).

**What you will build:** a sales model where `Sales` is the fact table and `Products` is the dimension table. You will relate them on `ProductID`, compute list value versus billed revenue, isolate Electronics revenue with `CALCULATE`, and filter the report by product category.

## Dataset

Download both files (synthetic data):

- [`sales.csv`](/docs/bi/datasets/sales.csv) (10 rows) — fact table
- [`products.csv`](/docs/bi/datasets/products.csv) (6 rows) — product dimension

| Table | Column | Type | Example |
|---|---|---|---|
| `Sales` | `SaleID` | Number | `101` |
| `Sales` | `OrderDate` | Date | `2025-01-05` |
| `Sales` | `ProductID` | Number | `1` |
| `Sales` | `Quantity` | Number | `2` |
| `Sales` | `Discount` | Number | `0.00` |
| `Sales` | `Amount` | Number | `2400.00` |
| `Products` | `ProductID` | Number | `1` |
| `Products` | `ProductName` | Text | `Laptop Pro` |
| `Products` | `Category` | Text | `Electronics` |
| `Products` | `UnitPrice` | Number | `1200.00` |

```mermaid
erDiagram
    PRODUCTS ||--o{ SALES : "1:N on ProductID"
    PRODUCTS {
        int ProductID
        string ProductName
        string Category
        number UnitPrice
    }
    SALES {
        int SaleID
        date OrderDate
        int ProductID
        int Quantity
        number Discount
        number Amount
    }
```

> **Data note:** these practice files do not contain a `Country` column. The steps below use `Products[Category]` and `Products[ProductName]` for slicers. If you repeat the exercise with your own files that include `Country`, add a second **Slicer** on that column exactly the same way.

## Steps

1. [Create the project and import both tables](#step-1)
2. [Create the relationship in Model view](#step-2)
3. [Mark the date table](#step-3)
4. [Create DAX measures with CALCULATE and DIVIDE](#step-4)
5. [Build the report with cards, columns, and slicers](#step-5)

<a id="step-1"></a>
### Step 1: Create the project and import both tables

**Goal:** load the two CSV files into one project.

1. Choose **File > New Project…** (`⌘N`), name the project `Sales Star Schema`, and click **Create**.
2. In **Home**, click **Get data**, choose **CSV**, click **Choose…**, select `products.csv`, set **Table name** to `Products`, click **Preview**, then **Import**.
3. Repeat **Get data** for `sales.csv`, with **Table name** set to `Sales`. Click **Preview**, then **Import**.

![Model view showing the Sales and Products tables](/docs/bi/images/docs/model-en.webp)

*Figure 1. After both imports, Model view lists `Products` (6 rows) and `Sales` (10 rows).*

**Expected result:** two tables exist in the model, with 6 product rows and 10 sale rows.

**Common error / undo:** if the product table is named `products` instead of `Products`, the DAX formulas below still work only if you use the exact name shown in the model. Remove the table in **Model** and import again with the exact table name.

<a id="step-2"></a>
### Step 2: Create the relationship in Model view

**Goal:** connect each sale to its product (`*:1`, many-to-one).

1. Switch to **Model** in the left rail.
2. Click **Auto-detect**. If a banner says relationships were detected, check the line between `Sales[ProductID]` and `Products[ProductID]`.
3. If no relationship is created, click **+ Add relationship…** (or right-click **Relationships** and choose **Add Relationship…**).
4. Set **Many table** `Sales`, **Many column** `ProductID`, **One table** `Products`, **One column** `ProductID`, cardinality **Many-to-One (N:1)**, and click **Add**.

![Model diagram with a *:1 relationship between Sales and Products](/docs/bi/images/docs/model-en.webp)

*Figure 2. The relationship badge reads `*:1 (single)` and connects `Sales[ProductID]` to `Products[ProductID]`.*

**Expected result:** a relationship line appears between the tables and the summary reads “2 tables · 1 relationship · 0 measures”.

**Common error / undo:** if you get “Choose a column on both sides”, pick the columns again from the popups. To remove a wrong edge, click the relationship line and use **Remove relationship** in Properties (or Undo `⌘Z`).

<a id="step-3"></a>
### Step 3: Mark the date table

**Goal:** tell Decode BI which column drives time intelligence.

1. In **Model** view, find `Sales[OrderDate]` in the sidebar table list.
2. Right-click `OrderDate` and choose **Mark as Date Table**.
3. In the result banner you should see “Marked Sales[OrderDate] as the date table.”

**Expected result:** the status bar shows the model is still valid, and `OrderDate` is the marked date column.

**Common error / undo:** if the menu item is already checked, the column is already marked. To change it, mark another date column; the newest mark replaces the previous one.

<a id="step-4"></a>
### Step 4: Create DAX measures with CALCULATE and DIVIDE

**Goal:** calculate billed revenue, list value, discount, and a filtered measure.

Open **Model** and create these measures from **New measure** (validate each one before saving):

```dax
Total Revenue = SUM('Sales'[Amount])
```

```dax
Gross List Value = SUMX('Sales', 'Sales'[Quantity] * RELATED('Products'[UnitPrice]))
```

```dax
Discount Savings = [Gross List Value] - [Total Revenue]
```

```dax
Discount Rate % = DIVIDE([Discount Savings], [Gross List Value])
```

```dax
Electronics Revenue = CALCULATE([Total Revenue], 'Products'[Category] = "Electronics")
```

Suggested formats: `#,##0.00` for the first three measures, `0.0%` for `Discount Rate %`, and `#,##0.00` for `Electronics Revenue`.

![Measure sheet with Discount Rate % validated](/docs/bi/images/docs/measure-en.webp)

*Figure 3. `DIVIDE` returns a safe result if the denominator is blank or zero.*

**Expected result:** with no filters, the measures evaluate to:

| Measure | Expected value |
|---|---|
| `Total Revenue` | 7,067.50 |
| `Gross List Value` | 7,305.00 |
| `Discount Savings` | 237.50 |
| `Discount Rate %` | 3.3% |
| `Electronics Revenue` | 4,845.00 |

**Common error / undo:** `RELATED` only works when the `Sales → Products` relationship exists and is active. If you see an error mentioning `RELATED`, return to step 2 and confirm the relationship on `ProductID`. Edit any measure by right-clicking it and choosing **Edit…**.

<a id="step-5"></a>
### Step 5: Build the report with cards, columns, and slicers

**Goal:** present the measures and filter them interactively.

1. Switch to **Report**.
2. Add a **Card** for `Total Revenue`.
3. Add a **Clustered column chart** with **Category** `Products[Category]` and **Measure** `Total Revenue`.
4. Add a **Slicer** with column `Products[Category]`. If the slicer settings open, set **Presentation** to **Tiles**; click **Apply**.
5. Add a second **Slicer** with column `Products[ProductName]` to narrow the chart to individual products.

![Report with revenue by category and two slicers](/docs/bi/images/docs/visuals-en.webp)

*Figure 4. Clicking a category tile filters the column chart and the card.*

**Expected result:** the category chart shows Electronics 4,845.00, Accessories 1,142.50, and Furniture 1,080.00. Selecting **Electronics** in the slicer leaves the card at 4,845.00.

**Common error / undo:** if a slicer tile does not filter the chart, go to **Edit interactions** on the canvas toolbar and check that the interaction is set to **Cross-filter** instead of **None**. Use **Clear selection** on the slicer to reset the view.

## Checklist: you made it

- [ ] `Products` and `Sales` are imported with the exact table names.
- [ ] One active `*:1` relationship connects `Sales[ProductID]` to `Products[ProductID]`.
- [ ] `Sales[OrderDate]` is marked as the date table.
- [ ] The five measures are saved and show the expected totals.
- [ ] The report has a card, a category column chart, and category/product slicers.

## Optional challenge

Create a `Revenue per Unit = DIVIDE([Total Revenue], SUM('Sales'[Quantity]))` measure and display it in a matrix with `Products[Category]` on rows. Then add a **Donut chart** of `Total Revenue` by `Products[ProductName]` and test cross-highlighting from the column chart.

## Next tutorial

[03. Clean and Combine Data with DataPrep](../03-etl-data-preparation/) — filter, cast, and join tables before they reach the model.
