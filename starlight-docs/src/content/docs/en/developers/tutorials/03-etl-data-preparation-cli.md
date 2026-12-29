---
title: "CLI: 03. ETL Data Preparation"
description: Intermediate tutorial building ETL pipelines with etl-cli, Power Query M (let/in, Table.SelectRows, Table.AddColumn, Table.Group), and TransformOp JSON in prisma-cli.
sidebar:
  label: "CLI: 03. ETL Data Preparation"
---

> **Developer tutorial (CLI automation).** This guide is for command-line automation with `prisma-cli`, `ravel`, and `etl-cli`. For guided tutorials using the Decode BI macOS app, see the [user tutorials](../../../tutorials/).

## Objective

Clean, filter, enrich, and aggregate raw CSV data before analytical modeling using three complementary tools in the ecosystem:

1. Standalone batch transformation to Parquet with `etl-cli`.
2. Declarative Power Query M scripts (`let ... in ...`, `Table.SelectRows`, `Table.AddColumn`, `Table.Group`) supported by `etl-transform`.
3. Typed `TransformOp` JSON pipelines applied inside a Prisma project with `prisma-cli transform`.

## Prerequisites

- Completed [02. Sales and Products Star Schema](../02-sales-star-schema-cli/).
- Built `etl-cli` (`./Engines/ETL/target/debug/etl-cli`) and `prisma-cli` (`./Applications/Prisma/target/debug/prisma-cli`).
- Scratch directory such as `/tmp/tutorial-03`.

## Data Used

This tutorial uses [`../../datasets/sales.csv`](/docs/bi/datasets/sales.csv) (10 rows, 6 columns: `SaleID`, `OrderDate`, `ProductID`, `Quantity`, `Discount`, `Amount`).

```mermaid
flowchart LR
    CSV["sales.csv<br/>(10 rows)"] --> F["Filter<br/>Amount >= 300<br/>(6 rows)"]
    F --> P["Project & Derive<br/>NetPerUnit = Amount / Quantity"]
    P --> G["GroupAggregate<br/>SUM(Amount) by ProductID<br/>(4 rows)"]
    G --> PQ["Parquet / Model Table"]
```

## Step-by-Step Instructions

### Part A: Standalone ETL Pipeline with `etl-cli`

Create `/tmp/tutorial-03` and run `etl-cli` to filter orders where `Amount >= 300`, project four columns, group by `ProductID`, sum `Amount` into `TotalAmount`, and write the result as Parquet:

```sh
rm -rf /tmp/tutorial-03 && mkdir -p /tmp/tutorial-03
./Engines/ETL/target/debug/etl-cli \
  Documentation/datasets/sales.csv \
  /tmp/tutorial-03/sales_agg.parquet \
  --filter Amount ge 300 \
  --project SaleID,ProductID,Quantity,Amount \
  --group-by ProductID \
  --agg sum Amount TotalAmount
```

### Part B: Power Query M Equivalent

The companion script [`examples/m/sales_cleanup.pq`](/docs/bi/examples/m/sales_cleanup.pq) expresses the same filtering, derived-column enrichment, and grouping logic in the Power Query M subset evaluated by `etl-transform` (`MContext::eval_script`). Note that M uses lazy `let ... in ...` bindings and explicit column types (`Int64.Type`, `Decimal.Type`) in `Table.Group`.

### Part C: Typed `TransformOp` JSON with `prisma-cli transform`

Inside a Prisma project, transform pipelines are persisted as typed `TransformOp` IR steps (`etl_transform::ir::TransformOp`). Initialize a project, import `sales.csv`, and apply three separate transform queries:

```sh
./Applications/Prisma/target/debug/prisma-cli project init /tmp/tutorial-03/proj --name "ETL Demo"
./Applications/Prisma/target/debug/prisma-cli import /tmp/tutorial-03/proj csv Documentation/datasets/sales.csv --table sales

# 1. FilterRows: keep orders with Amount >= 300.0
./Applications/Prisma/target/debug/prisma-cli transform \
  /tmp/tutorial-03/proj high_sales sales \
  '{"FilterRows":{"Ge":["Amount",{"Literal":{"Float64":300.0}}]}}' \
  --json

# 2. AddDerivedColumn: compute NetPerUnit = Amount / Quantity
./Applications/Prisma/target/debug/prisma-cli transform \
  /tmp/tutorial-03/proj sales_with_net sales \
  '{"AddDerivedColumn":{"output":{"id":"NetPerUnit","name":"NetPerUnit"},"expr":{"Binary":{"op":"Div","left":{"Column":"Amount"},"right":{"Column":"Quantity"}}}}}' \
  --json

# 3. GroupAggregate: total Amount by ProductID
./Applications/Prisma/target/debug/prisma-cli transform \
  /tmp/tutorial-03/proj sales_by_prod sales \
  '{"GroupAggregate":{"keys":["ProductID"],"aggs":[{"col":"Amount","func":"Sum","output":{"id":"TotalAmount","name":"TotalAmount"}}]}}' \
  --json
```

Verify the transformed `high_sales` table with a DAX query and export the derived/grouped tables to CSV:

```sh
./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-03/proj \
  --formula "SUM(high_sales[Amount])" \
  --measure "High Sales Total" \
  --json

./Applications/Prisma/target/debug/prisma-cli export /tmp/tutorial-03/proj \
  --format csv --table sales_with_net --out /tmp/tutorial-03/sales_with_net.csv --overwrite

./Applications/Prisma/target/debug/prisma-cli export /tmp/tutorial-03/proj \
  --format csv --table sales_by_prod --out /tmp/tutorial-03/sales_by_prod.csv --overwrite
```

## M Language Expression

```powerquery
let
    Sales = #table(
        {"SaleID", "OrderDate", "ProductID", "Quantity", "Discount", "Amount"},
        {
            {101, #date(2025, 1, 5), 1, 2, 0.00, 2400.00},
            {102, #date(2025, 1, 12), 2, 5, 0.10, 112.50},
            {103, #date(2025, 1, 20), 3, 3, 0.00, 360.00},
            {104, #date(2025, 2, 3), 4, 1, 0.00, 450.00},
            {105, #date(2025, 2, 14), 1, 1, 0.05, 1140.00},
            {106, #date(2025, 2, 22), 5, 4, 0.00, 180.00},
            {107, #date(2025, 3, 8), 6, 2, 0.10, 1080.00},
            {108, #date(2025, 3, 15), 2, 10, 0.00, 250.00},
            {109, #date(2025, 3, 27), 4, 2, 0.05, 855.00},
            {110, #date(2025, 4, 2), 3, 2, 0.00, 240.00}
        }
    ),
    HighValueSales = Table.SelectRows(Sales, each [Amount] >= 300),
    WithNetPerUnit = Table.AddColumn(
        HighValueSales,
        "NetPerUnit",
        each [Amount] / [Quantity]
    ),
    GroupedByProduct = Table.Group(
        WithNetPerUnit,
        {"ProductID"},
        {
            {"OrderCount", each List.Count([SaleID]), Int64.Type},
            {"TotalAmount", each List.Sum([Amount]), Decimal.Type}
        }
    ),
    Sorted = Table.Sort(GroupedByProduct, {{"ProductID", Order.Ascending}})
in
    Sorted
```

## Expected Results

### `etl-cli` Parquet Output (`sales_agg.parquet`)

```text
imported 10 rows, 6 columns from Documentation/datasets/sales.csv
exported 4 rows to /tmp/tutorial-03/sales_agg.parquet
[Number(1.0), Number(3540.0)]
[Number(3.0), Number(360.0)]
[Number(4.0), Number(1305.0)]
[Number(6.0), Number(1080.0)]
```

### `prisma-cli transform` Results

- `high_sales`: `6` rows (`SaleID` 101, 103, 104, 105, 107, 109), `High Sales Total` = `6285`.
- `sales_with_net`: `10` rows with derived `NetPerUnit`:

| `SaleID` | `ProductID` | `Quantity` | `Amount` | `NetPerUnit` |
|---:|---:|---:|---:|---:|
| `101` | `1` | `2` | `2400.0` | `1200.0` |
| `102` | `2` | `5` | `112.5` | `22.5` |
| `103` | `3` | `3` | `360.0` | `120.0` |
| `104` | `4` | `1` | `450.0` | `450.0` |
| `105` | `1` | `1` | `1140.0` | `1140.0` |
| `106` | `5` | `4` | `180.0` | `45.0` |
| `107` | `6` | `2` | `1080.0` | `540.0` |
| `108` | `2` | `10` | `250.0` | `25.0` |
| `109` | `4` | `2` | `855.0` | `427.5` |
| `110` | `3` | `2` | `240.0` | `120.0` |

- `sales_by_prod`: `6` rows across all 10 sales (`ProductID` `1`=`3540.0`, `2`=`362.5`, `3`=`600.0`, `4`=`1305.0`, `5`=`180.0`, `6`=`1080.0`).

## Explanation of Results

- **Why `etl-cli` outputs 4 rows while `sales_by_prod` outputs 6 rows**: In `etl-cli`, `--filter Amount ge 300` runs before `--group-by ProductID`, removing products `2` and `5` whose individual orders are all under `300` (`112.5`, `250.0`, and `180.0`). In `prisma-cli transform`, `sales_by_prod` reads directly from the unfiltered `sales` table, so all 6 products appear.
- **Deterministic sorting in `GroupAggregate`**: `etl-transform` sorts `GroupAggregate` output keys deterministically (`ProductID` `1` through `6`) regardless of input row order.
- **Exact decimal arithmetic in M vs Arrow `Float64` in CLI**: In `sales_cleanup.pq`, `Decimal.Type` preserves fixed-point decimal precision, whereas `etl-cli` parses CSV decimal columns using Arrow/DataFusion numeric types and `FilterPredicate` compares `Float64` literals (`{"Literal":{"Float64":300.0}}`).

## Common Errors

1. **Passing `--help` to `etl-cli`**: `etl-cli` expects `<INPUT> <OUTPUT.parquet>` directly; passing `--help` prints `unknown option --help` and exits with usage instructions.
2. **Invalid `TransformOp` JSON enum casing**: `TransformOp`, `FilterPredicate`, `DerivedExpr`, `AggFunc`, and `ScalarValue` serialize using Rust `serde` externally tagged enum names (`FilterRows`, `Ge`, `Float64`, `AddDerivedColumn`, `Binary`, `Div`, `GroupAggregate`, `Sum`). Using lowercase (`filter_rows` or `sum`) fails JSON deserialization.
3. **Table identifier casing in `prisma-cli transform`**: `prisma-cli import ... --table Sales` stores the `TableId` in lowercase (`sales`), so `prisma-cli transform <dir> <qid> sales ...` expects the lowercase `table_id`.

## Additional Exercises

1. Re-run `etl-cli` with `--filter Amount lt 300` and confirm that 4 rows remain (`SaleID` 102, 106, 108, 110) totaling `782.5`.
2. Add a `SortRows` transform step to `sales_by_prod` via `prisma-cli transform` sorting descending by `TotalAmount`:
   `'{"SortRows":[{"col":"TotalAmount","ascending":false,"nulls_first":false}]}'`
3. Convert `Documentation/datasets/financial_sample.csv` to Parquet with `etl-cli` (no `--filter` or `--group-by`) and inspect the row count reported on stdout (`12 rows`).

Next tutorial: [04. Inventory and HR Analytics](../04-inventory-and-hr-analytics-cli/).
