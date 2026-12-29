---
title: "07. Tabular & Matrix Reporting (P&L and General Ledger)"
description: Build a financial statement and cost-center matrix in Decode BI with Actual, Budget, Variance measures, row-level detail, and vector PDF/Excel export.
sidebar:
  label: "07. Tabular Reporting (25 min)"
---

| Level | Estimated time | Requirements | Final result |
|---|---|---|---|
| Intermediate | 25–30 min | Decode BI open; three CSV files created from the data below | A financial page with Actual/Budget cards, a cost-center matrix, a detailed account table, and a vector PDF + XLSX export |

**Prerequisites:** relationships and basic DAX measures (see [02. Sales Star Schema](../02-sales-star-schema/)).

**What you will build:** a Q1 2026 accounting summary that compares actuals to budget by cost center, lists every account with its variance, and exports cleanly for finance review.

## Dataset

Save these three synthetic CSVs in one folder:

**`DimAccount.csv`**

```csv
AccountID,AccountName,Category
4000,Product Revenue,Revenue
4100,Services Revenue,Revenue
5000,Cost of Goods Sold,COGS
6100,Cloud Infrastructure,OpEx
6200,Payroll & Benefits,OpEx
6300,Sales & Marketing,OpEx
```

**`DimCostCenter.csv`**

```csv
CostCenterID,CostCenter,Region
CC1,North America,AMER
CC2,Europe West,EMEA
CC3,Latin America,LATAM
```

**`FactLedger.csv`**

```csv
EntryID,AccountID,CostCenterID,Period,ActualUSD,BudgetUSD
E01,4000,CC1,2026-Q1,420000,400000
E02,4100,CC1,2026-Q1,185000,175000
E03,5000,CC1,2026-Q1,195000,190000
E04,6100,CC1,2026-Q1,48000,50000
E05,6200,CC1,2026-Q1,112000,110000
E06,6300,CC1,2026-Q1,64000,60000
E07,4000,CC2,2026-Q1,310000,300000
E08,4100,CC2,2026-Q1,140000,135000
E09,5000,CC2,2026-Q1,150000,145000
E10,6100,CC2,2026-Q1,36000,38000
E11,6200,CC2,2026-Q1,88000,85000
E12,6300,CC2,2026-Q1,49000,50000
E13,4000,CC3,2026-Q1,190000,180000
E14,4100,CC3,2026-Q1,92000,85000
E15,5000,CC3,2026-Q1,98000,95000
E16,6100,CC3,2026-Q1,22000,24000
E17,6200,CC3,2026-Q1,54000,52000
E18,6300,CC3,2026-Q1,31000,30000
```

| Table | Column | Type | Example |
|---|---|---|---|
| `FactLedger` | `EntryID`, `AccountID`, `CostCenterID`, `Period` | Text | `E01`, `4000`, `CC1`, `2026-Q1` |
| `FactLedger` | `ActualUSD`, `BudgetUSD` | Number | `420000`, `400000` |
| `DimAccount` | `AccountID`, `AccountName`, `Category` | Text | `4000`, `Product Revenue`, `Revenue` |
| `DimCostCenter` | `CostCenterID`, `CostCenter`, `Region` | Text | `CC1`, `North America`, `AMER` |

## Steps

1. [Create the project and import the three tables](#step-1)
2. [Relate the ledger to its dimensions](#step-2)
3. [Create finance measures](#step-3)
4. [Build the cost-center matrix and detail table](#step-4)
5. [Export the statement to Vector PDF and Excel](#step-5)

<a id="step-1"></a>
### Step 1: Create the project and import the three tables

**Goal:** load the general ledger and its lookups.

1. Choose **File > New Project…** (`⌘N`), name it `TabularReporting`, and click **Create**.
2. Use **Home > Get data > CSV** to import `FactLedger.csv` as `FactLedger`, `DimAccount.csv` as `DimAccount`, and `DimCostCenter.csv` as `DimCostCenter`.

![Import preview of the ledger CSV](/docs/bi/images/docs/import-data-en.webp)

*Figure 1. Import each file with the exact table name used in the formulas.*

**Expected result:** `FactLedger` has 18 rows, `DimAccount` 6, and `DimCostCenter` 3.

**Common error / undo:** numeric columns `ActualUSD` and `BudgetUSD` must be numbers, not text. Check them in **Data**; if they were misread, import again from the CSV.

<a id="step-2"></a>
### Step 2: Relate the ledger to its dimensions

**Goal:** create two `*:1` relationships.

1. Open **Model**. Click **Auto-detect** and check the two relationships, or add them manually with **+ Add relationship…**:
   - `FactLedger[AccountID]` (many) → `DimAccount[AccountID]` (one).
   - `FactLedger[CostCenterID]` (many) → `DimCostCenter[CostCenterID]` (one).
2. Select each relationship and confirm the Properties pane shows `Cardinality: *:1` and status Active.

![Model diagram with FactLedger connected to DimAccount and DimCostCenter](/docs/bi/images/docs/model-en.webp)

*Figure 2. Both lookup tables filter the ledger through active `*:1` relationships.*

**Expected result:** 3 tables, 2 active relationships, 0 measures.

**Common error / undo:** if models are connected on the wrong column, click the relationship line, use **Remove relationship** and add it again. Undo (`⌘Z`) also reverses the last edge.

<a id="step-3"></a>
### Step 3: Create finance measures

**Goal:** compare actual spending with budget.

In **Model**, create these measures with **New measure**:

```dax
Actual ($) = SUM('FactLedger'[ActualUSD])
```

```dax
Budget ($) = SUM('FactLedger'[BudgetUSD])
```

```dax
Variance ($) = SUM('FactLedger'[ActualUSD]) - SUM('FactLedger'[BudgetUSD])
```

```dax
Var % = ROUND(DIVIDE(SUM('FactLedger'[ActualUSD]) - SUM('FactLedger'[BudgetUSD]), SUM('FactLedger'[BudgetUSD])) * 100, 1)
```

Format the first three with `#,##0.00` and `Var %` with `0.0`.

**Expected result:** overall `Actual ($)` = 2,284,000.00, `Budget ($)` = 2,204,000.00, `Variance ($)` = 80,000.00, and `Var %` = 3.6.

**Common error / undo:** if `Var %` shows 0.0, check that `BudgetUSD` is numeric and that the relationship from `FactLedger` to `DimAccount` is active. Use double quotes carefully inside the DAX formula field.

<a id="step-4"></a>
### Step 4: Build the cost-center matrix and detail table

**Goal:** lay out a financial statement page.

1. Switch to **Report** and rename the page to `Financial Statement`.
2. Add three **Card** visuals for `Actual ($)`, `Budget ($)`, and `Variance ($)` across the top.
3. Add a **Matrix** with `DimCostCenter[CostCenter]` in **Rows** and `Actual ($)`, `Budget ($)`, `Variance ($)`, and `Var %` in **Values**.
4. Add a **Table** with `DimAccount[AccountName]` and the four measures `Actual ($)`, `Budget ($)`, `Variance ($)`, and `Var %`.
5. Open the right pane's **Format** tab for the table and configure conditional formatting on `Variance ($)` if available (threshold or color scale) to highlight over-budget rows.

![Financial statement page with cards, cost-center matrix, and account detail table](/docs/bi/images/docs/visuals-en.webp)

*Figure 3. The matrix summarizes cost centers; the table itemizes each account.*

**Expected result:** the cost-center matrix shows North America 1,024,000 actual / 985,000 budget, Europe West 773,000 / 753,000, and Latin America 487,000 / 466,000; the grand total is 2,284,000 vs 2,204,000. The table shows all six accounts with their variance.

**Common error / undo:** if the table shows repeated rows per account, remove extra text columns or put only `DimAccount[AccountName]` as the row field. If totals look doubled, check that only the `*:1 → 1` relationships exist and no accidental second relationship was created.

<a id="step-5"></a>
### Step 5: Export the statement to Vector PDF and Excel

**Goal:** produce finance-ready files.

1. Save the project with **File > Save** (`⌘S`).
2. Choose **File > Export Page as Vector PDF…** (this keeps text selectable; **Export Page as PDF…** produces a raster image).
3. Choose a file path and click **Export**.
4. For the spreadsheet version, choose **File > Export Workbook (XLSX)…** and export `TabularReporting.xlsx`. Each queryable visual is written to a separate sheet with its real numeric values.
5. Open both files to confirm the numbers and formatting.

![Export dialog with Vector PDF or XLSX format](/docs/bi/images/docs/export-en.webp)

*Figure 4. Prefer Vector PDF when the report must be searchable; use XLSX for downstream analysis.*

**Expected result:** the Vector PDF contains readable, selectable numbers; the XLSX contains the matrix and table values.

**Common error / undo:** if export says there is no page, return to **Report** and click the report canvas. If the PDF looks blurry, you exported the raster PDF; repeat with **Export Page as Vector PDF…**.

## Checklist: you made it

- [ ] `FactLedger` (18 rows), `DimAccount` (6), and `DimCostCenter` (3) are imported.
- [ ] Two active `*:1` relationships connect the ledger to both dimensions.
- [ ] The four measures return 2,284,000 / 2,204,000 / 80,000 / 3.6.
- [ ] The page has cards, a cost-center matrix, and a six-account detail table.
- [ ] A Vector PDF and an XLSX workbook were exported.

## Optional challenge

Add a **Slicer** on `DimAccount[Category]` with the “Dropdown with search” presentation so reviewers can focus on Revenue, COGS, or OpEx. Then add a `Category` matrix row level above `AccountName` and check that subtotals update as you switch categories.

## Next tutorial

[08. Executive Finance & Variance BI](../08-executive-finance-bi/) — build an executive view with budget variance, a waterfall bridge, and a trend.
