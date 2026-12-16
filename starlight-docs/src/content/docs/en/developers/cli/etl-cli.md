---
title: etl-cli Reference
description: Reference for the standalone etl-cli binary that imports CSV, NDJSON, or SQLite data, runs a transform pipeline, and writes Parquet.
sidebar:
  label: etl-cli
---

`etl-cli` (`Engines/ETL/crates/etl-cli/src/main.rs`, package `etl-cli` `0.1.0`) is a standalone command-line tool depending only on `etl-connectors` and `etl-transform`. It imports a CSV, NDJSON/JSON, or SQLite table into Arrow, executes an optional `Filter -> Project -> GroupAggregate` pipeline via `TransformEngine`, and writes the result to a Parquet file.

## Syntax

```bash
etl-cli <INPUT> <OUTPUT.parquet> [--format csv|json|sqlite] [--table NAME] \
  [--filter COLUMN OP VALUE] [--project A,B] [--group-by COLUMN --agg FUNC COLUMN OUTPUT]

etl-cli --demo
```

## Positional Arguments

| Argument | Required | Description |
|---|---|---|
| `<INPUT>` | Yes (unless `--demo`) | Path to the input CSV, NDJSON/JSON, or SQLite file. |
| `<OUTPUT.parquet>` | Yes (unless `--demo`) | Destination path for the output Parquet file. |

## Options and Defaults

| Option | Values | Default | Description |
|---|---|---|---|
| `--format` | `csv`, `json`, `ndjson`, `sqlite` | `csv` | Input reader format. `ndjson` is handled identically to `json`. |
| `--table` | `<NAME>` | `None` | SQLite table name. Required when `--format sqlite`. |
| `--filter` | `<COLUMN> <OP> <VALUE>` | `None` | Numeric `f64` predicate pushed as `TransformOp::FilterRows`. Valid operators: `eq`, `ne`, `lt`, `le`, `gt`, `ge`. |
| `--project` | `<A,B,...>` | `[]` | Comma-separated column names pushed as `TransformOp::SelectColumns` (whitespace around commas is trimmed; empty items are skipped). |
| `--group-by` | `<COLUMN[,...]>` | `[]` | Comma-separated grouping key columns used when `--agg` is specified. |
| `--agg` | `<FUNC> <COLUMN> <OUTPUT>` | `None` | Aggregation pushed as `TransformOp::GroupAggregate`. Valid `FUNC` values: `sum`, `count`, `count_distinct`, `min`, `max`, `avg`. |
| `--demo` | Flag | `false` | Creates a temporary directory `etl-cli-demo-<pid>`, writes a 5-row `sales.csv`, and runs `--filter amount gt 6`, `--project region,product,amount`, `--group-by region`, and `--agg sum amount total` to `result.parquet`. |

## Pipeline Execution Order and Resource Limits

When options are combined, `build_graph` appends `TransformStep` nodes to the `etl_output` `QueryPipeline` in a fixed order:

1. `filter_rows` (`TransformOp::FilterRows`) if `--filter` is present.
2. `project` (`TransformOp::SelectColumns`) if `--project` is non-empty.
3. `aggregate` (`TransformOp::GroupAggregate`) if `--agg` is present.

Execution uses `EtlMemoryBudget::default()` on source ingestion and instantiates `TransformEngine::new(128 * 1024 * 1024, 32 * 1024 * 1024, None, None)` (128 MiB memory budget, 32 MiB spill threshold). After writing Parquet via `write_arrow_parquet`, `etl-cli` prints the exported row count and up to 10 preview rows (`preview_rows(0, 10)`) to stdout.

## Exit Codes

| Exit Code | Meaning |
|---|---|
| `0` | Pipeline completed and Parquet file written successfully. |
| `1` | Returned by `main() -> CliResult<()>` on invalid arguments, missing `--table` for SQLite, unsupported operator/aggregate, read failure, transform error, or write failure. |

## Restrictions and Error Cases

- **No `--help` or `--version` flags**: Any unrecognized `--*` flag fails with `unknown option <flag>` and exits with code `1`. Passing fewer or more than 2 positional arguments (without `--demo`) prints the usage line and exits with code `1`.
- **Numeric filter literals only**: `--filter` parses `<VALUE>` with `value.parse::<f64>()` into `ScalarValue::Float64`. Filtering string columns is not supported by `etl-cli`.
- **Single `--agg` specification**: Repeated `--agg` flags overwrite the previous specification rather than appending multiple aggregates.
- **`--group-by` requires `--agg`**: Passing `--group-by` without `--agg` has no effect because `GroupAggregate` is only added when `--agg` is present.
- **SQLite requires `--table`**: Omitting `--table` with `--format sqlite` fails with `sqlite input needs --table NAME`.

## Executable Examples

```bash
# Run the built-in self-contained demo
./Engines/ETL/target/debug/etl-cli --demo

# Filter CSV rows where amount > 100, select columns, and write Parquet
./Engines/ETL/target/debug/etl-cli ./sales.csv ./filtered_sales.parquet \
  --format csv \
  --filter amount gt 100 \
  --project region,amount

# Aggregate a SQLite table by region
./Engines/ETL/target/debug/etl-cli ./warehouse.db ./regional_totals.parquet \
  --format sqlite \
  --table orders \
  --group-by region \
  --agg sum revenue total_revenue
```

## Related Pages

- [CLI Overview](../)
- [prisma-cli Reference](../prisma-cli/)
