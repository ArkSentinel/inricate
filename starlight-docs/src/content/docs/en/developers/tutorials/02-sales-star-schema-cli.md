---
title: "CLI: 02. Sales and Products Star Schema"
description: Intermediate tutorial building a 1:N star schema from products.csv and sales.csv in Ravel using RELATED, SUMX, CALCULATE, DIVIDE, and grouped queries.
sidebar:
  label: "CLI: 02. Sales Star Schema"
---

> **Developer tutorial (CLI automation).** This guide is for command-line automation with `prisma-cli`, `ravel`, and `etl-cli`. For guided tutorials using the Decode BI macOS app, see the [user tutorials](../../../tutorials/).

## Objective

Build a two-table star schema connecting a sales fact table (`sales.csv`) to a product dimension table (`products.csv`) via a `1:N` relationship, then write and verify DAX measures using `RELATED`, `SUMX`, `CALCULATE`, and `DIVIDE`, and group the results by product category.

## Prerequisites

- Completed [01. First Project: Financial Sample](../01-first-project-cli/).
- Built `ravel` binary at `./Engines/Ravel/target/debug/ravel`.
- Scratch directory such as `/tmp/tutorial-02`.

## Data Used

This tutorial uses two CSV files from [`../../datasets/`](/docs/bi/datasets/):

1. [`../../datasets/products.csv`](/docs/bi/datasets/products.csv) (6 rows — dimension table on the `1` side):
   - Columns: `ProductID`, `ProductName`, `Category`, `UnitPrice`
   - Categories: `Electronics` (Laptop Pro `1200.00`, 4K Monitor `450.00`), `Accessories` (Wireless Mouse `25.00`, Mechanical Keyboard `120.00`, USB-C Hub `45.00`), `Furniture` (Standing Desk `600.00`).
2. [`../../datasets/sales.csv`](/docs/bi/datasets/sales.csv) (10 rows — fact table on the `N` side):
   - Columns: `SaleID`, `OrderDate`, `ProductID`, `Quantity`, `Discount`, `Amount`

```mermaid
erDiagram
    PRODUCTS ||--o{ SALES : "1:N on ProductID"
    PRODUCTS {
        int ProductID
        string ProductName
        string Category
        number UnitPrice
    }
    SALES {
        int SaleID
        date OrderDate
        int ProductID
        int Quantity
        number Discount
        number Amount
    }
```

> **Note on CLI table naming:** `ravel --create-project <facts.csv> <lookup.csv> ...` assigns the internal table names `Fact` to the first CSV (`sales.csv`) and `Lookup` to the second CSV (`products.csv`). When constructing a model in Prisma Studio or via the Rust API (`Table::from_csv_path("Sales", ...)` and `Table::from_csv_path("Products", ...)`), you assign explicit domain names directly. The CLI commands below use `Fact` and `Lookup` so you can run them verbatim.

## Step-by-Step Instructions

### Step 1: Create the Star-Schema Project

Create `/tmp/tutorial-02` and initialize a `.rvpm` project linking `sales.csv` (`Fact`) to `products.csv` (`Lookup`) on `ProductID`:

```sh
rm -rf /tmp/tutorial-02 && mkdir -p /tmp/tutorial-02
./Engines/Ravel/target/debug/ravel --create-project \
  Documentation/datasets/sales.csv \
  Documentation/datasets/products.csv \
  ProductID ProductID \
  "Total Revenue" "SUM(Fact[Amount])" \
  /tmp/tutorial-02/v1.rvpm
```

Verify the baseline measure:

```sh
./Engines/Ravel/target/debug/ravel --query-project /tmp/tutorial-02/v1.rvpm "Total Revenue"
```

### Step 2: Add Measures Using `RELATED`, `SUMX`, `DIVIDE`, and `CALCULATE`

`ravel --add-measure` writes a new `.rvpm` output file and refuses to overwrite an existing file. Advance the version filename (`v2.rvpm` through `v5.rvpm`) at each step:

```sh
./Engines/Ravel/target/debug/ravel --add-measure \
  /tmp/tutorial-02/v1.rvpm \
  "Gross List Value" \
  "SUMX(Fact, Fact[Quantity] * RELATED(Lookup[UnitPrice]))" \
  /tmp/tutorial-02/v2.rvpm

./Engines/Ravel/target/debug/ravel --add-measure \
  /tmp/tutorial-02/v2.rvpm \
  "Discount Savings" \
  "[Gross List Value] - [Total Revenue]" \
  /tmp/tutorial-02/v3.rvpm

./Engines/Ravel/target/debug/ravel --add-measure \
  /tmp/tutorial-02/v3.rvpm \
  "Discount Rate" \
  "DIVIDE([Discount Savings], [Gross List Value])" \
  /tmp/tutorial-02/v4.rvpm

./Engines/Ravel/target/debug/ravel --add-measure \
  /tmp/tutorial-02/v4.rvpm \
  "Electronics Revenue" \
  'CALCULATE([Total Revenue], Lookup[Category] = "Electronics")' \
  /tmp/tutorial-02/v5.rvpm
```

### Step 3: Evaluate Scalar Measures

```sh
./Engines/Ravel/target/debug/ravel --query-project /tmp/tutorial-02/v5.rvpm "Total Revenue"
./Engines/Ravel/target/debug/ravel --query-project /tmp/tutorial-02/v5.rvpm "Gross List Value"
./Engines/Ravel/target/debug/ravel --query-project /tmp/tutorial-02/v5.rvpm "Discount Savings"
./Engines/Ravel/target/debug/ravel --query-project /tmp/tutorial-02/v5.rvpm "Discount Rate"
./Engines/Ravel/target/debug/ravel --query-project /tmp/tutorial-02/v5.rvpm "Electronics Revenue"
```

### Step 4: Group Measures by `Lookup[Category]`

Use `--group-project` to evaluate multiple measures grouped by `Lookup[Category]`:

```sh
./Engines/Ravel/target/debug/ravel --group-project \
  /tmp/tutorial-02/v5.rvpm \
  Lookup Category \
  "Total Revenue,Gross List Value,Discount Savings,Discount Rate"
```

## DAX Expressions

```dax
Total Revenue = SUM(Fact[Amount])

Gross List Value = SUMX(Fact, Fact[Quantity] * RELATED(Lookup[UnitPrice]))

Discount Savings = [Gross List Value] - [Total Revenue]

Discount Rate = DIVIDE([Discount Savings], [Gross List Value])

Electronics Revenue = CALCULATE([Total Revenue], Lookup[Category] = "Electronics")
```

## Expected Results

### Scalar Evaluations

| Measure | Output |
|---|---|
| `Total Revenue` | `7067.5` |
| `Gross List Value` | `7305` |
| `Discount Savings` | `237.5` |
| `Discount Rate` | `0.0325119780971937` |
| `Electronics Revenue` | `4845` |

### Grouped by `Lookup[Category]`

Raw CLI output:

```text
String("Electronics")	Number(4845.0)	Number(4950.0)	Number(105.0)	Number(0.021212121212121213)
String("Accessories")	Number(1142.5)	Number(1155.0)	Number(12.5)	Number(0.010822510822510822)
String("Furniture")	Number(1080.0)	Number(1200.0)	Number(120.0)	Number(0.1)
```

Formatted summary:

| Category | `Total Revenue` | `Gross List Value` | `Discount Savings` | `Discount Rate` |
|---|---:|---:|---:|---:|
| `Electronics` | `4845.0` | `4950.0` | `105.0` | `2.12%` |
| `Accessories` | `1142.5` | `1155.0` | `12.5` | `1.08%` |
| `Furniture` | `1080.0` | `1200.0` | `120.0` | `10.00%` |

## Explanation of Results

- **`SUMX` + `RELATED` row-context traversal**: `SUMX` iterates row by row over `Fact` (`sales.csv`). Inside that row context, `RELATED(Lookup[UnitPrice])` follows the `N:1` direction of the relationship from `Fact[ProductID]` to `Lookup[ProductID]` to fetch the product's list price. For example, SaleID `102` has `Quantity = 5` and `ProductID = 2` (`UnitPrice = 25.00`), yielding `125.00` list value versus `112.50` billed `Amount` (`12.50` discount).
- **Filter propagation from `Lookup` to `Fact`**: When grouping by `Lookup[Category]`, the `1:N` relationship propagates the category filter from `Lookup` down to `Fact`.
- **`CALCULATE` filter override**: `Electronics Revenue` applies `Lookup[Category] = "Electronics"` inside the filter context, returning `4845` regardless of external filters on `Category` unless combined with another column.

## Common Errors

1. **Passing the same path as input and output to `ravel --add-measure`**: Ravel refuses to overwrite existing `.rvpm` files (`File exists (os error 17)`). Always specify a new output path (`v2.rvpm`, `v3.rvpm`, etc.).
2. **Swapping `facts` and `lookup` order in `--create-project`**: Passing `products.csv` first and `sales.csv` second puts the `1` side as `Fact` and `N` side as `Lookup`, breaking `RELATED` (which only traverses from the `N` side to the `1` side) and failing cardinality checks if `ProductID` is duplicated on the wrong side.
3. **Relationship key type mismatch**: Both join columns must share a compatible type (`ProductID` integer on both sides).

## Additional Exercises

1. Add a measure `Total Units = SUM(Fact[Quantity])` and run `--group-project` by `Lookup[Category]` to confirm `Electronics = 6`, `Accessories = 22`, and `Furniture = 2`.
2. Filter `--query-project` directly from the CLI using the optional filter arguments:
   ```sh
   ./Engines/Ravel/target/debug/ravel --query-project /tmp/tutorial-02/v5.rvpm "Total Revenue" Lookup Category '"Furniture"'
   ```
   Verify that the output is `1080`.
3. Add a measure `Avg Order Value = DIVIDE([Total Revenue], COUNTROWS(Fact))` and compare it across categories.

Next tutorial: [03. ETL Data Preparation](../03-etl-data-preparation-cli/).
