---
title: Semantic Model and DAX Measures
description: Build the semantic model in Decode BI — tables, columns, many-to-one relationships, date tables, hierarchies, field parameters, what-if parameters, DAX measures, validation and function categories.
sidebar:
  label: Semantic Model and DAX Measures
  order: 6
---

The semantic model is what reports query. It contains your tables and columns, the relationships between them, a marked date table for time intelligence, and the DAX measures you write. Work on it in the **Model** view (`Cmd+3`) and in the sidebar.

## Tables and columns

- The **Model** view has two modes: **Diagram** and **List**. **Auto-Layout** tidies the diagram.
- Click a table or a relationship line to show its **Properties** in the pane below the diagram: table summary, **Storage and refresh** (Import in memory, DirectQuery or Dual, applied with **Apply storage**), and **Remove table**.
- To edit a column, open **Column properties** (from the column context menu or the command palette): **Summary** (aggregation), **Data category**, **Sort by**, **Visibility** (**Hidden in field lists**) and **Sensitivity** (Unlabeled, Public, Internal, Confidential, Highly confidential). Click **Apply properties**.
- The **Data** view (`Cmd+2`) shows the loaded rows; in the **Data** pane you can search fields, check field definitions and set a column's **Sensitivity**.

![Model view of Decode BI with tables, relationship lines and Properties pane](/docs/bi/images/docs/model-en.webp)

## Relationships

Relationships filter a fact table (the many side, `*`) from a dimension table (the one side, `1`). Decode BI supports **many-to-one (`*:1`)** relationships.

### Add a relationship

1. Open the **Model** view (`Cmd+3`) and click **+ Add relationship…** in the diagram, or choose **Data > Add Relationship…** (`Shift+Cmd+R`).
2. Choose the **Many table** and **Many column** (for example `Sales[product_id]`).
3. Choose the **One table** and **One column** (for example `Products[id]`).
4. Click **Add**. The relationship line appears in the diagram.

To save time, click **Auto-detect**: Decode BI scans column names and adds the relationships it finds by key name, then tells you how many were created or that none were found.

### Rules and properties

| Rule | Behaviour |
|---|---|
| Cardinality | `*:1` (many-to-one) only. One-to-one and many-to-many are not offered in this version |
| Self-relationships | Refused: the two tables must be different |
| Cycles | Refused: a relationship that closes a loop is rejected |
| Several paths between two tables | Allowed (for example order date, ship date); only one relationship per table pair is active at a time |
| Activate or deactivate | Select the relationship and use **Enable** / **Disable** in **Properties**; activating a parallel relationship deactivates its sibling |
| Cross-filter direction | **Single (1 → *)** or **Both (bidirectional)** with **Change direction** |
| Edit or remove | **Edit relationship…**, **Remove relationship** (Undo restores it) |

Removing a relationship never deletes tables, columns or measures.

## Mark a date table

Time-intelligence functions and quick measures (month-, quarter-, year-to-date, same period last year) need a **date table**.

1. Import or create a table with one row per date and a date column (no gaps, no duplicates).
2. In the sidebar, right-click the date column and choose **Mark as Date Table**.
3. Quick measures and DAX date functions can now use that date column, for example `'Date'[Date]`.

If you pick a time-intelligence template without a marked date table, the Measure sheet shows **Mark a date table to use time intelligence.**

## Hierarchies, field parameters and what-if parameters

These model objects are created from the **Model** view toolbar:

| Object | How to create | What it does |
|---|---|---|
| **Hierarchy** | Click **+ Hierarchy**, choose a table and enter two or more comma-separated column levels (for example `Country, Region, City`) | Defines a model drill hierarchy used by visuals and drill down/up |
| **Field parameter** | Click **+ Field parameter**, give it a **Name**, a **Default table**, comma-separated **Columns** (`Table.Column` for another table) and/or **Measures**, then **Apply Changes** | Lets a visual switch between fields dynamically; manage existing ones with **Field parameters…** |
| **What-if parameter** | In the ribbon click **Parameter** (or **New Parameter…**), set **Name**, **Minimum**, **Maximum**, **Default** and **Increment**, then **Create** | Creates a new table with the numeric series and a companion measure; add a slicer on that field to drive calculations. Up to 10,000 values |
| **Modeling sheet** | Click **Modeling…** in the Model view | Opens tabs for **Calculation Groups**, **Perspectives**, **Calculated Columns & Tables** and **Security Roles** (see [Governance for Users](../governance/)) |

## Create and edit measures

Measures are DAX formulas evaluated in the filter context of whatever visual, page or filter is active.

### Create a measure

1. In the sidebar, right-click **Measures** and choose **New Measure…**, or click **New measure** in the ribbon. The **New Measure** sheet opens.
2. Fill in the measure:
   - **Name** — must be unique in the model (names are compared ignoring case and accents).
   - **Formula** — the DAX expression, for example `SUM(Sales[Amount])`.
   - **Description** — optional text explaining what the measure answers.
   - **Format** — optional display format, for example `#,##0.00`; **Dynamic format expression** is optional too.
   - **Folder** — optional display folder.
   - **Home table** — groups the measure in field lists; **Hide from field lists** hides it from the field pane while keeping it in visuals that already use it.
3. Optional: pick a **Quick measure** template in the sheet to generate an editable starting formula. Available templates: **Sum of a column**, **Average of a column**, **Minimum of a column**, **Maximum of a column**, **Median of a column**, **Standard deviation (sample)**, **Count of rows**, **Distinct count**, **Ratio**, **Percent of grand total**, **Month-to-date**, **Quarter-to-date**, **Year-to-date**, **Same period last year**, **Weighted average**, **Rolling 30-day average**, **Rank by measure**, **Star rating**.
4. Click **Validate** to check the formula against the open model. A valid formula shows **The formula is valid.**
5. Click **Save**. To change or delete a measure later, right-click it under **Measures** and choose **Edit…** or **Delete**.

If a renamed measure is used in another measure's formula, Decode BI refuses the rename and tells you which measures depend on it.

![New Measure sheet of Decode BI with name, quick measure template, formula editor and Validate button](/docs/bi/images/docs/measure-en.webp)

### Example measures

```dax
Total Sales = SUM(Sales[Amount])

Gross Margin = SUM(Sales[Amount]) - SUM(Sales[Cost])

Sales Margin % = DIVIDE([Gross Margin], [Total Sales], BLANK())

Online Sales = CALCULATE([Total Sales], Sales[Channel] = "Online")

Sales YTD = TOTALYTD([Total Sales], 'Date'[Date])

Sales Last Year = CALCULATE([Total Sales], SAMEPERIODLASTYEAR('Date'[Date]))
```

| Function | What it does here |
|---|---|
| `SUM` | Adds the values of a numeric column in the current filter context |
| `DIVIDE` | Divides safely; the third argument (`BLANK()`) is returned when the denominator is zero or blank |
| `CALCULATE` | Evaluates a measure under modified filters, for example only the `Online` channel |
| `TOTALYTD` | Accumulates a measure from the start of the year to the current date in the marked date table |
| `SAMEPERIODLASTYEAR` | Shifts the date context to the same period one year earlier |

## Model validation

The **Model** view shows a validation banner: **Model is valid**, or a summary with errors and warnings. Select the banner to see each finding with its severity and target.

| Finding | Meaning | What to do |
|---|---|---|
| Empty model | The project has no tables | Import data |
| Table with no columns | A declared table has zero columns | Re-import or remove the table |
| Isolated table | More than one table exists and one takes part in no relationship | Add a relationship if it should be related |
| Unknown table reference | A measure formula references a table that is not in the model | Fix or remove the reference |
| Unknown column reference | A formula references a column that does not exist | Fix the formula or rename the column |
| Visual references a missing measure | A visual uses a measure that was deleted | Update the visual or restore the measure |
| Unused measure | A measure is not used by any visual | Keep it as a model measure or remove it |

## DAX function categories

The full function list, with syntax and examples, is in the [DAX function reference](../../ravel/functions/). This table lists the categories you will use most.

| Category | Examples | Typical use |
|---|---|---|
| Aggregation | `SUM`, `AVERAGE`, `COUNT`, `COUNTROWS`, `DISTINCTCOUNT`, `MIN`, `MAX` | Summarise a column |
| Filter and context | [`CALCULATE`](../../ravel/functions/calculate/), `CALCULATETABLE`, `FILTER`, `ALL`, [`ALLSELECTED`](../../ravel/functions/allselected/), `REMOVEFILTERS`, `KEEPFILTERS` | Change or restrict the filter context |
| Math and division | [`DIVIDE`](../../ravel/functions/divide/), `ROUND`, `ABS`, `MOD`, `POWER` | Ratios, rounding and safe division |
| Logical | `IF`, `SWITCH`, `AND`, `OR`, `NOT`, `COALESCE`, `IFERROR` | Conditional results and blank handling |
| Text | `CONCATENATE`, `LEFT`, `RIGHT`, `MID`, `LEN`, `LOWER`, `UPPER`, `TRIM`, `FORMAT`, `SUBSTITUTE` | Build labels and clean text |
| Date and time | `TODAY`, `NOW`, `DATE`, `YEAR`, `MONTH`, `DAY`, [`TOTALYTD`](../../ravel/functions/totalytd/), `TOTALMTD`, `TOTALQTD`, [`SAMEPERIODLASTYEAR`](../../ravel/functions/sameperiodlastyear/), `DATEADD`, `DATESINPERIOD` | Calendar calculations and time intelligence |
| Relationship | [`RELATED`](../../ravel/functions/related/), `RELATEDTABLE`, `USERELATIONSHIP`, `CROSSFILTER` | Read values across relationships |
| Statistical | `MEDIAN`, `STDEV.S`, `PERCENTILE.INC`, `RANKX`, `TOPN` | Distributions and ranking |
| Table | `SUMMARIZE`, `SUMMARIZECOLUMNS`, `ADDCOLUMNS`, `SELECTCOLUMNS`, `VALUES`, `DISTINCT` | Build tables and iterate |
| Information | `ISBLANK`, `ISFILTERED`, `HASONEVALUE`, `SELECTEDVALUE`, `ISNUMBER` | Inspect context and values |

> Function coverage is documented for the bundled engine; check the reference page of a function before relying on advanced or newly added functions.

## Other views: Model Query and Model Definition

- **Model Query** (`Cmd+4`, rail **Query**): a read-only DAX query view. Type a query such as `EVALUATE INFO.TABLES()` or `EVALUATE ROW("Total", [Total Sales])` and click **Run**. Results show rows, columns and elapsed time. The same view is available as **View > Ask a Question…** (`Ask a Question`) for rule-based questions in plain language: type a question, click **Preview Plan**, then **Run**.
- **Model Definition** (`Cmd+5`, rail **TMDL**): a read-only view of the model as TMDL text, with **Refresh**, **Copy** and **Save TMDL…**. Editing the model from this view is not supported; use the Model view, the Modeling sheet or the Measure sheet.

## Common messages

| Message | Cause | What to do |
|---|---|---|
| “A measure named … already exists.” | Duplicate measure name (case/accent-insensitive) | Choose another name |
| “The formula is empty.” | Save or Validate with no formula | Type a DAX expression |
| “Enter a formula to validate.” | Validate clicked before writing | Write the formula |
| “Add a measure first.” | A visual or template needs a measure | Create a measure |
| “Mark a date table to use time intelligence.” | Time-intelligence quick measure without a date table | Mark a date table |
| “Choose two different tables.” | Relationship with the same table on both sides | Pick two different tables |
| “Choose a column on both sides.” | Relationship missing a column | Select the many and one columns |
| “No new relationships found by key name.” | Auto-detect found no matching keys | Add the relationship manually |
| “Choose at least two different columns.” | Hierarchy with fewer than two distinct levels | Enter two or more column levels |

## Next steps

- [Visualizations](../visualizations/)
- [Filters and Interactions](../filtering-interactions/)
- [Governance for Users](../governance/)
- [DAX function reference](../../ravel/functions/)
- [Tutorials](../../tutorials/)
