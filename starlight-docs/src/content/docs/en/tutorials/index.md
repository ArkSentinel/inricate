---
title: Guided Tutorials
description: Step-by-step Decode BI tutorials with practice datasets, exact UI labels, macOS screenshots, expected results, and platform notes for Windows (Microsoft Store coming soon).
sidebar:
  label: Overview
---

These tutorials walk you through building real reports and models in the **Decode BI desktop app** on macOS—no terminal or scripting required. Windows is coming soon to Microsoft Store; the tutorial steps, screenshots and key labels here are from the macOS app, and Windows shortcut/platform differences are summarized in [Platforms and Windows Installation](../decode-bi/platforms/). Each tutorial lists the level, estimated time, dataset, concrete UI actions, screenshots, expected results, and a final checklist.

Decode BI is a local-first, paid desktop app sold as a one-time purchase of USD 19.99 on the Mac App Store and Microsoft Store (no subscription or in-app purchases). Both store releases are coming soon; when available, install it from your store and follow these guides in order.

![Decode BI report workspace with a finished page](/docs/bi/images/docs/report-en.webp)

*The tutorials take you from an empty project to a shareable report page.*

## Learning path

```mermaid
flowchart LR
    T1["01. First Report"] --> T2["02. Sales Star Schema"]
    T2 --> T3["03. DataPrep"]
    T3 --> T4["04. Inventory & HR"]
    T3 --> T5["05. Time & DAX"]
    T5 --> T6["06. Operational Dashboard"]
    T4 --> T7["07. Tabular Reporting"]
    T6 --> T8["08. Executive Finance"]
    T7 --> T9["09. Sales Funnel & Territories"]
```

## Getting started

| Tutorial | Level | Time | What you will achieve | Dataset |
|---|---|---|---|---|
| [01. Your First Report in 15 Minutes](01-first-project-financial/) | Beginner | 15 min | Create a project, import a CSV, add 3 DAX measures, build a card + column chart, save, export PDF | [`financial_sample.csv`](/docs/bi/datasets/financial_sample.csv) |
| [02. Sales Star Schema](02-sales-star-schema/) | Beginner–Intermediate | 25 min | Relate two tables `*:1`, mark a date table, write `CALCULATE`/`DIVIDE` measures, add slicers | [`sales.csv`](/docs/bi/datasets/sales.csv), [`products.csv`](/docs/bi/datasets/products.csv) |
| [03. Clean and Combine Data with DataPrep](03-etl-data-preparation/) | Intermediate | 20–25 min | Filter, cast, add a custom column, join two queries, preview, and load to the model | [`sales.csv`](/docs/bi/datasets/sales.csv), [`products.csv`](/docs/bi/datasets/products.csv) |

## Reports and dashboards

| Tutorial | Level | Time | What you will achieve | Dataset |
|---|---|---|---|---|
| [04. Inventory and HR with Matrices and YTD](04-inventory-and-hr-analytics/) | Intermediate | 30 min | Build a matrix with totals and subtotals, conditional and HR measures, and preview role security | [`inventory.csv`](/docs/bi/datasets/inventory.csv), [`hr_employees.csv`](/docs/bi/datasets/hr_employees.csv) |
| [06. Operational Reporting Dashboard (Call Center & SLA)](06-operational-reporting-dashboard/) | Intermediate | 35–40 min | Star schema of 3 tables, SLA/abandon measures, KPI cards, agent table, sentiment donut | Three inline CSVs included in the tutorial |
| [07. Tabular & Matrix Reporting (P&L and General Ledger)](07-tabular-reporting/) | Intermediate | 25–30 min | Actual vs Budget measures, cost-center matrix, account table, Vector PDF and Excel export | Three inline CSVs included in the tutorial |

## Advanced and demo

| Tutorial | Level | Time | What you will achieve | Dataset |
|---|---|---|---|---|
| [05. Time Intelligence with DAX](05-time-series-and-dax-queries/) | Advanced | 30 min | Mark a date table, write `TOTALYTD` and `SAMEPERIODLASTYEAR` measures, run DAX queries in the Query view | [`financial_sample.csv`](/docs/bi/datasets/financial_sample.csv) |
| [08. Executive Finance & Variance BI (Waterfall & Trend)](08-executive-finance-bi/) | Intermediate | 25 min | Revenue/Budget/EBITDA cards, department variance, waterfall bridge, and monthly trend | Three inline CSVs included in the tutorial |
| [09. Sales Pipeline, Funnel & Territory Analytics](09-sales-funnel-territory/) | Intermediate | 25 min | Four-table star schema, conversion funnel, product treemap, territory bars, and cross-filtering | Four inline CSVs included in the tutorial |

## Practice data

All datasets are small, deterministic, synthetic CSVs with no personal data. Download them before starting:

| Dataset | Domain | Rows | Used in |
|---|---|---|---|
| [`financial_sample.csv`](/docs/bi/datasets/financial_sample.csv) | Finance | 12 | 01, 05 |
| [`sales.csv`](/docs/bi/datasets/sales.csv) | Retail sales | 10 | 02, 03 |
| [`products.csv`](/docs/bi/datasets/products.csv) | Product catalog | 6 | 02, 03 |
| [`inventory.csv`](/docs/bi/datasets/inventory.csv) | Operations | 8 | 04 |
| [`hr_employees.csv`](/docs/bi/datasets/hr_employees.csv) | Human resources | 8 | 04 |

Tutorials 06–09 embed their smaller practice files directly in the page so you can save them next to the other CSVs.

## What you need

- A Mac with macOS 14.0+ (Apple Silicon) and Decode BI installed from the Mac App Store (coming soon), or a Windows 10 (build 19041)+ / Windows 11 x64 PC with Decode BI installed from Microsoft Store (coming soon). Both stores: USD 19.99 one-time purchase.
- The dataset files for the tutorial you want to follow.
- No account, cloud connection, or internet access is required to work with your data.

## For developers

Looking for command-line automation? The developer CLI tutorials are documented under **Developers**—start with the CLI Automation Tutorials below:

- [CLI Automation Tutorials](../developers/tutorials/)
- [Developer Reference](../developers/)
- [Glossary](../glossary/)

## Found a mismatch?

If a button label or result differs from your build, note your Decode BI version and the exact step. Tutorials are tested against the candidate Mac App Store build before each release; the Windows build is pending Microsoft Store publication, so Windows menu labels may differ (see [Platforms and Windows Installation](../decode-bi/platforms/)).
