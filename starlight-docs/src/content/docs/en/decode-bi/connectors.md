---
title: Connectors and data sources
description: "How to import data into Decode BI from files, databases, and hand-entered data."
sidebar:
  label: Connectors and data
---

Decode BI imports data from your device and stores it in the local project. You do not need to configure a server or cloud account.

## Available sources

| Source | Formats / modes | When to use |
|---|---|---|
| **Files** | CSV, TSV, Excel (`.xlsx`), Parquet, JSON / NDJSON | The usual way to start |
| **Local folders** | A set of files with the same schema | Monthly closes or periodic exports |
| **Databases** | SQLite (read-only), PostgreSQL, MySQL/MariaDB, SQL Server | Query data that already lives in a database |
| **Hand-entered data** | Enter Data / paste a table | Small lookup tables or quick tests |
| **HTTP** | JSON/CSV resource available by URL | Public or internal data already published |

## How to import

1. Choose **Import data** (or **File > Import…**).
2. Pick the source type and the file or connection.
3. Check the **preview**: column names, detected types, and first rows.
4. Adjust the table name and confirm.

For large files, Decode BI reads data in batches and shows progress; you can cancel the import if needed.

## Data types

Decode BI detects numbers, text, dates, booleans, and empty values. If a column is detected with the wrong type, fix it in **Prepare data** with a **Change type** step.

## Limits and performance

- Each table has memory and row limits to keep the app stable; for very large data, import only the columns and rows you need.
- Excel files are read as values, not formulas.
- Database connections are read-only by default, and credentials are stored in the system keychain where applicable.
- All processing runs on your device.

## Good practices

- Use clear table and column names without unnecessary spaces.
- One table per entity (sales, products, customers, calendar) makes modeling easier.
- If a file changes every month, keep a dated copy or use a local folder.
- Document the source and cut-off date in the project name.
