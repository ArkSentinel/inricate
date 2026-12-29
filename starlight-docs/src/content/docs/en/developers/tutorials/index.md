---
title: CLI Automation Tutorials
description: Hands-on command-line tutorials for automating Prisma projects with prisma-cli, ravel, and etl-cli.
sidebar:
  label: CLI Tutorials
---

These tutorials are for **developer automation** with the command-line tools in this workspace (`prisma-cli`, `ravel`, and `etl-cli`). They complement the reference documentation and are useful for scripts, batch pipelines, and continuous checks.

If you want to build reports in the **Decode BI macOS app** (no terminal required), start with the [user tutorials](../../tutorials/) instead.

> **Scope note:** these guides assume a source checkout with the workspace binaries built under `Applications/Prisma/target/debug/` and `Engines/*/target/debug/`. Every command and formula has been executed against the synthetic datasets in [`../../../datasets/`](/docs/bi/datasets/).

## CLI Tutorial Track

| Tutorial | Level | Main tools | Core concepts |
|---|---|---|---|
| [01. First Project with the CLI](01-first-project-cli/) | Beginner | `prisma-cli` | Project init, CSV import, scalar measures (`SUM`, `DIVIDE`), dimensional queries, CSV/PDF export |
| [02. Sales and Products Star Schema with the CLI](02-sales-star-schema-cli/) | Intermediate | `ravel` | 1:N relationships, `RELATED`, `SUMX`, `CALCULATE`, `DIVIDE`, grouped evaluation |
| [03. ETL Data Preparation with the CLI](03-etl-data-preparation-cli/) | Intermediate | `etl-cli`, `prisma-cli`, `etl-transform` | Parquet pipelines, Power Query M (`let`/`in`, `Table.SelectRows`, `Table.AddColumn`, `Table.Group`), `TransformOp` JSON |
| [04. Inventory and HR Analytics with the CLI](04-inventory-and-hr-analytics-cli/) | Intermediate / Advanced | `prisma-cli` | Conditional alerts (`IF`, `COUNTROWS`, `FILTER`), `BLANK` coercion, `CALCULATE`, `AVERAGEX`, `DATEDIFF` |
| [05. Time Series and DAX Queries with the CLI](05-time-series-and-dax-cli/) | Advanced | `etl-cli`, `ravel --query` | Typed Parquet dates, `DEFINE`, `MEASURE`, `VAR`, `EVALUATE`, `SUMMARIZECOLUMNS`, `DATE`, `EOMONTH`, `ORDER BY` |

```mermaid
flowchart LR
    C1["01. CLI First Project"] --> C2["02. CLI Star Schema"]
    C2 --> C3["03. CLI ETL"]
    C3 --> C4["04. CLI Inventory & HR"]
    C4 --> C5["05. CLI Time Series & DAX"]
```

## Datasets

All CLI tutorials use the synthetic datasets in [`../../../datasets/`](/docs/bi/datasets/):

| Dataset | Domain | Rows | Used in |
|---|---|---|---|
| [`financial_sample.csv`](/docs/bi/datasets/financial_sample.csv) | Finance | 12 | CLI 01, CLI 05 |
| [`products.csv`](/docs/bi/datasets/products.csv) | Retail | 6 | CLI 02 |
| [`sales.csv`](/docs/bi/datasets/sales.csv) | Retail | 10 | CLI 02, CLI 03 |
| [`inventory.csv`](/docs/bi/datasets/inventory.csv) | Operations | 8 | CLI 04 |
| [`hr_employees.csv`](/docs/bi/datasets/hr_employees.csv) | Human Resources | 8 | CLI 04 |

## Companion Files

- [`examples/dax/basic_math.dax`](/docs/bi/examples/dax/basic_math.dax): standalone scalar DAX expression for `ravel`.
- [`examples/dax/financial_measures.dax`](/docs/bi/examples/dax/financial_measures.dax): multi-measure `DEFINE / EVALUATE` query for `ravel --query`.
- [`examples/m/sales_cleanup.pq`](/docs/bi/examples/m/sales_cleanup.pq): Power Query M script for the `etl-transform` M evaluator.
- [`examples/cli/prisma_financial_workflow.sh`](/docs/bi/examples/cli/prisma_financial_workflow.sh): complete shell workflow for CLI tutorial 01.

## Related Reference

- [Developer Reference](../)
- [CLI Overview](../cli/)
- [prisma-cli Reference](../cli/prisma-cli/)
- [Command Registry](../command-registry/)
- [MCP Overview](../mcp/)
