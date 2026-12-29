---
title: "CLI: 05. Time Series and DAX Queries"
description: Advanced tutorial executing DEFINE, MEASURE, VAR, EVALUATE, SUMMARIZECOLUMNS, ORDER BY, DATE, and EOMONTH queries in Ravel over typed Parquet dates.
sidebar:
  label: "CLI: 05. Time Series & DAX Queries"
---

> **Developer tutorial (CLI automation).** This guide is for command-line automation with `prisma-cli`, `ravel`, and `etl-cli`. For guided tutorials using the Decode BI macOS app, see the [user tutorials](../../../tutorials/).

## Objective

Write and run multi-statement analytical DAX queries using `DEFINE`, `MEASURE`, `VAR`, `EVALUATE`, `SUMMARIZECOLUMNS`, `ORDER BY`, `DATE`, and `EOMONTH` via `ravel --query`, while ensuring CSV date columns preserve their `Date32` type through Parquet ingestion.

## Prerequisites

- Completed [04. Inventory and HR Analytics](../04-inventory-and-hr-analytics-cli/).
- Built `etl-cli` (`./Engines/ETL/target/debug/etl-cli`) and `ravel` (`./Engines/Ravel/target/debug/ravel`).
- Scratch directory such as `/tmp/tutorial-05`.

## Data Used

This tutorial uses [`../../datasets/financial_sample.csv`](/docs/bi/datasets/financial_sample.csv) (12 monthly rows from `2025-01-01` through `2025-06-01`), converted to Parquet so `Date` is stored as Arrow `Date32` and loaded by Ravel as `DataType::Date`.

> **Why convert via Parquet first?** `ravel --add-table` (plain CSV loader) infers unquoted ISO date strings like `2025-01-01` as `Text`, whereas `etl-cli` infers ISO dates as Arrow `Date32` and writes typed Parquet. Loading that Parquet file with `ravel --add-parquet-table` binds `Date` directly to Ravel's native `Date` type, enabling `DATE(...)`, `EOMONTH(...)`, and range predicates (`>=`, `<=`).

## Step-by-Step Instructions

### Step 1: Convert `financial_sample.csv` to Typed Parquet and Create the Project

```sh
rm -rf /tmp/tutorial-05 && mkdir -p /tmp/tutorial-05

./Engines/ETL/target/debug/etl-cli \
  Documentation/datasets/financial_sample.csv \
  /tmp/tutorial-05/financials.parquet

./Engines/Ravel/target/debug/ravel --create-project \
  Documentation/datasets/sales.csv \
  Documentation/datasets/products.csv \
  ProductID ProductID \
  "Total Revenue" "SUM(Fact[Amount])" \
  /tmp/tutorial-05/base.rvpm

./Engines/Ravel/target/debug/ravel --add-parquet-table \
  /tmp/tutorial-05/base.rvpm \
  /tmp/tutorial-05/financials.parquet \
  FinPQ \
  /tmp/tutorial-05/ts.rvpm
```

### Step 2: Query Quarter Boundaries with `DEFINE VAR`, `DATE`, and `EOMONTH`

Run a `DEFINE ... EVALUATE ROW(...)` query that computes Q1 (`2025-01-01` through `2025-03-31`) vs Q2 (`2025-04-01` through `2025-06-30`) sales and quarter-over-quarter growth:

```sh
./Engines/Ravel/target/debug/ravel --query /tmp/tutorial-05/ts.rvpm '
DEFINE
    MEASURE FinPQ[Total Sales] = SUM(FinPQ[GrossSales])
    MEASURE FinPQ[Total Profit] = SUM(FinPQ[Profit])
    MEASURE FinPQ[Q1 Sales] =
        CALCULATE(
            [Total Sales],
            FinPQ[Date] >= DATE(2025, 1, 1),
            FinPQ[Date] <= EOMONTH(DATE(2025, 3, 1), 0)
        )
    MEASURE FinPQ[Q2 Sales] =
        CALCULATE(
            [Total Sales],
            FinPQ[Date] >= DATE(2025, 4, 1),
            FinPQ[Date] <= EOMONTH(DATE(2025, 6, 1), 0)
        )
    VAR BaselineDate = DATE(2025, 1, 1)
    VAR Q1End = EOMONTH(BaselineDate, 2)
EVALUATE
    ROW(
        "Q1End", Q1End,
        "Q1Sales", [Q1 Sales],
        "Q2Sales", [Q2 Sales],
        "Growth", DIVIDE([Q2 Sales] - [Q1 Sales], [Q1 Sales])
    )
'
```

### Step 3: Monthly Time-Series Aggregation with `SUMMARIZECOLUMNS` and `ORDER BY`

Aggregate monthly sales, profit, and margin ordered chronologically:

```sh
./Engines/Ravel/target/debug/ravel --query /tmp/tutorial-05/ts.rvpm '
DEFINE
    MEASURE FinPQ[Total Sales] = SUM(FinPQ[GrossSales])
    MEASURE FinPQ[Total Profit] = SUM(FinPQ[Profit])
    MEASURE FinPQ[Margin] = DIVIDE([Total Profit], [Total Sales])
EVALUATE
    SUMMARIZECOLUMNS(
        FinPQ[Date],
        "Sales", [Total Sales],
        "Profit", [Total Profit],
        "Margin", [Margin]
    )
ORDER BY FinPQ[Date] ASC
'
```

### Step 4: Segment Quarter-over-Quarter Comparison Ordered Descending

Run the companion query [`examples/dax/financial_measures.dax`](/docs/bi/examples/dax/financial_measures.dax) which summarizes Q1, Q2, and QoQ growth by `FinPQ[Segment]` and sorts descending by `[TotalSales]`:

```sh
./Engines/Ravel/target/debug/ravel --query \
  /tmp/tutorial-05/ts.rvpm \
  "$(cat Documentation/examples/dax/financial_measures.dax)"
```

## DAX Expressions

```dax
DEFINE
    MEASURE FinPQ[Total Sales] = SUM(FinPQ[GrossSales])
    MEASURE FinPQ[Total Profit] = SUM(FinPQ[Profit])
    MEASURE FinPQ[Profit Margin] = DIVIDE([Total Profit], [Total Sales])
    MEASURE FinPQ[Q1 Sales] =
        CALCULATE(
            [Total Sales],
            FinPQ[Date] >= DATE(2025, 1, 1),
            FinPQ[Date] <= EOMONTH(DATE(2025, 3, 1), 0)
        )
    MEASURE FinPQ[Q2 Sales] =
        CALCULATE(
            [Total Sales],
            FinPQ[Date] >= DATE(2025, 4, 1),
            FinPQ[Date] <= EOMONTH(DATE(2025, 6, 1), 0)
        )
    MEASURE FinPQ[QoQ Growth] = DIVIDE([Q2 Sales] - [Q1 Sales], [Q1 Sales])
EVALUATE
    SUMMARIZECOLUMNS(
        FinPQ[Segment],
        "TotalSales", [Total Sales],
        "TotalProfit", [Total Profit],
        "ProfitMargin", [Profit Margin],
        "Q1Sales", [Q1 Sales],
        "Q2Sales", [Q2 Sales],
        "QoQGrowth", [QoQ Growth]
    )
ORDER BY [TotalSales] DESC
```

## Expected Results

### Query 1: `ROW` Summary with `Q1End`, `Q1Sales`, `Q2Sales`, and `Growth`

```text
Q1End	Q1Sales	Q2Sales	Growth
2025-03-31	18450	26550	0.43902439024390244
```

### Query 2: Monthly `SUMMARIZECOLUMNS` Ordered by `FinPQ[Date] ASC`

```text
Date	Sales	Profit	Margin
2025-01-01	5000	2500	0.5
2025-02-01	9250	2250	0.24324324324324326
2025-03-01	4200	1400	0.3333333333333333
2025-04-01	9300	2400	0.25806451612903225
2025-05-01	6100	2500	0.4098360655737705
2025-06-01	11150	2550	0.22869955156950672
```

### Query 3: `financial_measures.dax` Ordered by `[TotalSales] DESC`

```text
Segment	TotalSales	TotalProfit	ProfitMargin	Q1Sales	Q2Sales	QoQGrowth
Enterprise	22500	4500	0.2	6250	16250	1.6
Government	9600	4500	0.46875	6800	2800	-0.5882352941176471
Midmarket	7200	2700	0.375	3000	4200	0.4
Small Business	5700	1900	0.3333333333333333	2400	3300	0.375
```

## Explanation of Results

- **`EOMONTH(start_date, months)`**: With `BaselineDate = DATE(2025, 1, 1)` and offset `2`, `EOMONTH` advances two months to March and returns the last calendar day `2025-03-31`. With offset `0`, `EOMONTH(DATE(2025, 6, 1), 0)` returns `2025-06-30`.
- **Query-scoped `DEFINE` isolation**: Measures and variables declared in `DEFINE` exist only for the duration of that query execution and do not mutate the saved `.rvpm` model.
- **`SUMMARIZECOLUMNS` + `ORDER BY`**: `SUMMARIZECOLUMNS` builds the grouping domain over `FinPQ[Date]` or `FinPQ[Segment]`, evaluates each named extension column in the resulting row's filter context, and `ORDER BY` sorts the materialized output table before printing. Notice that `Enterprise` grew `+160%` (`6250` -> `16250`), while `Government` contracted `-58.82%` (`6800` -> `2800`).

## Common Errors

1. **Date filter type mismatch on plain CSV tables**: Running `FinPQ[Date] >= DATE(2025, 1, 1)` on a table imported via `ravel --add-table` (plain CSV) fails with `filter type does not match ...` because plain CSV loads dates as `Text`. Convert to Parquet with `etl-cli` and import via `--add-parquet-table` (or load via `Table::from_csv_typed` in Rust).
2. **Using `DATESBETWEEN`, `TOTALYTD`, or `SAMEPERIODLASTYEAR` without a marked Date table**: Ravel enforces explicit date-table metadata (`Model::mark_date_table`) for built-in time-intelligence functions; calling them on an unmarked table fails with `time-intelligence functions require a date table marked with Model::mark_date_table`. Use explicit `DATE` / `EOMONTH` bounds in `CALCULATE` for ad-hoc queries, or mark the date table via the Rust API / Prisma model settings.
3. **Sorting by an expression alias vs column name**: In `ORDER BY`, reference either an existing grouping column (`FinPQ[Date]`) or an output column alias enclosed in brackets (`[TotalSales]`).

## Additional Exercises

1. Modify Query 2 to group by `FinPQ[Country]` instead of `FinPQ[Date]` and sort by `[Margin] DESC`. Verify that `Germany` has `13550` in sales and `4150` in profit (`0.306273...` margin).
2. Add `DEFINE TABLE Dates = CALENDAR(DATE(2025, 1, 1), DATE(2025, 6, 30))` and evaluate `ROW("CalendarDays", COUNTROWS(Dates))` to verify `181` days in H1 2025.
3. Combine `DEFINE VAR` with a threshold filter: declare `VAR MinSale = 5000` and evaluate `FILTER(FinPQ, FinPQ[GrossSales] >= MinSale) ORDER BY FinPQ[GrossSales] DESC` (3 rows: `8750`, `7500`, `6250`).

Return to [Tutorials Overview](../).
