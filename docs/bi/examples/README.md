# Runnable Documentation Examples

This directory contains standalone, reproducible DAX, Power Query M, and CLI workflow examples paired with the synthetic datasets in [`../datasets/`](../datasets/README.md) and the bilingual tutorials in [`../en/tutorials/index.md`](../en/tutorials/index.md) and [`../es/tutorials/index.md`](../es/tutorials/index.md).

## Inventory

| File | Engine / Tool | Purpose |
|---|---|---|
| [`dax/basic_math.dax`](dax/basic_math.dax) | `ravel` | Standalone scalar DAX expression computing profit margin percentage |
| [`dax/financial_measures.dax`](dax/financial_measures.dax) | `ravel --query` | Multi-measure `DEFINE / EVALUATE / SUMMARIZECOLUMNS / ORDER BY` query over `financial_sample.csv` |
| [`m/sales_cleanup.pq`](m/sales_cleanup.pq) | `etl-transform` (`MContext`) | Power Query M `let/in` script filtering, deriving, grouping, and sorting `sales.csv` |
| [`cli/prisma_financial_workflow.sh`](cli/prisma_financial_workflow.sh) | `prisma-cli` | End-to-end shell script: init, CSV import, measures, segmented queries, CSV/PDF export |

## Running the Examples

All commands below assume your working directory is the workspace root (`inricate/`).

### 1. Scalar DAX with `ravel`

```sh
./Engines/Ravel/target/debug/ravel < Documentation/examples/dax/basic_math.dax
```

Expected output:

```text
30.22
```

### 2. Analytical DAX Query with `ravel --query`

Convert `financial_sample.csv` to typed Parquet with `etl-cli` so the `Date` column keeps its `Date32` type, create a project container, attach the Parquet table as `FinPQ`, and run `financial_measures.dax`:

```sh
mkdir -p /tmp/ravel-fin-example
./Engines/ETL/target/debug/etl-cli Documentation/datasets/financial_sample.csv /tmp/ravel-fin-example/financials.parquet
./Engines/Ravel/target/debug/ravel --create-project \
  Documentation/datasets/sales.csv \
  Documentation/datasets/products.csv \
  ProductID ProductID \
  "Total Revenue" "SUM(Fact[Amount])" \
  /tmp/ravel-fin-example/base.rvpm
./Engines/Ravel/target/debug/ravel --add-parquet-table \
  /tmp/ravel-fin-example/base.rvpm \
  /tmp/ravel-fin-example/financials.parquet \
  FinPQ \
  /tmp/ravel-fin-example/financials.rvpm
./Engines/Ravel/target/debug/ravel --query \
  /tmp/ravel-fin-example/financials.rvpm \
  "$(cat Documentation/examples/dax/financial_measures.dax)"
```

Expected output:

```text
Segment	TotalSales	TotalProfit	ProfitMargin	Q1Sales	Q2Sales	QoQGrowth
Enterprise	22500	4500	0.2	6250	16250	1.6
Government	9600	4500	0.46875	6800	2800	-0.5882352941176471
Midmarket	7200	2700	0.375	3000	4200	0.4
Small Business	5700	1900	0.3333333333333333	2400	3300	0.375
```

### 3. Power Query M Pipeline (`m/sales_cleanup.pq`)

`sales_cleanup.pq` uses the Power Query M subset implemented in `etl-transform` (`MContext::eval_script`): `#table`, `#date`, `Table.SelectRows`, `Table.AddColumn`, `Table.Group`, `Table.Sort`, `List.Count`, and `List.Sum`. It is validated programmatically by the `etl-transform` Rust test harness (`MContext`) and has an equivalent CLI/JSON pipeline in [`../en/tutorials/03-etl-data-preparation.md`](../en/tutorials/03-etl-data-preparation.md).

### 4. Complete `prisma-cli` Workflow

```sh
sh Documentation/examples/cli/prisma_financial_workflow.sh
```

You may pass an explicit output directory as the first argument or override the binary path with `PRISMA_CLI=/path/to/prisma-cli`.
