---
title: "CLI: 01. First Project: Financial Sample"
description: Beginner tutorial creating a Prisma project from financial_sample.csv, adding DAX measures, running segmented queries, and exporting CSV and PDF.
sidebar:
  label: "CLI: 01. First Project (Financial)"
---

> **Developer tutorial (CLI automation).** This guide is for command-line automation with `prisma-cli`, `ravel`, and `etl-cli`. For guided tutorials using the Decode BI macOS app, see the [user tutorials](../../../tutorials/).

## Objective

Create your first Prisma project from the command line using `prisma-cli`, import a CSV dataset, define core financial DAX measures (`Total Sales`, `Total Profit`, `Profit Margin`), evaluate those measures overall and by business segment, and export results to CSV and PDF.

## Prerequisites

- Working directory set to the workspace root (`inricate/`).
- Built `prisma-cli` binary at `./Applications/Prisma/target/debug/prisma-cli` (or `prisma-cli` on `PATH`).
- Write access to a scratch directory such as `/tmp/tutorial-01`.

## Data Used

This tutorial uses [`../../datasets/financial_sample.csv`](/docs/bi/datasets/financial_sample.csv) (12 rows, 8 columns covering January through June 2025 across four segments and four countries):

| Column | Type | Sample Value |
|---|---|---|
| `Segment` | Text | `Government` |
| `Country` | Text | `Canada` |
| `Product` | Text | `Velo` |
| `Date` | Date | `2025-01-01` |
| `UnitsSold` | Numeric | `100` |
| `GrossSales` | Numeric | `2000.00` |
| `COGS` | Numeric | `1000.00` |
| `Profit` | Numeric | `1000.00` |

## Step-by-Step Instructions

### Step 1: Initialize the Project

Create a clean workspace and initialize a new Prisma project bundle:

```sh
rm -rf /tmp/tutorial-01 && mkdir -p /tmp/tutorial-01
./Applications/Prisma/target/debug/prisma-cli project init /tmp/tutorial-01/fin_proj --name "Financial Analysis"
```

Expected output:

```text
initialized /tmp/tutorial-01/fin_proj
```

### Step 2: Import the CSV Dataset

Import `financial_sample.csv` into a table named `Financials`:

```sh
./Applications/Prisma/target/debug/prisma-cli import /tmp/tutorial-01/fin_proj csv Documentation/datasets/financial_sample.csv --table Financials
```

Expected output:

```text
imported Financials (12 rows)
```

### Step 3: Define and Evaluate Core Measures

`prisma-cli query` accepts `--formula` together with `--measure`. When the named measure does not yet exist in the semantic model, `prisma-cli` registers it, saves the project, and evaluates it immediately.

```sh
./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-01/fin_proj \
  --formula "SUM(Financials[GrossSales])" \
  --measure "Total Sales" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-01/fin_proj \
  --formula "SUM(Financials[Profit])" \
  --measure "Total Profit" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-01/fin_proj \
  --formula "DIVIDE([Total Profit], [Total Sales])" \
  --measure "Profit Margin" \
  --json
```

### Step 4: Slice Measures by Segment

Once the measures are saved in the model, evaluate them across `Financials[Segment]` using `--dimension`:

```sh
./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-01/fin_proj \
  --measure "Total Sales" \
  --dimension "Financials[Segment]" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-01/fin_proj \
  --measure "Profit Margin" \
  --dimension "Financials[Segment]" \
  --json
```

### Step 5: Export Table Data (CSV) and Report Page (PDF)

Export the `Financials` table as CSV and render the default report page (`page-1`) as PDF:

```sh
./Applications/Prisma/target/debug/prisma-cli export /tmp/tutorial-01/fin_proj \
  --format csv \
  --table Financials \
  --out /tmp/tutorial-01/financials_out.csv

./Applications/Prisma/target/debug/prisma-cli export /tmp/tutorial-01/fin_proj \
  --format pdf \
  --out /tmp/tutorial-01/report.pdf
```

You can also inspect the resulting project metadata at any time:

```sh
./Applications/Prisma/target/debug/prisma-cli project info /tmp/tutorial-01/fin_proj --json
```

For an automated single-script version of these steps, run [`examples/cli/prisma_financial_workflow.sh`](/docs/bi/examples/cli/prisma_financial_workflow.sh).

## DAX Expressions

```dax
Total Sales = SUM(Financials[GrossSales])

Total Profit = SUM(Financials[Profit])

Profit Margin = DIVIDE([Total Profit], [Total Sales])
```

## Expected Results

### Overall Totals

| Measure | JSON Value | Formatted |
|---|---|---|
| `Total Sales` | `45000` | `45,000.00` |
| `Total Profit` | `13600` | `13,600.00` |
| `Profit Margin` | `0.3022222222222222` | `30.22%` |

### Breakdown by `Financials[Segment]`

| Segment | `Total Sales` | `Total Profit` | `Profit Margin` |
|---|---:|---:|---:|
| `Enterprise` | `22500` | `4500` | `0.2` (20.00%) |
| `Government` | `9600` | `4500` | `0.46875` (46.88%) |
| `Midmarket` | `7200` | `2700` | `0.375` (37.50%) |
| `Small Business` | `5700` | `1900` | `0.3333333333333333` (33.33%) |

### Export Outputs

- `/tmp/tutorial-01/financials_out.csv` contains the 12 rows of `Financials`.
- `/tmp/tutorial-01/report.pdf` is generated for the project's default `page-1`.

## Explanation of Results

- `SUM(Financials[GrossSales])` aggregates all 12 rows (`2000 + 3000 + 3000 + 6250 + 2400 + 1800 + 1800 + 7500 + 3300 + 2800 + 2400 + 8750 = 45000`).
- `SUM(Financials[Profit])` aggregates profit across the same 12 rows (`13600`).
- `DIVIDE([Total Profit], [Total Sales])` safely divides profit by sales (`13600 / 45000 = 0.302222...`) and returns `BLANK()` instead of an error if the denominator ever evaluates to zero.
- When `--dimension "Financials[Segment]"` is supplied, Ravel creates a filter context for each distinct segment value before evaluating `[Total Sales]` and `[Profit Margin]`. Notice that `Enterprise` generates half of total revenue (`22500` of `45000`), while `Government` delivers the highest profit margin (`46.875%`).

## Common Errors

1. **Overwriting an existing export without `--overwrite`**: Running `prisma-cli export` to a path that already exists fails with `output file ... already exists; pass --overwrite to replace it`. Add `--overwrite` when re-running exports.
2. **Omitting `--table` on CSV export**: Running `prisma-cli export ... --format csv --out file.csv` without `--table <name>` or `--visual <id>` fails with `csv export requires --table <name> or --visual <id>`.
3. **Referencing a measure before creating it**: Calling `--measure "Profit Margin"` without first running `--formula` (or registering the measure) fails with `unknown measure`.
4. **Malformed dimension syntax**: `--dimension` requires `Table[Column]` syntax (for example `Financials[Segment]`). Passing just `Segment` fails with `dimension must be Table[Column]`.

## Additional Exercises

1. Slice `Total Sales` and `Total Profit` by `Financials[Country]` using `--dimension "Financials[Country]"`. Verify that `Canada` totals `15750` in sales and `4750` in profit.
2. Add a measure `Total COGS = SUM(Financials[COGS])` and verify that `[Total Sales] - [Total COGS]` equals `[Total Profit]` (`31400` COGS).
3. Create a CAS snapshot of your project using `prisma-cli snapshot /tmp/tutorial-01/fin_proj --message "Baseline financial model" --json`.

Next tutorial: [02. Sales and Products Star Schema](../02-sales-star-schema-cli/).
