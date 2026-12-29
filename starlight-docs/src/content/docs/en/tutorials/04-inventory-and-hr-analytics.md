---
title: "04. Inventory and HR with Matrices and YTD"
description: Import inventory.csv and hr_employees.csv, build a matrix with totals and subtotals, add conditional and HR DAX measures, and explore role-based security.
sidebar:
  label: "04. Inventory & HR (30 min)"
---

| Level | Estimated time | Requirements | Final result |
|---|---|---|---|
| Intermediate | 30 min | Decode BI open; both CSV files downloaded | An inventory matrix with totals and subtotals, HR headcount and YTD hire measures, and a preview of role-based filtering |

**Prerequisites:** you can import CSVs and create measures (see [01. Your First Report in 15 Minutes](../01-first-project-financial/)).

**What you will build:** a project with two independent operational tables. You will use a **Matrix** to see warehouse/SKU stock and its value with subtotals, measure employees and payroll by department, count hires year-to-date, and optionally create a security role to restrict HR rows.

## Dataset

Download both files (synthetic data):

- [`inventory.csv`](/docs/bi/datasets/inventory.csv) (8 rows)
- [`hr_employees.csv`](/docs/bi/datasets/hr_employees.csv) (8 rows)

| Table | Column | Type | Example |
|---|---|---|---|
| `Inventory` | `Warehouse` | Text | `North` |
| `Inventory` | `SKU` | Text | `SKU-100` |
| `Inventory` | `OnHand` | Number | `45` |
| `Inventory` | `ReorderPoint` | Number | `20` |
| `Inventory` | `UnitCost` | Number | `12.50` |
| `Employees` | `EmpID` | Text | `E01` |
| `Employees` | `Department` | Text | `Engineering` |
| `Employees` | `HireDate` | Date | `2021-03-15` |
| `Employees` | `Salary` | Number | `95000` |
| `Employees` | `Active` | Boolean | `true` |

## Steps

1. [Create the project and import both tables](#step-1)
2. [Create inventory measures](#step-2)
3. [Build the inventory matrix with subtotals](#step-3)
4. [Create HR measures and mark the date table](#step-4)
5. [Build the HR matrix and a YTD card](#step-5)
6. [Optional: restrict HR rows with a security role](#step-6)

<a id="step-1"></a>
### Step 1: Create the project and import both tables

**Goal:** load inventory and HR data into one project.

1. Choose **File > New Project…** (`⌘N`), name it `Inventory and HR`, and click **Create**.
2. Use **Home > Get data > CSV** to import `inventory.csv` as table `Inventory`.
3. Repeat to import `hr_employees.csv` as table `Employees`.

![Model view with the Inventory and Employees tables](/docs/bi/images/docs/model-en.webp)

*Figure 1. Both tables are independent; no relationship is needed for this tutorial.*

**Expected result:** `Inventory` (8 rows) and `Employees` (8 rows) appear in **Model**.

**Common error / undo:** if `Active` is imported as text, open the table in **Data** to inspect values; import the CSV again from the original file if a column is misread. Keep the table names exact (`Inventory`, `Employees`).

<a id="step-2"></a>
### Step 2: Create inventory measures

**Goal:** measure stock, value, and reorder risk.

In **Model**, create these measures with **New measure**:

```dax
Total On Hand = SUM('Inventory'[OnHand])
```

```dax
Inventory Value = SUMX('Inventory', 'Inventory'[OnHand] * 'Inventory'[UnitCost])
```

```dax
Reorder Lines = SUMX('Inventory', IF('Inventory'[OnHand] < 'Inventory'[ReorderPoint], 1, 0))
```

Use format `#,##0` for `Total On Hand` and `Reorder Lines`, and `#,##0.00` for `Inventory Value`.

![Measure editor showing the Inventory Value formula](/docs/bi/images/docs/measure-en.webp)

*Figure 2. `SUMX` evaluates each row before adding the results.*

**Expected result:** evaluated over all rows: `Total On Hand` = 195, `Inventory Value` = 4,467.50, and `Reorder Lines` = 3 (North SKU-200, North SKU-300, West SKU-400).

**Common error / undo:** `SUMX` needs the table name followed by the row expression; do not wrap the row reference in `SUM`. Edit the measure from the right-click menu if a validation error appears.

<a id="step-3"></a>
### Step 3: Build the inventory matrix with subtotals

**Goal:** display stock by warehouse and SKU with totals.

1. Switch to **Report** and make sure the page has a clear layout. Rename the page to `Inventory` (right-click the page tab and choose **Rename Page…**).
2. Add a **Matrix** visual.
3. In the matrix setup, add `Inventory[Warehouse]` and `Inventory[SKU]` to **Rows** and add the measures `Total On Hand`, `Inventory Value`, and `Reorder Lines` to **Values**.
4. Click **Place visual**.
5. Add a **Card** for `Reorder Lines` next to the matrix.

![Report page with an inventory matrix and subtotal rows](/docs/bi/images/docs/visuals-en.webp)

*Figure 3. The matrix shows one row per SKU, subtotals per warehouse, and a grand total.*

**Expected result:** the matrix totals at the bottom read 195 units, 4,467.50 value, and 3 reorder lines. Each warehouse group shows its own subtotal.

**Common error / undo:** if the matrix shows only one row per warehouse, check that both `Warehouse` and `SKU` were added as row keys in order. Use Undo (`⌘Z`) to remove a misconfigured matrix and place it again.

<a id="step-4"></a>
### Step 4: Create HR measures and mark the date table

**Goal:** measure headcount, active employees, payroll, and year-to-date hires.

1. In **Model**, right-click `Employees[HireDate]` and choose **Mark as Date Table**.
2. Create these measures:

```dax
Headcount = COUNTROWS('Employees')
```

```dax
Active Employees = CALCULATE(COUNTROWS('Employees'), 'Employees'[Active] = TRUE())
```

```dax
Payroll = SUM('Employees'[Salary])
```

```dax
Average Salary = AVERAGE('Employees'[Salary])
```

```dax
Hires YTD = TOTALYTD(COUNTROWS('Employees'), 'Employees'[HireDate])
```

Use `#,##0` for `Headcount` and `Active Employees`, and `#,##0.00` for `Payroll` and `Average Salary`.

**Expected result:** over all employees: `Headcount` = 8, `Active Employees` = 7, `Payroll` = 636,000, `Average Salary` = 79,500. `Hires YTD` = 1 (only E08 was hired in 2025, the latest year in the data).

**Common error / undo:** if `TOTALYTD` reports that it needs a date table, return to the first instruction and mark `Employees[HireDate]` as a date table. `CALCULATE` with `TRUE()` requires `Active` to be a boolean column.

<a id="step-5"></a>
### Step 5: Build the HR matrix and a YTD card

**Goal:** compare departments side by side.

1. Add a new report page with **New page** and rename it `People`.
2. Add a **Matrix** with `Employees[Department]` in **Rows** and `Headcount`, `Active Employees`, `Payroll`, and `Average Salary` in **Values**.
3. Add a **Card** with `Hires YTD`.
4. Click a department row in the matrix to verify that the card and the matrix totals recompute for that department.

![HR matrix with department totals and a YTD hires card](/docs/bi/images/docs/report-en.webp)

*Figure 4. Engineering has 3 employees; Sales and Finance have 2 each; Operations has 1.*

**Expected result:** the department rows show Engineering 3, Sales 2, Finance 2, Operations 1; the payroll total is 636,000.

**Common error / undo:** if `Active Employees` equals total headcount, check that the `Active` column has boolean values (`true`/`false`) and that the DAX literal is `TRUE()`.

<a id="step-6"></a>
### Step 6: Optional — restrict HR rows with a security role

**Goal:** preview row-level security for the HR table.

1. In **Model** view, click **Modeling...** to open the **Semantic Modeling** sheet.
2. Open the **Security Roles** tab. Enter **Role name** `SalesOnly`, choose `Employees` as the **RLS table**, and enter the **RLS filter expr** `[Department] = "Sales"`.
3. Click **Save Security Role**, then choose the role in **View as role** to preview it.
4. Open **Report** and check the `People` matrix: only Sales rows should remain.

![Semantic modeling sheet with a security role configured](/docs/bi/images/docs/governance-en.webp)

*Figure 5. Security roles filter rows for a preview; the definition stays inside the local project.*

**Expected result:** with the `SalesOnly` role active, `Headcount` shows 2 and the matrix only lists Sales.

**Common error / undo:** if the **Security Roles** tab is not available in your build, skip this step—the matrix and DAX work independently. To clear the preview, choose the unrestricted option in **View as role** or remove the role.

## Checklist: you made it

- [ ] `Inventory` and `Employees` are imported with 8 rows each.
- [ ] Inventory measures return 195 / 4,467.50 / 3.
- [ ] The inventory matrix shows SKU rows, warehouse subtotals, and a grand total.
- [ ] HR measures return 8 / 7 / 636,000 / 79,500 and `Hires YTD` = 1.
- [ ] The `People` page shows a department matrix and a YTD card.
- [ ] Optional security role preview works or is documented as unavailable in your build.

## Optional challenge

Add conditional formatting to the `Inventory Value` in the matrix: in the right pane, open the **Format** tab, find **Conditional formatting**, choose the target measure and a color-scale rule, and click **Add rule**. Then filter to rows below reorder point by sorting on `Reorder Lines` descending.

## Next tutorial

[05. Time Intelligence with DAX](../05-time-series-and-dax-queries/) — mark a date table, use `TOTALYTD` and `SAMEPERIODLASTYEAR`, and run DAX queries in the Query view.
