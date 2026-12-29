---
title: Prepare Data with DataPrep and DTL
description: Clean, filter, cast, join and reshape tables in Decode BI's Data Preparation window — step-by-step UI workflow, UI steps and M/DTL equivalents, preview, profiling, apply and limits.
sidebar:
  label: Prepare Data with DataPrep and DTL
  order: 5
---

**Data Preparation** (often called DataPrep) is the query editor of Decode BI. Each query is a list of ordered, non-destructive steps on top of a source table. You can preview the result at every step and apply all queries to the model in one action. Nothing changes in the model until you apply.

## Open Data Prep

- Choose **File > Data Prep…** (`Shift+Cmd+T`), or click **DataPrep** in the ribbon.
- From the sidebar, right-click a table and choose the Data Prep action, or use the context menu to register a CSV source.
- Data Preparation opens in its own window with a ribbon, a **Query** list, a preview grid, the **Steps** list and the step builder.

![Data Preparation window with the query list, preview grid, applied steps and column profile](/docs/bi/images/docs/dataprep-en.webp)

## The window at a glance

| Area | What it does |
|---|---|
| **Query** list | All transform queries in the project. Use **New Query…**, **Add CSV Source…**, **Folder** or **Database** to add one; right-click a query to **Duplicate Query**, **Reference Query**, **Rename Query…** or **Delete Query** |
| Ribbon | Quick buttons for the most common steps, grouped in Home, Transform and Add Column, plus **DTL Editor**, **From Examples**, **Database**, **Folder**, **Add Python/R Script Step…** and **Advanced Editor…** |
| Preview grid | First rows of the selected query after the selected step (at most 200 rows are shown) |
| **Steps** list | Ordered steps of the query, with **Add Step**, **Edit Selected Step**, **Up**, **Down** and **Remove** |
| Step builder | Fields for the selected operation: column, operator, value, join keys, and so on |
| **Column Profile** | Null counts, distinct values and ranges for a loaded column; **Profile** runs and **Cancel** stops it |
| **Lineage & Folding** | Shows where each column comes from and whether a step runs at the source or locally; **View Native Query** is offered when the source exposes the folded query |
| **Load to model** | Checked by default. Uncheck it for staging queries that only feed joins, so they do not appear as model tables |
| Bottom bar | **Preview**, **Undo**, **Redo**, **Close & Apply** and **Discard & Close** |

## Step-by-step: clean and load a query

1. Open **Data Preparation** (`Shift+Cmd+T`).
2. Select an existing query in the **Query** list, or click **New Query…** to create one from a table or **Add CSV Source…** to add a new file source.
3. Add a step in one of two ways:
   - Click a step button in the ribbon (for example **Filter Rows** or **Cast Type**), or
   - Choose the operation in the step builder's operation list, fill its fields and click **Add Step**.
4. Fill the step fields. Each operation exposes only the fields it needs.
5. Optionally click **Profile** in **Column Profile** to inspect the selected column's nulls, distinct values and range.
6. Click **Preview** to run the pipeline up to the selected step. The preview reports rows, columns, compile and execution time, and whether a cache hit occurred.
7. Reorder steps with **Up** and **Down**, change one with **Edit Selected Step** and **Update Step**, or delete it with **Remove**.
8. Repeat for every query. If you want a lookup query to feed a join without appearing in the model, uncheck **Load to model** on that query.
9. Click **Close & Apply** (or **Apply**) to materialize all queries marked **Load to model** into the model. **Discard & Close** leaves the model untouched.

> Applying is transactional: if a step fails validation or execution, the model, queries and undo history remain as they were.

## UI steps and their DTL / Power Query M equivalent

DataPrep writes a typed pipeline; the **DTL Editor** shows and accepts a Power Query M-compatible subset of that pipeline. The table maps each step in the step builder to its M equivalent and when to use it.

| Step in the app | DTL / Power Query M equivalent | When to use |
|---|---|---|
| **Select Columns** | `Table.SelectColumns` | Keep only the columns you need |
| **Remove Columns** | `Table.RemoveColumns` | Drop unused or sensitive columns |
| **Rename Column** | `Table.RenameColumns` | Give columns clean, readable names |
| **Reorder Columns** | `Table.ReorderColumns` | Arrange columns in report order |
| **Duplicate Column** | `Table.DuplicateColumn` | Keep an original while transforming a copy |
| **Cast Type** | `Table.TransformColumnTypes` | Convert text to numbers or dates; choose **On error**: fail or null |
| **Split Column** | `Table.SplitColumn` / `Splitter.SplitTextByDelimiter` | Split a combined field such as `North-2026` |
| **Combine Columns** | `Table.CombineColumns` / `Combiner.CombineTextByDelimiter` | Build one key from several columns |
| **Custom Column** | `Table.AddColumn` | Add a calculated column with a custom expression |
| **Filter Rows** | `Table.SelectRows` | Keep rows that match a condition |
| **Sort Rows** | `Table.Sort` | Order rows for inspection or downstream steps |
| **Remove Duplicates** | `Table.Distinct` | Drop repeated rows |
| **Keep Top Rows** | `Table.FirstN` | Limit to the first N rows |
| **Replace Values** | `Table.ReplaceValue` / `Replacer.ReplaceValue` | Fix inconsistent labels or values |
| **Remove Null Rows** | `Table.SelectRows` (value not null) | Drop rows with missing values in the chosen column |
| **Fill Nulls** | `Table.FillDown` / `Table.FillUp` (or a literal value) | Fill gaps from adjacent rows or with a constant |
| **Text Transform** | `Text.Trim`, `Text.Upper`, `Text.Lower`, `Text.Length`, `Text.Replace`, `Text.Range` | Normalise text, extract substrings |
| **Date Extract** | `Date.Year`, `Date.QuarterOfYear`, `Date.Month`, `Date.Day` | Turn dates into year, quarter, month or day columns |
| **Date Add** | `Date.AddDays`, `Date.AddMonths`, `Date.AddYears` | Shift dates by a number of days, months or years |
| **Convert Timezone** | DataPrep timezone step (target timezone such as `UTC`) | Convert timestamps between time zones; not part of the bundled M subset |
| **Group By** | `Table.Group` | Aggregate rows by keys (`Sum`, `Count`, `Average`, `Minimum`, `Maximum`, `Distinct count`) |
| **Join Query** | `Table.NestedJoin` / `Table.Join` | Match rows of another query by keys; inner, left, right, full and semi/anti joins; optional **Fuzzy match** (Inner and Left only) |
| **Append Queries** | `Table.Combine` | Stack several queries with the same columns |
| **Pivot Column** | `Table.Pivot` | Turn values of one column into new columns |
| **Unpivot Columns** | `Table.Unpivot` | Turn wide columns into attribute/value rows |
| **Add Python/R Script Step…** | Script step (input `input.csv`, output `output.csv`) | Run a custom script; disabled until you enable scripts in Settings and confirm each step |

## DTL Editor

The **DTL Editor** lets you edit the same pipeline as a Power Query M-compatible script and convert it back to steps.

1. Select a query and click **DTL Editor** in the ribbon.
2. The editor opens with the title **DTL Editor — query (Power Query M compatible)**. Use **Load from Steps** to generate the script from the current pipeline, or **Parameters…** to manage query parameters.
3. Write or paste your script, then click **Validate & Preview**. The status reports a valid script with its columns and rows, or the reason it is not valid.
4. Scripts that use features outside the supported subset are labelled **DTL partial** or **DTL unsupported** and stay in the editor with your text preserved; they are never silently rewritten.
5. Click **Apply to Steps** to replace the query's steps with the script. If some bindings need review, the editor tells you how many and keeps the raw DTL so you can review before closing.
6. If you close with unapplied changes, a dialog **Discard unapplied DTL changes?** lets you keep editing or discard the script.

> DTL is compatible with a subset of Power Query M. The full list of supported functions is in the [ETL function reference](../../etl/functions/); the typed pipeline operations are listed in the [Transform operations reference](../../etl/operations/).

## Other tools in Data Preparation

- **From Examples** — enter a column name, a sample input and the expected output; DataPrep infers a step that you can review and add.
- **Advanced Editor…** — edit the query pipeline directly as JSON. Invalid JSON is reported with the exact parse error and nothing is applied.
- **Column Profile** — compute exact or sampled figures (nulls, distinct, range) for a loaded column; sampled figures are labelled as sampled.
- **Lineage & Folding** — inspect column lineage and query folding. Local files always run locally; folding at the source applies to capable SQL sources. **View Native Query** shows the folded statement when the connector exposes it.

## Limits and things to know

| Topic | Behaviour |
|---|---|
| Steps available in the UI | 25 step types in the operation list: the operations in the table above (including fuzzy joins). Script steps are added from the ribbon |
| Preview size | Preview shows up to 200 rows; full read consumes the whole query |
| Join diagnostics | A join reports duplicate keys on both sides and how many rows multiply; check the message before applying |
| Fuzzy match | Supports **Inner** and **Left** joins only; the **Threshold (0-1)** must be between 0 and 1 |
| Disabling a step | Not exposed in the window; remove the step instead (Undo restores it) |
| Local files | Never folded to the source; all local steps run locally |
| Script steps | Disabled by default. Enable **Run Python/R script steps in DataPrep** in **Settings > Data & Save**; each run asks for confirmation |
| Unchecked query | A query with **Load to model** unchecked stays as a staging query |

## Common messages

| Message | Cause | What to do |
|---|---|---|
| “No transform queries yet…” | The project has no queries | Click **Add CSV Source…** or create a query from a table |
| “Select a query first” | A step was added with no query selected | Select a query in the **Query** list |
| “Select a query or step to preview rows.” | **Preview** clicked without a query or step | Select a query or one of its steps |
| “Enter a threshold between 0 and 1.” | Invalid fuzzy threshold | Enter a number between 0 and 1 |
| “Fuzzy match supports Inner and Left joins only.” | Another join kind is selected with **Fuzzy match** | Use **Inner** or **Left**, or turn off fuzzy matching |
| “Invalid pipeline JSON: …” | Syntax error in **Advanced Editor…** | Fix the reported error; the pipeline is not changed |
| “Choose at least two different columns.” | Hierarchy or step needs distinct columns | Pick two or more different columns |

## Next steps

- [Semantic Model and DAX Measures](../semantic-modeling/)
- [Import Data and Connectors](../connectors/)
- [ETL function reference](../../etl/functions/)
- [Transform operations reference](../../etl/operations/)
- [Tutorials](../../tutorials/)
