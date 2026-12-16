---
title: Progressive Tutorials
description: Guided, reproducible tutorials from beginner to advanced using Prisma, Ravel, and ETL with deterministic datasets.
sidebar:
  label: Overview
---

This tutorial track takes you from your first single-table `prisma-cli` project to multi-table star schemas, ETL transformation pipelines, operational analytics, and `DEFINE` / `EVALUATE` analytical DAX queries in Ravel.

Every command, formula, and expected output in these tutorials has been executed against the synthetic datasets in `datasets/README/` and the binaries in this workspace.

## Learning Path

```mermaid
flowchart LR
    T1["01. First Project<br/>(Beginner)"] --> T2["02. Star Schema<br/>(Intermediate)"]
    T2 --> T3["03. ETL Preparation<br/>(Intermediate)"]
    T3 --> T4["04. Inventory & HR<br/>(Intermediate/Advanced)"]
    T4 --> T5["05. Time Series & DAX Queries<br/>(Advanced)"]
    T5 --> T6["06. Operational Control<br/>(SLA Dashboard)"]
```

| Tutorial | Level | Primary Tools | Core Concepts |
|---|---|---|---|
| [01. First Project: Financial Sample](01-first-project-financial/) | Beginner | `prisma-cli` | Project init, CSV import, scalar measures (`SUM`, `DIVIDE`), dimensional queries, CSV/PDF export |
| [02. Sales & Products Star Schema](02-sales-star-schema/) | Intermediate | `ravel` | 1:N relationships, `RELATED`, `SUMX`, `CALCULATE`, `DIVIDE`, grouped evaluation |
| [03. ETL Data Preparation](03-etl-data-preparation/) | Intermediate | `etl-cli`, `prisma-cli`, `etl-transform` | CLI Parquet pipelines, Power Query M (`let/in`, `Table.SelectRows`, `Table.AddColumn`, `Table.Group`), `TransformOp` JSON |
| [04. Inventory & HR Analytics](04-inventory-and-hr-analytics/) | Intermediate / Advanced | `prisma-cli` | Conditional alerts (`IF`, `COUNTROWS`, `FILTER`), `BLANK` coercion, `CALCULATE`, `AVERAGEX`, `DATEDIFF` |
| [05. Time Series & DAX Queries](05-time-series-and-dax-queries/) | Advanced | `etl-cli`, `ravel --query` | Typed Parquet dates, `DEFINE`, `MEASURE`, `VAR`, `EVALUATE`, `SUMMARIZECOLUMNS`, `DATE`, `EOMONTH`, `ORDER BY` |
| [06. Operational Reporting Dashboard (Call Center & SLA)](06-operational-reporting-dashboard/) | Intermediate / Operational | `Decode BI` (GUI) | 3-table Star Schema (`FactCalls`, `DimAgent`, `DimQueue`), KPI cards, hourly SLA column chart, agent performance table, CSAT donut with centered Total |
| [07. Tabular & Matrix Reporting (P&L and General Ledger)](07-tabular-reporting/) | Intermediate / Finance | `Decode BI` (GUI) | Cost-center matrix, detailed ledger table, A4/Letter paginated setup, vector PDF and Excel export |
| [08. Executive Finance & Variance BI](08-executive-finance-bi/) | Intermediate / Executive | `Decode BI` (GUI) | KPIs with budget target delta (`↑`), Actual vs Budget columns, monthly trend, and P&L Waterfall bridge |
| [09. Sales Pipeline, Funnel & Territory Analytics](09-sales-funnel-territory/) | Intermediate / Sales | `Decode BI` (GUI) | 4-table Star Schema, conversion Funnel, product-line Treemap, and regional Bar chart |

## Datasets Overview

All tutorials use the small, deterministic, synthetic CSV files in `datasets/README/`:

| Dataset | Domain | Rows | Columns | Used In |
|---|---|---|---|---|
| `datasets/financial_sample.csv` | Finance | 12 | `Segment`, `Country`, `Product`, `Date`, `UnitsSold`, `GrossSales`, `COGS`, `Profit` | Tutorials 01, 05 |
| `datasets/products.csv` | Retail | 6 | `ProductID`, `ProductName`, `Category`, `UnitPrice` | Tutorial 02 |
| `datasets/sales.csv` | Retail | 10 | `SaleID`, `OrderDate`, `ProductID`, `Quantity`, `Discount`, `Amount` | Tutorials 02, 03 |
| `datasets/inventory.csv` | Operations | 8 | `Warehouse`, `SKU`, `OnHand`, `ReorderPoint`, `UnitCost` | Tutorial 04 |
| `datasets/hr_employees.csv` | Human Resources | 8 | `EmpID`, `Department`, `HireDate`, `Salary`, `Active` | Tutorial 04 |

## Runnable Companion Examples

Ready-to-run scripts and formula files accompanying these tutorials are stored in [`../../examples/`](../../examples/README/):

- [`basic_math.dax`](../../examples/dax/basic_math.dax): Standalone scalar DAX expression for `ravel`.
- [`financial_measures.dax`](../../examples/dax/financial_measures.dax): Multi-measure `DEFINE / EVALUATE` query for `ravel --query`.
- [`sales_cleanup.pq`](../../examples/m/sales_cleanup.pq): Power Query M script for the `etl-transform` M evaluator.
- [`prisma_financial_workflow.sh`](../../examples/cli/prisma_financial_workflow.sh): Complete shell workflow for Tutorial 01.

## Prerequisites Across All Tutorials

1. Run commands from the workspace root (`inricate/`).
2. Ensure the workspace CLI binaries are built or available on your `PATH`:
   - `prisma-cli` (`Applications/Prisma/target/debug/prisma-cli`)
   - `ravel` (`Engines/Ravel/target/debug/ravel`)
   - `etl-cli` (`Engines/ETL/target/debug/etl-cli`)
3. Use a temporary scratch directory (such as `/tmp/prisma-tutorials`) for generated projects, `.rvpm` containers, Parquet files, and exports so the repository stays clean.
