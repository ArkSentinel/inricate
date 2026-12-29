---
title: "08. Executive Finance & Variance BI (Waterfall & Trend)"
description: Build an executive finance dashboard in Decode BI with Revenue vs Budget, EBITDA and margin, a department comparison, a waterfall bridge, and a monthly trend.
sidebar:
  label: "08. Executive Finance (25 min)"
---

| Level | Estimated time | Requirements | Final result |
|---|---|---|---|
| Intermediate | 25 min | Decode BI open; three CSV files created from the data below | An executive page with Revenue/Budget/EBITDA cards, department variance columns, a waterfall bridge, and a monthly trend |

**Prerequisites:** you can create relationships, measures, and basic visuals (see [02. Sales Star Schema](../02-sales-star-schema/)).

**What you will build:** an executive summary that answers whether the quarter beat budget, which departments drove revenue, how EBITDA margin evolved, and which bridge items explain the change in operating result.

## Dataset

Save these synthetic CSVs in one folder:

**`DimDepartment.csv`**

```csv
DeptID,Department,Division
D1,Enterprise Cloud,Platform
D2,Analytics Suite,Applications
D3,Professional Services,Services
D4,Support & Success,Customer
```

**`DimBridge.csv`**

```csv
StepOrder,BridgeItem
1,Gross Revenue
2,Cloud Hosting
3,R&D Engineering
4,Go-To-Market
5,G&A Overhead
```

**`FactFinance.csv`**

```csv
TxnID,DeptID,Month,Revenue,Budget,EBITDA,BridgeItem,BridgeDelta
T01,D1,2026-01,240000,225000,72000,Gross Revenue,680000
T02,D2,2026-01,195000,190000,58000,Cloud Hosting,-125000
T03,D3,2026-01,135000,130000,27000,R&D Engineering,-165000
T04,D4,2026-01,110000,105000,31000,Go-To-Market,-130000
T05,D1,2026-02,265000,245000,82000,G&A Overhead,-72000
T06,D2,2026-02,210000,200000,64000,Gross Revenue,120000
T07,D3,2026-02,142000,135000,29000,Cloud Hosting,-22000
T08,D4,2026-02,118000,110000,34000,R&D Engineering,-28000
T09,D1,2026-03,295000,270000,94000,Go-To-Market,-24000
T10,D2,2026-03,228000,215000,71000,G&A Overhead,-14000
T11,D3,2026-03,155000,145000,33000,Gross Revenue,140000
T12,D4,2026-03,125000,115000,36000,Cloud Hosting,-18000
```

| Table | Column | Type | Example |
|---|---|---|---|
| `FactFinance` | `TxnID`, `DeptID`, `Month`, `BridgeItem` | Text | `T01`, `D1`, `2026-01`, `Gross Revenue` |
| `FactFinance` | `Revenue`, `Budget`, `EBITDA`, `BridgeDelta` | Number | `240000`, `225000`, `72000`, `680000` |
| `DimDepartment` | `DeptID`, `Department`, `Division` | Text | `D1`, `Enterprise Cloud`, `Platform` |
| `DimBridge` | `StepOrder`, `BridgeItem` | Number / Text | `1`, `Gross Revenue` |

## Steps

1. [Create the project and import all three tables](#step-1)
2. [Relate finance to departments and bridge items](#step-2)
3. [Create executive measures](#step-3)
4. [Build the executive page](#step-4)
5. [Save and export for the leadership pack](#step-5)

<a id="step-1"></a>
### Step 1: Create the project and import all three tables

**Goal:** load the finance facts and both dimensions.

1. Choose **File > New Project…** (`⌘N`), name it `ExecutiveFinance`, and click **Create**.
2. Use **Home > Get data > CSV** to import `FactFinance.csv` as `FactFinance`, `DimDepartment.csv` as `DimDepartment`, and `DimBridge.csv` as `DimBridge`.

**Expected result:** `FactFinance` has 12 rows, `DimDepartment` 4, and `DimBridge` 5.

**Common error / undo:** if the `Month` column is parsed as a date instead of text, that is fine for measures; if `Month` is not offered as a chart category later, use a table instead of a line chart or create a text month label in DataPrep. Remove a misnamed table from **Model** and re-import it.

<a id="step-2"></a>
### Step 2: Relate finance to departments and bridge items

**Goal:** create `*:1` relationships.

1. In **Model**, create `FactFinance[DeptID] *:1 DimDepartment[DeptID]` with **+ Add relationship…** (or verify it after **Auto-detect**).
2. Create `FactFinance[BridgeItem] *:1 DimBridge[BridgeItem]`.
3. Confirm both edges are Active.

![Model diagram with FactFinance related to DimDepartment and DimBridge](/docs/bi/images/docs/model-en.webp)

*Figure 1. Both relationships are active `*:1` edges from the fact table to the dimensions.*

**Expected result:** 3 tables, 2 relationships, 0 measures.

**Common error / undo:** `DimBridge[BridgeItem]` must contain unique values; if a duplicate-key warning appears, check the CSV for repeated bridge item names. Remove an incorrect edge from its Properties pane.

<a id="step-3"></a>
### Step 3: Create executive measures

**Goal:** define revenue, budget, EBITDA, margin, and bridge impact.

In **Model**, create these measures with **New measure**:

```dax
Revenue = SUM('FactFinance'[Revenue])
```

```dax
Budget = SUM('FactFinance'[Budget])
```

```dax
EBITDA = SUM('FactFinance'[EBITDA])
```

```dax
EBITDA Margin % = ROUND(DIVIDE(SUM('FactFinance'[EBITDA]), SUM('FactFinance'[Revenue])) * 100, 1)
```

```dax
Bridge Impact = SUM('FactFinance'[BridgeDelta])
```

Use `#,##0` or `#,##0.00` for the money measures and `0.0` for `EBITDA Margin %`.

**Expected result:** with no filters, `Revenue` = 2,218,000, `Budget` = 2,085,000, `EBITDA` = 631,000, `EBITDA Margin %` = 28.4, and `Bridge Impact` = 342,000.

**Common error / undo:** if `EBITDA Margin %` shows 2844.0, remove the `* 100` from the formula or switch the format to a percentage string. Validate the formula before saving.

<a id="step-4"></a>
### Step 4: Build the executive page

**Goal:** arrange the executive dashboard with clear hierarchy.

1. Open **Report** and rename the page to `Executive Summary`.
2. Add four **Card** visuals across the top: `Revenue`, `Budget`, `EBITDA`, and `EBITDA Margin %`.
3. Add a **Clustered column chart** with **Category** `DimDepartment[Department]` and both measures `Revenue` and `Budget`.
4. Add a **Waterfall chart** with **Category** `DimBridge[BridgeItem]` and **Measure** `Bridge Impact`.
5. Add a **Line chart** with **Category** `FactFinance[Month]` and **Measure** `Revenue` (repeat with `EBITDA`, or use a **Table** by `Month` with `Revenue`, `Budget`, and `EBITDA` if your build does not offer `Month` as a category).
6. Add a **Slicer** on `DimDepartment[Department]` and test that all visuals update together.

![Executive dashboard with KPI cards, department columns, waterfall bridge, and monthly trend](/docs/bi/images/docs/visuals-en.webp)

*Figure 2. The executive page combines top-line KPIs, department variance, the bridge, and the monthly trend.*

**Expected result:** cards show 2,218,000 / 2,085,000 / 631,000 / 28.4. The department chart compares each unit's revenue with its budget. The waterfall shows the five bridge items with a net value of 342,000 (synthetic illustration, not a full accounting reconciliation).

**Common error / undo:** a waterfall needs exactly one measure; remove any second measure if the setup sheet refuses to place it. If a card has no value, its measure was not saved or was placed before validation; reconfigure it from the visual menu.

<a id="step-5"></a>
### Step 5: Save and export for the leadership pack

**Goal:** deliver the dashboard as a document.

1. Save with **File > Save** (`⌘S`).
2. Export with **File > Export Page as Vector PDF…** for the leadership pack, or **Export Workbook (XLSX)…** if the finance team wants the underlying numbers.
3. Verify the PDF includes the cards, chart, waterfall, and trend.

**Expected result:** an exported PDF with readable text and numbers, and optionally an XLSX with one sheet per queryable visual.

**Common error / undo:** if no page is exported, click the report canvas first. If the PDF text is blurry, use Vector PDF instead of the raster PDF.

## Checklist: you made it

- [ ] `FactFinance`, `DimDepartment`, and `DimBridge` are imported with exact names.
- [ ] Two active `*:1` relationships connect facts to both dimensions.
- [ ] The five measures return 2,218,000 / 2,085,000 / 631,000 / 28.4 / 342,000.
- [ ] The page has KPI cards, department columns, a waterfall, a monthly trend, and a department slicer.
- [ ] The page exports to Vector PDF.

## Optional challenge

Add a `Budget Variance = [Revenue] - [Budget]` measure and display it in a **Table** by department. Then in the Waterfall chart, set a custom title and confirm that positive and negative bridge items are sorted by `DimBridge[StepOrder]` in the underlying model data.

## Next tutorial

[09. Sales Pipeline, Funnel & Territory Analytics](../09-sales-funnel-territory/) — build a commercial pipeline dashboard with a funnel, treemap, and territory bars.
