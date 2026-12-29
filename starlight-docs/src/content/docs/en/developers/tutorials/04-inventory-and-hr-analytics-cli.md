---
title: "CLI: 04. Inventory and HR Analytics"
description: Intermediate/advanced tutorial analyzing warehouse reorder alerts (IF, COUNTROWS, FILTER) and HR headcount, salary, and tenure (CALCULATE, AVERAGEX, DATEDIFF).
sidebar:
  label: "CLI: 04. Inventory & HR Analytics"
---

> **Developer tutorial (CLI automation).** This guide is for command-line automation with `prisma-cli`, `ravel`, and `etl-cli`. For guided tutorials using the Decode BI macOS app, see the [user tutorials](../../../tutorials/).

## Objective

Apply DAX conditional logic, iterator aggregations, `CALCULATE` filter predicates, and date difference calculations across two operational domains inside a single Prisma project:

1. **Warehouse Inventory**: calculate stock valuation, count SKUs below reorder threshold, handle `BLANK` counts cleanly, and generate reorder alert statuses using `IF`, `SUMX`, `COUNTROWS`, and `FILTER`.
2. **Human Resources**: compute active headcount, average active salary, and employee tenure in years and days using `CALCULATE`, `AVERAGE`, `AVERAGEX`, `DATEDIFF`, and `DATE`.

## Prerequisites

- Completed [03. ETL Data Preparation](../03-etl-data-preparation-cli/).
- Built `prisma-cli` binary at `./Applications/Prisma/target/debug/prisma-cli`.
- Scratch directory such as `/tmp/tutorial-04`.

## Data Used

This tutorial imports two datasets from [`../../datasets/`](/docs/bi/datasets/) into one Prisma project:

1. [`../../datasets/inventory.csv`](/docs/bi/datasets/inventory.csv) (8 rows): `Warehouse`, `SKU`, `OnHand`, `ReorderPoint`, `UnitCost`.
2. [`../../datasets/hr_employees.csv`](/docs/bi/datasets/hr_employees.csv) (8 rows): `EmpID`, `Department`, `HireDate`, `Salary`, `Active`.

## Step-by-Step Instructions

### Step 1: Initialize the Project and Import Both Datasets

```sh
rm -rf /tmp/tutorial-04 && mkdir -p /tmp/tutorial-04
./Applications/Prisma/target/debug/prisma-cli project init /tmp/tutorial-04/ops_proj --name "Operations and HR"
./Applications/Prisma/target/debug/prisma-cli import /tmp/tutorial-04/ops_proj csv Documentation/datasets/inventory.csv --table Inventory
./Applications/Prisma/target/debug/prisma-cli import /tmp/tutorial-04/ops_proj csv Documentation/datasets/hr_employees.csv --table Employees
```

### Step 2: Create Inventory Reorder Measures

```sh
./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula "SUM(Inventory[OnHand])" \
  --measure "Total Units On Hand" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula "SUMX(Inventory, Inventory[OnHand] * Inventory[UnitCost])" \
  --measure "Inventory Value" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula "COUNTROWS(FILTER(Inventory, Inventory[OnHand] < Inventory[ReorderPoint]))" \
  --measure "SKUs Below Reorder" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula 'IF([SKUs Below Reorder] > 0, "REORDER REQUIRED", "OK")' \
  --measure "Reorder Status" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula "SUMX(FILTER(Inventory, Inventory[OnHand] < Inventory[ReorderPoint]), (Inventory[ReorderPoint] - Inventory[OnHand]) * Inventory[UnitCost])" \
  --measure "Reorder Replenishment Cost" \
  --json
```

Slice the inventory alerts by `Inventory[Warehouse]`:

```sh
./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --measure "SKUs Below Reorder" \
  --dimension "Inventory[Warehouse]" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --measure "Reorder Status" \
  --dimension "Inventory[Warehouse]" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --measure "Reorder Replenishment Cost" \
  --dimension "Inventory[Warehouse]" \
  --json
```

### Step 3: Create HR Headcount, Salary, and Tenure Measures

Evaluate active employee metrics as of `2025-12-31`:

```sh
./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula "CALCULATE(COUNTROWS(Employees), Employees[Active] = TRUE())" \
  --measure "Active Headcount" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula "CALCULATE(AVERAGE(Employees[Salary]), Employees[Active] = TRUE())" \
  --measure "Avg Active Salary" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula "AVERAGEX(FILTER(Employees, Employees[Active] = TRUE()), DATEDIFF(Employees[HireDate], DATE(2025, 12, 31), YEAR))" \
  --measure "Avg Tenure Years" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula "AVERAGEX(FILTER(Employees, Employees[Active] = TRUE()), DATEDIFF(Employees[HireDate], DATE(2025, 12, 31), DAY))" \
  --measure "Avg Tenure Days" \
  --json
```

Slice the HR metrics by `Employees[Department]`:

```sh
./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --measure "Active Headcount" \
  --dimension "Employees[Department]" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --measure "Avg Active Salary" \
  --dimension "Employees[Department]" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --measure "Avg Tenure Years" \
  --dimension "Employees[Department]" \
  --json
```

## DAX Expressions

```dax
// Inventory measures
Total Units On Hand = SUM(Inventory[OnHand])

Inventory Value = SUMX(Inventory, Inventory[OnHand] * Inventory[UnitCost])

SKUs Below Reorder =
COUNTROWS(FILTER(Inventory, Inventory[OnHand] < Inventory[ReorderPoint]))

Reorder Status = IF([SKUs Below Reorder] > 0, "REORDER REQUIRED", "OK")

Reorder Replenishment Cost =
SUMX(
    FILTER(Inventory, Inventory[OnHand] < Inventory[ReorderPoint]),
    (Inventory[ReorderPoint] - Inventory[OnHand]) * Inventory[UnitCost]
)

// HR measures
Active Headcount = CALCULATE(COUNTROWS(Employees), Employees[Active] = TRUE())

Avg Active Salary = CALCULATE(AVERAGE(Employees[Salary]), Employees[Active] = TRUE())

Avg Tenure Years =
AVERAGEX(
    FILTER(Employees, Employees[Active] = TRUE()),
    DATEDIFF(Employees[HireDate], DATE(2025, 12, 31), YEAR)
)

Avg Tenure Days =
AVERAGEX(
    FILTER(Employees, Employees[Active] = TRUE()),
    DATEDIFF(Employees[HireDate], DATE(2025, 12, 31), DAY)
)
```

## Expected Results

### Inventory Overall & By `Inventory[Warehouse]`

Overall totals:
- `Total Units On Hand`: `195`
- `Inventory Value`: `4467.5`
- `SKUs Below Reorder`: `3`
- `Reorder Status`: `"REORDER REQUIRED"`
- `Reorder Replenishment Cost`: `1130`

By warehouse:

| Warehouse | `SKUs Below Reorder` | `Reorder Status` | `Reorder Replenishment Cost` |
|---|---:|---|---:|
| `North` | `2` | `REORDER REQUIRED` | `970` |
| `South` | `BLANK` | `OK` | `BLANK` |
| `West` | `1` | `REORDER REQUIRED` | `160` |

### HR Overall & By `Employees[Department]`

Overall active totals (7 of 8 employees; `E04` in `Sales` has `Active = false`):
- `Active Headcount`: `7`
- `Avg Active Salary`: `81142.85714285714`
- `Avg Tenure Years`: `3.2857142857142856`
- `Avg Tenure Days`: `1415.2857142857142`

By department:

| Department | `Active Headcount` | `Avg Active Salary` | `Avg Tenure Years` | `Avg Tenure Days` |
|---|---:|---:|---:|---:|
| `Engineering` | `3` | `91333.33333333333` | `2.3333333333333335` | `1129.3333333333333` |
| `Finance` | `2` | `79000` | `3.5` | `1544.5` |
| `Operations` | `1` | `64000` | `4` | `1553` |
| `Sales` | `1` | `72000` | `5` | `1877` |

## Explanation of Results

- **Why `South` returns `BLANK` instead of `0` in `SKUs Below Reorder`**: All three SKUs in `South` (`SKU-100`: `30 >= 20`, `SKU-200`: `25 >= 15`, `SKU-400`: `60 >= 25`) are healthy, so `FILTER(...)` returns an empty table. In DAX, `COUNTROWS` over an empty table returns `BLANK`. Inside `IF([SKUs Below Reorder] > 0, ...)`, `BLANK > 0` evaluates to `FALSE`, so `Reorder Status` returns `"OK"`. If you want `0` instead of `BLANK`, add `+ 0` (`COUNTROWS(...) + 0`).
- **Replenishment cost breakdown**: `North` needs `(15 - 12) * 40 = 120` for `SKU-200` plus `(10 - 0) * 85 = 850` for `SKU-300` (`970` total). `West` needs `(25 - 5) * 8 = 160` for `SKU-400`.
- **Year boundary semantics of `DATEDIFF(..., YEAR)`**: `DATEDIFF(start, end, YEAR)` counts calendar year boundaries crossed rather than fractional 365-day years. For example, `E08` hired on `2025-01-08` has `DATEDIFF(2025-01-08, 2025-12-31, YEAR) = 0`, whereas `DATEDIFF(..., DAY) = 357`. That is why `Engineering` averages `(4 + 3 + 0) / 3 = 2.333...` calendar years (`1129.33` days).

## Common Errors

1. **Passing a string literal `"DAY"` or `"YEAR"` to `DATEDIFF`**: In DAX, the third argument of `DATEDIFF` is an unquoted interval keyword (`DAY`, `MONTH`, `QUARTER`, `YEAR`), not a string. Passing `"YEAR"` fails with `DATEDIFF interval must be the literal DAY, MONTH, QUARTER, or YEAR`.
2. **Expecting `COUNTROWS(FILTER(...))` to return `0` on empty matches**: As observed for `South`, `COUNTROWS` on an empty filtered table yields `BLANK`. Append `+ 0` when a numeric zero is required for display or downstream arithmetic.
3. **Forgetting `TRUE()` for boolean predicates**: `Employees[Active]` is imported as a boolean column (`true`/`false`), so compare against `TRUE()` rather than `"true"`.

## Additional Exercises

1. Add `+ 0` to `SKUs Below Reorder` (`COUNTROWS(FILTER(Inventory, Inventory[OnHand] < Inventory[ReorderPoint])) + 0`) and confirm `South` returns `"0"`.
2. Compute `Total Active Payroll = CALCULATE(SUM(Employees[Salary]), Employees[Active] = TRUE())` and verify the overall total is `568000`.
3. Compute `Inactive Headcount = CALCULATE(COUNTROWS(Employees), Employees[Active] = FALSE())` and verify it returns `1` (`Sales`).

Next tutorial: [05. Time Series and DAX Queries](../05-time-series-and-dax-cli/).
