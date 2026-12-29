---
title: "05. Time Intelligence with DAX"
description: Mark a date table, build TOTALYTD and SAMEPERIODLASTYEAR measures, and evaluate monthly DAX queries in Decode BI's Query view.
sidebar:
  label: "05. Time & DAX (30 min)"
---

| Level | Estimated time | Requirements | Final result |
|---|---|---|---|
| Advanced | 30 min | Decode BI open; `financial_sample.csv` downloaded | Measures for YTD, prior-year comparison, and margin, plus verified DAX queries run in the Query view |

**Prerequisites:** you are comfortable with measures and `CALCULATE` (see [02. Sales Star Schema](../02-sales-star-schema/)).

**What you will build:** a small time-intelligence model on top of six months of 2025 financial data. You will mark a date table, write `TOTALYTD`, `SAMEPERIODLASTYEAR`, and `DIVIDE` measures, and run `EVALUATE` queries from the app's **Query** view.

## Dataset

Download [`financial_sample.csv`](/docs/bi/datasets/financial_sample.csv) (12 rows, monthly dates from `2025-01-01` to `2025-06-01`, synthetic data).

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

> **Data limit:** the sample covers only January–June 2025. `SAMEPERIODLASTYEAR` therefore returns blank because there are no 2024 dates. The tutorial explains how to verify the measure once prior-year rows exist.

## Steps

1. [Create the project and import the data](#step-1)
2. [Mark the date table](#step-2)
3. [Create base and time-intelligence measures](#step-3)
4. [Evaluate the measures in the Query view](#step-4)
5. [Add a report page with cards and a segment table](#step-5)

<a id="step-1"></a>
### Step 1: Create the project and import the data

**Goal:** load the financial sample into a new project.

1. Choose **File > New Project…** (`⌘N`), name it `Time Intelligence`, and click **Create**.
2. Use **Home > Get data > CSV** to import `financial_sample.csv` as `Financials`.
3. Confirm in **Model** that `Financials` has 12 rows and 8 columns.

![Model view with the Financials table and Date column](/docs/bi/images/docs/model-en.webp)

*Figure 1. The `Financials` table is loaded and ready to be marked as a date table.*

**Expected result:** one table, `Financials`, with a `Date` column.

**Common error / undo:** if the `Date` column arrives as text, open **Data** and inspect it, then re-import; DAX date functions need a real date column.

<a id="step-2"></a>
### Step 2: Mark the date table

**Goal:** enable time intelligence on the `Date` column.

1. In **Model**, right-click `Financials[Date]` and choose **Mark as Date Table**.
2. Confirm the banner “Marked Financials[Date] as the date table.”

**Expected result:** `Financials[Date]` is the active date table for time-intelligence functions.

**Common error / undo:** if `TOTALYTD` or `SAMEPERIODLASTYEAR` later fails with a date-table message, repeat this step. Marking another date column replaces the mark.

> **Best practice:** in production, use a dedicated continuous calendar table (one row per day). The tutorial marks the existing `Date` column because it is the quickest verified path with this sample.

<a id="step-3"></a>
### Step 3: Create base and time-intelligence measures

**Goal:** define the measures used in the queries and report.

In **Model**, create each measure with **New measure** and validate it:

```dax
Total Sales = SUM('Financials'[GrossSales])
```

```dax
Total Profit = SUM('Financials'[Profit])
```

```dax
Profit Margin % = DIVIDE([Total Profit], [Total Sales])
```

```dax
YTD Sales = TOTALYTD([Total Sales], 'Financials'[Date])
```

```dax
Prior Year Sales = CALCULATE([Total Sales], SAMEPERIODLASTYEAR('Financials'[Date]))
```

```dax
YoY Growth % = DIVIDE([Total Sales] - [Prior Year Sales], [Prior Year Sales])
```

Formats: `#,##0.00` for sales values, `0.0%` for percentages.

![Measure sheet with YTD Sales validated](/docs/bi/images/docs/measure-en.webp)

*Figure 2. Validate each time-intelligence measure before using it in a query or visual.*

**Expected result:** `Total Sales` = 45,000.00, `Total Profit` = 13,600.00, `Profit Margin %` = 30.2%, and `YTD Sales` = 45,000.00 at the end of June. `Prior Year Sales` and `YoY Growth %` are blank because the sample has no 2024 rows.

**Common error / undo:** if `YTD Sales` returns an error about the date table, return to step 2. If `Prior Year Sales` is blank, that is the expected result for this dataset—do not “fix” it by changing the DAX.

<a id="step-4"></a>
### Step 4: Evaluate the measures in the Query view

**Goal:** run DAX queries directly in the app.

1. Open **Query** in the left rail.
2. In the DAX query editor, replace the placeholder with:

   ```dax
   EVALUATE
   SUMMARIZECOLUMNS(
     'Financials'[Segment],
     "Total Sales", [Total Sales],
     "YTD Sales", [YTD Sales],
     "Profit Margin %", [Profit Margin %],
     "Prior Year Sales", [Prior Year Sales]
   )
   ```

3. Click **Run**. The results grid shows one row per segment with the measure columns.
4. Run a second query to check grand totals:

   ```dax
   EVALUATE
   ROW(
     "Total Sales", [Total Sales],
     "YTD Sales", [YTD Sales],
     "Profit Margin %", [Profit Margin %],
     "YoY Growth %", [YoY Growth %]
   )
   ```

![Query view with SUMMARIZECOLUMNS results by segment](/docs/bi/images/docs/workspace-en.webp)

*Figure 3. The Query view runs EVALUATE expressions against the local model and shows a result grid.*

**Expected result:** the segment query returns four rows; the totals row shows `Total Sales` 45,000 and `YTD Sales` 45,000. `Prior Year Sales` and `YoY Growth %` are blank, as explained above.

**Common error / undo:** a DAX error usually points to a measure that was not saved or a misspelled measure name; measure references use `[Measure Name]` without a table prefix. Clear the editor and paste the query again if needed.

<a id="step-5"></a>
### Step 5: Add a report page with cards and a segment table

**Goal:** present the validated measures in a report.

1. Switch to **Report** and add three **Card** visuals: `Total Sales`, `YTD Sales`, and `Profit Margin %`.
2. Add a **Table** visual with `Financials[Segment]` and the measures `Total Sales`, `YTD Sales`, and `Profit Margin %`.
3. Save the project with **File > Save** (`⌘S`).

![Report page with cards for sales, YTD sales, margin, and a segment table](/docs/bi/images/docs/report-en.webp)

*Figure 4. Cards summarize the measures; the table breaks them down by segment.*

**Expected result:** cards show 45,000.00 / 45,000.00 / 30.2%; the table has one row per segment with the same measures.

**Common error / undo:** the `Date` column is not offered as a chart category because visual grouping works on text columns. Use the **Query** view (step 4) or add a text period column in DataPrep if you need a monthly axis. Remove a card with Delete or Undo if you placed the wrong measure.

## Checklist: you made it

- [ ] `Financials[Date]` is marked as the date table.
- [ ] Six measures are saved, including `YTD Sales`, `Prior Year Sales`, and `YoY Growth %`.
- [ ] The Query view runs the `SUMMARIZECOLUMNS` query and returns four segment rows.
- [ ] The report shows cards and a segment table.
- [ ] You can explain why `Prior Year Sales` is blank with this dataset.

## Optional challenge

Add a 2024 version of the file with the same columns (for example, six monthly rows dated in 2024), append or import it as `Financials2024`, update the `Total Sales` measure to aggregate both tables, and rerun the Query view. `Prior Year Sales` and `YoY Growth %` should now return values for the overlapping months. If you prefer a visual, create a `Month Name` text column in DataPrep with **Date Extract** and use it on a **Line chart**.

## Next tutorial

[06. Operational Reporting Dashboard](../06-operational-reporting-dashboard/) — build a multi-table operations dashboard with SLA and abandon-rate measures.
