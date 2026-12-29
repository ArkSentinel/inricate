---
title: Import Data and Connectors
description: Import files, folders and databases into Decode BI — supported sources, guided and quick import flows, connection settings, memory limits, refresh and common errors.
sidebar:
  label: Import Data and Connectors
  order: 4
---

Use **Get data** to bring tables from local files, local or remote databases and web endpoints into your project. Imports are stored inside the project; once loaded, the data is available offline. Network access happens only when you configure a network source. Shortcut notes on this page use macOS modifiers; the Windows desktop shell uses `Ctrl` for its verified shortcuts (see [Platforms and Windows Installation](../platforms/)).

## Ways to import

| Method | Where | Best for |
|---|---|---|
| Guided import | **File > Import Data…** (`Shift+Cmd+I`) or **Get data** in the ribbon | Choosing a source, configuring options, previewing objects and optionally transforming before loading |
| Quick import | **Use quick import** in the Get data gallery | Loading a single file or table in one window |
| Enter Data | **File > Enter Data…** (`Option+Cmd+D`) | Typing or pasting a small table without a file |
| Local Database | **Data > Local Database…** | Querying a local SQLite database live (DirectQuery) |
| Refresh | **File > Refresh Data** (`Cmd+R`) | Re-reading the sources of tables already in the project |

You choose the default flow in **Settings > Data & Save > Default import flow**: **Guided (Power BI style)** or **Quick (single window)**. Both use the same import engine; only the sequence of windows differs.

## Supported sources

The **Get data** gallery offers 12 source types in three groups.

| Source (as shown in the app) | Group | What it reads | Notes and limits |
|---|---|---|---|
| CSV / TSV | Files (local) | Delimited text files | Set **Delimiter**, **Encoding** and **First row has headers**; choose **Import** or **DirectQuery** load mode where offered |
| Excel | Files (local) | `.xlsx` workbooks | Type the **sheet name**; formulas are read as their cached values; workbooks up to 64 sheets and 1 GiB uncompressed |
| JSON | Files (local) | Flat JSON or NDJSON | Nested objects, lists and maps are rejected rather than flattened silently |
| Parquet | Files (local) | Columnar `.parquet` files | Recommended for large files; reads only the columns needed |
| XML | Files (local) | `.xml` files | Parsed into rows and columns; review the preview and prepare the table if the structure is nested |
| Folder | Files (local) | All `.parquet` and `.csv` files in a folder | Adds a column with the source file; symbolic links that escape the chosen folder are refused |
| PDF | Files (local) | Tables in PDF files | Extraction depends on the PDF layout; check the preview before loading |
| SQLite | Databases | Local `.sqlite`/`.db` files | Read-only; choose the **table or view name**; supports live **DirectQuery** in the guided flow |
| MySQL | Databases | Remote or local MySQL server | Read-only, TLS required; connection strings must not contain a password |
| PostgreSQL | Databases | PostgreSQL server | Read-only, TLS required; connection strings must not contain a password |
| SQL Server | Databases | Microsoft SQL Server | Read-only, encryption required; connection strings must not contain a password |
| Web / API (URL) | Web | HTTP/HTTPS endpoints returning JSON or NDJSON | Also available from **File > Import HTTP Source…** |

> **Note:** Neither the Mac App Store build nor the planned Microsoft Store build includes ODBC drivers. For local SQLite databases, you can also query live with **Data > Local Database…** (one table at a time, read-only SELECT statements).

## Import a file step by step

1. Choose **File > Import Data…** (`Shift+Cmd+I`) or click **Get data**.
2. In the **Get data** gallery, use **Search connectors** or pick a source group, then click the source type (for example **CSV / TSV** or **Excel**).
3. In the configuration sheet, click **Choose…** and pick the file. For Excel, enter the **sheet name**; for SQLite, enter the **table or view name**.
4. Set the source options and the **Table name** (optional once a file is selected).
5. Click **Preview** (or **Next** in the guided flow) to see the inferred columns and a sample of rows.
6. Click **Import** (or **Load** in the navigator). The import runs in the background and appears in the **Activity** panel with per-table progress.
7. When it finishes, the table is listed in the sidebar and available in the **Data** view.

![Import data dialog with the source type, file path, preview and table name](/docs/bi/images/docs/import-data-en.webp)

### Guided flow: Navigator and Transform Data

With the default **Guided** flow, an import steps through three windows:

1. **Get data** — choose the source.
2. Connector configuration — file, folder or connection details.
3. **Navigator** — lists the **Objects** found (tables, sheets or views), shows a **Preview** of the selected object, and offers **Load** or **Transform Data**.

Use **Transform Data** to open the query in Data Prep before loading it; see [Prepare Data with DataPrep and DTL](../etl-editor/). **Preview** is not available for remote databases in the Navigator; use **Load** or **Transform Data** to continue.

## Import from a database

1. In **Get data**, choose **PostgreSQL**, **MySQL** or **SQL Server** under Databases.
2. Enter the **Connection string** without a password, for example `postgres://user@host:5432/database` or `Server=host;Database=db;User Id=user`.
3. Enter the **Schema / database** name and, if needed, the **TLS CA file**.
4. Leave **Password (optional)** empty to use a saved credential, or type the password so it is kept in the platform credential store (macOS Keychain on macOS; Windows Credential Manager on Windows) — never inside the project file.
5. Click **Browse objects** to list **Tables and views**, select one or more, and click **Import**.
6. If the Navigator cannot preview a remote database, continue with **Load** or **Transform Data**.

> **Credentials:** passwords and tokens are stored in the macOS Keychain on macOS or Windows Credential Manager on Windows, not in `prisma.json`, `transforms.json` or logs. Manage them in **Data > Data Source Settings…**.

## Import from the web

1. Choose **Web / API (URL)** in **Get data**, or **File > Import HTTP Source…**.
2. Enter the URL of an endpoint that returns a JSON array or NDJSON rows.
3. Choose the expected format and table name, then preview and import.
4. Requests time out after 30 seconds by default and are capped at 512 MiB and 1,000,000 rows per source.

## Enter Data (manual table)

Use **File > Enter Data…** (`Option+Cmd+D`) to create a small table by typing or pasting rows, for example targets or assumptions.

1. Enter the **Table name**.
2. Define each **Column** and its **Type**: **Text**, **Number**, **Whole number**, **Date** or **True/False**.
3. Paste rows in **Rows** (cells separated by tabs, rows by new lines). A cell starting with `=` or `@` is never evaluated.
4. Click **Preview** to check the typed values, then click **Apply**.

Limits: 10,000 data rows, 256 columns, 64 KiB per cell and 8 MiB total.

## Local SQLite DirectQuery

Choose **Data > Local Database…** to query one SQLite table at a time without importing it first.

- The database is opened read-only; the file and table schema are re-checked while data is read.
- Supported SQL: `SELECT` columns, `FROM` one table, simple `WHERE` comparisons (`=`, `<>`, `!=`, `<`, `<=`, `>`, `>=`, `IN`, `IS [NOT] NULL`), `LIMIT` and `?` parameters. Joins, CTEs, subqueries, functions, `GROUP BY`, `ORDER BY` and multiple statements are refused.
- Limits: 65,536 rows and 8 MiB per read window, 1,000,000 rows total, 30-second deadline, 64 KiB of SQL.

## Manage sources and refresh

Open **Data > Data Source Settings…** to inspect the project's **Data Sources**. For each source you can see **Kind**, **Location**, **Credential** status and **Privacy** level, and you can:

- **Set or Replace Credential** or **Remove Credential** (stored in the platform credential store: macOS Keychain or Windows Credential Manager).
- Change the **Privacy** level (`None`, `Public`, `Organizational`, `Private`).
- **Export Connection…** with or without the credential reference — a connection file never contains a secret.
- **Delete source** (removes the source and revokes its credential).

To update the data, choose **File > Refresh Data** (`Cmd+R`). Each page can also refresh automatically: choose **Report > Auto Refresh…**, select the page, enable **Refresh this page automatically** and set an **Interval** between 60 seconds and 24 hours. Failed refreshes keep the existing data and retry with increasing delays.

## Limits

| Area | Limit |
|---|---|
| Table budget | 512 MiB per table, 1,000,000 rows, 1,024 columns, 8,000,000 cells |
| Session budget | 1 GiB across all loaded tables |
| Excel | 1 GiB uncompressed workbook, 64 sheets |
| SQLite import | 512 MiB of text per object, 1,024 tables/views listed |
| Enter Data | 10,000 rows, 256 columns, 64 KiB per cell, 8 MiB total |
| Local database DirectQuery | 65,536 rows and 8 MiB per window, 1,000,000 rows total, 30 s per query, 64 KiB SQL |
| Web / API | 30 s timeout, 512 MiB, 1,000,000 rows per source, up to 10,000 pages and 5 retries |

## Common errors

| Message or symptom | Likely cause | What to do |
|---|---|---|
| “Choose a file first.” | Preview or Import clicked with no file selected | Click **Choose…** and select the file |
| “Name the table the file is imported as.” | Empty table name | Enter a table name |
| “Enter a connection string first.” | Database source without a connection string | Paste a password-free connection string |
| “Enter a schema or database name first.” | Missing schema/database | Enter `public`, `dbo` or the database name |
| “Select at least one table or view.” | Browse objects without selecting rows | Select one or more tables or views |
| Column mixes incompatible types | A column has numbers and text in the source | Clean or cast the column in DataPrep before loading |
| Table exceeds a budget | More than 1,000,000 rows, 8,000,000 cells, 512 MiB per table or 1 GiB total | Filter or aggregate rows during preparation, or split the model |
| SQLite BLOB column rejected | Imported SQLite tables reject BLOB columns | Use Local Database DirectQuery or exclude the column upstream |
| SQLite WAL database cannot be opened read-only | Read-only WAL mode needs a writable folder for the `-shm` file | Checkpoint the database to `journal_mode=delete` or provide a writable folder |
| Folder import refuses a path | Symbolic link points outside the selected folder | Replace the symlink with a real file inside the folder |
| “Preview is not available for this database in the navigator” | Remote database preview cannot be shown before loading | Use **Load** or **Transform Data** |
| “Credential missing” | The source needs a saved password or token | Open **Data > Data Source Settings…**, select the source and click **Set or Replace Credential** |
| “An import is already running” | Another import or refresh is in progress | Wait for it to finish or click **Cancel import** in the Activity banner |

## Next steps

- [Prepare Data with DataPrep and DTL](../etl-editor/)
- [Semantic Model and DAX Measures](../semantic-modeling/)
- [Security and Privacy](../security/)
- [Platforms and Windows Installation](../platforms/)
- [Troubleshooting](../troubleshooting/)
