---
title: ravel CLI Reference
description: Reference for the standalone ravel binary covering DAX expression evaluation, stdin mode, DataFusion analysis, and .rvpm semantic project workflows.
sidebar:
  label: ravel
---

The `ravel` binary (`Engines/Ravel/src/main.rs`, package `ravel-engine` `0.4.0-alpha.1`) is the standalone CLI for the clean-room DAX formula and semantic engine. It supports immediate expression evaluation (via `-e`/`--expression` or `stdin`) as well as creation, mutation, and querying of `.rvpm` Ravel project files.

## Modes and Commands

| Flag / Mode | Exact Syntax | Description |
|---|---|---|
| `-e` / `--expression` | `ravel -e <expression>` or `ravel --expression <expression>` | Parses and evaluates a single DAX expression and prints the resulting `ravel::Value`. |
| `stdin` (no arguments) | `echo '<expression>' \| ravel` | Reads up to `ravel::MAX_EXPRESSION_BYTES` (`1 MiB`) from `stdin`, parses, and evaluates the expression. |
| `--demo` | `ravel --demo` | Builds an in-memory `Products`/`Sales` star schema (`Revenue`, `AverageSale`) and evaluates both measures unfiltered and filtered by `Products[Category] = "A"`. |
| `--analyze` | `ravel --analyze <facts.csv> <lookup.csv> <fact_key> <lookup_key> <amount_column> <filter_column> <filter_expression>` | Loads two CSVs as `Fact` and `Lookup`, links `Fact[fact_key] -> Lookup[lookup_key]`, defines `SUM(Fact[amount_column])`, and evaluates it under `Lookup[filter_column] = <filter_expression>`. |
| `--analyze-datafusion` | `ravel --analyze-datafusion <facts.csv> <lookup.csv> <fact_key> <lookup_key> <amount_column> <filter_column> <filter_expression>` | Same inputs as `--analyze`, executed via `model.sum_datafusion` on a multi-threaded Tokio runtime. |
| `--create-project` | `ravel --create-project <facts.csv> <lookup.csv> <fact_key> <lookup_key> <measure_name> <measure_expression> <output.rvpm>` | Creates a new `.rvpm` project with `Fact` and `Lookup` CSV tables, one relationship, and one measure. |
| `--add-table` | `ravel --add-table <project.rvpm> <csv> <table_name> <output.rvpm>` | Loads `<project.rvpm>`, adds a CSV table via `Table::from_csv_path`, and writes `<output.rvpm>`. |
| `--add-parquet-table` | `ravel --add-parquet-table <project.rvpm> <parquet> <table_name> <output.rvpm>` | Loads `<project.rvpm>`, adds a Parquet table via `Table::from_parquet_path`, and writes `<output.rvpm>`. |
| `--add-relationship` | `ravel --add-relationship <project.rvpm> <many_table> <many_key> <one_table> <one_key> <output.rvpm>` | Adds a many-to-one relationship (`many_table[many_key] -> one_table[one_key]`) and writes `<output.rvpm>`. |
| `--add-measure` | `ravel --add-measure <project.rvpm> <measure_name> <measure_expression> <output.rvpm>` | Adds a DAX measure to `<project.rvpm>` and writes `<output.rvpm>`. |
| `--query-project` | `ravel --query-project <project.rvpm> <measure_name> [<filter_table> <filter_column> <filter_expression>]` | Evaluates a scalar measure in `<project.rvpm>`, setting the host evaluation timestamp (`NOW`/`TODAY`/`UTCNOW`/`UTCTODAY`), with an optional equality filter. |
| `--group-project` | `ravel --group-project <project.rvpm> <table> <column> <measure[,measure...]> [<filter_table> <filter_column> <filter_expression>]` | Evaluates one or more comma-separated measures grouped by `table[column]` via `model.evaluate_grouped_datafusion`, printing tab-separated debug-formatted keys and values. |
| `--query` | `ravel --query <project.rvpm> <dax_query>` | Executes a full DAX query (`EVALUATE ...`) via `model.execute_query` and prints tab-separated column headers and rows. |
| `--version` / `-V` | `ravel --version` or `ravel -V` | Prints `ravel 0.4.0-alpha.1` and exits `0`. |
| `--help` / `-h` | `ravel --help` or `ravel -h` | Prints the usage banner and exits `0`. |

## Exit Codes

| Exit Code | Meaning |
|---|---|
| `0` | Evaluation, project mutation, query, `--version`, or `--help` succeeded. |
| `1` | Expression exceeds `1 MiB`, `stdin` read error, parse error, evaluation error, or model/file I/O error (`ExitCode::FAILURE`). |
| `2` | Usage error: missing expression after `-e`, wrong positional argument count for a flag, or unknown flag (`ravel: unknown argument ...`). |

## Restrictions and Implementation Notes

- **Single primary flag dispatch**: `main()` inspects only the first CLI argument (`args.next().as_deref()`). Flags cannot be combined.
- **Expression byte limit on `stdin`**: Expressions piped to `stdin` exceeding `ravel::MAX_EXPRESSION_BYTES` (`1 MiB`) are rejected with `ravel: expression exceeds 1 MiB` and exit code `1`.
- **Host timestamp injection**: `--query-project` and `--group-project` call `set_host_timestamp` before evaluation so `NOW`, `TODAY`, `UTCNOW`, and `UTCTODAY` evaluate reproducibly against process start time (Excel serial days since `1899-12-30`).
- **Comma-separated measures in `--group-project`**: Empty measure names inside the comma-separated list (such as `"Revenue,,Cost"`) fail with `measure list contains an empty name`.
- **`--query` is not listed in `--help`**: `--query` is implemented in `main.rs` (`Some("--query") => return query_dax(args.collect())`), though `--help` omits it from the printed usage block.

## Executable Examples

```bash
# Evaluate a DAX expression directly
./Engines/Ravel/target/debug/ravel -e 'ABS(-3) + 4'

# Evaluate via stdin
echo 'DIVIDE(10, 2)' | ./Engines/Ravel/target/debug/ravel

# Run the built-in star-schema demo
./Engines/Ravel/target/debug/ravel --demo

# Create a .rvpm project and query a measure
./Engines/Ravel/target/debug/ravel --create-project \
  ./sales.csv ./products.csv ProductId Id Revenue 'SUM(Sales[Amount])' ./demo.rvpm

./Engines/Ravel/target/debug/ravel --query-project ./demo.rvpm Revenue Products Category '"A"'

# Run a DAX EVALUATE query
./Engines/Ravel/target/debug/ravel --query ./demo.rvpm 'EVALUATE Products'
```

## Related Pages

- [CLI Overview](../)
- [prisma-cli Reference](../prisma-cli/)
