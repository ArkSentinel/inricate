---
title: "03. Clean and Combine Data with DataPrep"
description: Add CSV sources in DataPrep, filter and cast rows, join sales with products, preview the pipeline, and load the clean table into the Decode BI model.
sidebar:
  label: "03. DataPrep (25 min)"
---

| Level | Estimated time | Requirements | Final result |
|---|---|---|---|
| Intermediate | 20–25 min | Decode BI open; both CSV files downloaded | A reusable DataPrep query that filters high-value sales, casts types, joins product data, and loads a clean table into the model |

**Prerequisites:** basic familiarity with tables and columns (recommended: [02. Sales Star Schema](../02-sales-star-schema/)).

**What you will build:** a transformation pipeline named `SalesClean` that keeps sales with `Amount >= 300`, adds a `NetPerUnit` column, and joins `products.csv` so the clean table already carries category and unit price. DataPrep steps are non-destructive: you can reorder, edit, or remove them before applying.

## Dataset

Download both files (synthetic data):

- [`sales.csv`](/docs/bi/datasets/sales.csv) (10 rows)
- [`products.csv`](/docs/bi/datasets/products.csv) (6 rows)

| Table | Column | Type | Example |
|---|---|---|---|
| `sales` | `SaleID`, `ProductID`, `Quantity` | Number | `101`, `1`, `2` |
| `sales` | `OrderDate` | Date | `2025-01-05` |
| `sales` | `Discount` | Number | `0.10` |
| `sales` | `Amount` | Number | `2400.00` |
| `products` | `ProductID` | Number | `1` |
| `products` | `ProductName`, `Category` | Text | `Laptop Pro`, `Electronics` |
| `products` | `UnitPrice` | Number | `1200.00` |

## Steps

1. [Create the project and open DataPrep](#step-1)
2. [Add both CSV sources](#step-2)
3. [Filter rows with Amount >= 300](#step-3)
4. [Cast the ProductID type](#step-4)
5. [Add a custom column NetPerUnit](#step-5)
6. [Join sales with products](#step-6)
7. [Preview, apply, and load to the model](#step-7)
8. [Optional: inspect the DTL editor](#step-8)

<a id="step-1"></a>
### Step 1: Create the project and open DataPrep

**Goal:** start a project that will host the transformed table.

1. Choose **File > New Project…** (`⌘N`), name the project `Prep Practice`, and click **Create**.
2. Choose **File > Data Prep…** (`⇧⌘T`) or click **DataPrep** in the **Home** ribbon. The **Data Preparation** window opens with the **Home**, **Transform**, **Add Column**, and **View** ribbon tabs.

![Data Preparation window with an empty query list](/docs/bi/images/docs/dataprep-en.webp)

*Figure 1. Data Preparation starts with no queries; queries appear in the left pane.*

**Expected result:** the Data Preparation window is open and shows “No transform queries yet.”

**Common error / undo:** if the menu item is disabled, open a project first. Closing DataPrep with unapplied changes asks whether to apply or discard them.

<a id="step-2"></a>
### Step 2: Add both CSV sources

**Goal:** register `sales.csv` and `products.csv` as queries.

1. In the **Home** tab, click **Add CSV Source…** and select `sales.csv`. Name the query `sales` if the dialog asks for an ID/name.
2. Click **Add CSV Source…** again and select `products.csv`; name it `products`.
3. Select the `sales` query in the left pane. The **Applied Steps** pane on the right shows the initial source step.

**Expected result:** both queries appear in the query list and the preview grid shows 10 sales rows.

**Common error / undo:** if a source has the wrong delimiter or columns, remove the source query and add it again. Use **Preview** to refresh the grid after any step.

<a id="step-3"></a>
### Step 3: Filter rows with Amount >= 300

**Goal:** keep only sales of 300 or more.

1. With `sales` selected, go to the **Transform** tab.
2. In the **Add Step** operation popup choose **Filter Rows**.
3. Fill **Column** `Amount`, **Operator** `Ge`, **Value** `300`.
4. Click **Add Step**, then **Apply** or **Preview** to run the step.

![DataPrep with Filter Rows step configured and preview rows](/docs/bi/images/docs/dataprep-en.webp)

*Figure 2. Filter Rows keeps 6 of the 10 sales rows.*

**Expected result:** the preview shows 6 rows: SaleID 101, 103, 104, 105, 107, and 109. The step appears in **Applied Steps**.

**Common error / undo:** if the preview is empty, check that `Amount` is numeric; enter `300` without currency symbols. Select the step and click **Remove** (or Undo) to delete it and try again.

<a id="step-4"></a>
### Step 4: Cast the ProductID type

**Goal:** make `ProductID` an explicit integer before joining.

1. In the **Transform** tab, choose **Cast Type**.
2. Set **Column** `ProductID`, **Target type** `Int64`, and **On error** `Fail`.
3. Click **Add Step**, then **Preview**.

**Expected result:** the step is added and the preview still shows 6 rows with `ProductID` as an integer.

**Common error / undo:** if casting fails, use **On error** `Null` to see which rows have unexpected values, or remove the step. The original CSV is never modified.

<a id="step-5"></a>
### Step 5: Add a custom column NetPerUnit

**Goal:** calculate the average amount per unit for each sale.

1. In the **Add Column** tab (or the same operation list), choose **Custom Column**.
2. Set **Output column** `NetPerUnit`, **Column** `Amount`, **Operator (Add/Sub/Mul/Div)** `Div`, and **Right column or number** `Quantity`.
3. Click **Add Step**, then **Preview**.

**Expected result:** the preview shows a new `NetPerUnit` column; for SaleID 101 it is `1200`.

**Common error / undo:** if you typed a column name with spaces, use the exact name `Quantity`. Remove the step if the division is not what you wanted.

<a id="step-6"></a>
### Step 6: Join sales with products

**Goal:** enrich each sale with its product name, category, and unit price.

1. With `sales` selected in **Transform**, choose **Join Query**.
2. Fill **Right query** `products`, **Left key** `ProductID`, **Right key** `ProductID`, **Join kind** `Left`, and leave **Right prefix** empty (or set `Product_` if you want prefixed column names).
3. Click **Add Step**, then **Preview**. If duplicate keys are reported, review the warning before continuing.

**Expected result:** the preview now has 6 rows with the product columns (`ProductName`, `Category`, `UnitPrice`) joined to each sale. The 4 low-value rows were filtered out before the join.

**Common error / undo:** if the join returns more rows than expected, check the keys and whether `products` has duplicate `ProductID` values. If the join returns only nulls, confirm both keys are named `ProductID` and were cast consistently.

<a id="step-7"></a>
### Step 7: Preview, apply, and load to the model

**Goal:** send the clean pipeline result to the project model.

1. In **Query Properties**, keep **Load to model** checked.
2. Optionally rename the query to `SalesClean` (right-click the query and choose **Rename Query…**).
3. Click **Preview** one last time, then click **Apply**. When the changes are applied, click **Close & Apply** to return to the main window.

![DataPrep query applied and loaded into the model](/docs/bi/images/docs/dataprep-en.webp)

*Figure 3. Applied steps build the table; Apply loads the result into the model.*

**Expected result:** back in **Model** view, the `SalesClean` table appears with 6 rows and the joined columns. The original CSVs on disk are unchanged.

**Common error / undo:** if closing warns about unapplied changes, click **Apply** first (or **Discard** to keep the previous state). You can reopen DataPrep later to edit steps; the applied history is preserved.

<a id="step-8"></a>
### Step 8: Optional — inspect the DTL editor

**Goal:** see the text form of the same pipeline.

1. In DataPrep, click **DTL Editor** in the **Home** tab (Power Query M compatible).
2. Click **Load from Steps** to display the script generated by your applied steps.
3. Use **Validate & Preview** to check it. Only click **Apply to Steps** if you intentionally changed the script.

![DTL Editor showing a validated script generated from steps](/docs/bi/images/docs/dataprep-en.webp)

*Figure 4. The DTL editor translates between applied steps and a Power Query M–compatible script.*

**Expected result:** the DTL editor shows a valid script with the source, filter, cast, derived column, and join steps.

**Common error / undo:** if a step shows a “DTL partial” or “DTL unsupported” badge, keep editing with the visual steps instead. Discard unapplied script edits when closing if you did not mean to change the pipeline.

## Checklist: you made it

- [ ] `sales` and `products` sources were added in DataPrep.
- [ ] The pipeline keeps rows with `Amount >= 300` (6 rows).
- [ ] `ProductID` is cast to `Int64`.
- [ ] `NetPerUnit` equals `Amount / Quantity`.
- [ ] The joined table includes product columns and loads into the model.
- [ ] The original CSV files remain unchanged.

## Optional challenge

Add a **Group By** step after the join: group by `Category` and sum `Amount` into `TotalAmount`. Then create a **Clustered column chart** of `TotalAmount` by `Category` in a new report page.

## Next tutorial

[04. Inventory and HR with Matrices and YTD](../04-inventory-and-hr-analytics/) — build matrices with subtotals and conditional measures.
