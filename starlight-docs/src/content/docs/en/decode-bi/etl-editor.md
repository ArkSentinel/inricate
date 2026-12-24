---
title: Data preparation (ETL)
description: "How to clean, filter, combine, and transform tables before modeling them."
sidebar:
  label: Prepare data
---

The **Prepare data** view lets you transform tables step by step and see the result before applying it to the model. No code required.

## How it works

1. Open **Prepare data** from a table or **File > Data preparation…**.
2. Pick the source query or create a new one.
3. Add steps in order: each step transforms the previous result.
4. Choose **Preview** to inspect the first rows and each column profile.
5. Choose **Apply** to save the result as a model table.

## Available steps

| Step | What it is for |
|---|---|
| **Select columns** | Keep only the columns you need |
| **Filter rows** | Remove rows by a condition |
| **Rename column** | Give columns clear names |
| **Change type** | Convert text to number, date, boolean, etc. |
| **Sort** | Order rows by one or more columns |
| **Group** | Sum, count, average, min, or max by category |
| **Join** | Combine two tables on a shared key |
| **Pivot / Unpivot** | Turn rows into columns or columns into rows |
| **Replace values** | Fix text or empty values |
| **Calculated column** | Create a column with a simple expression |

## Typical example

To clean exported sales:

1. **Select columns** and drop internal fields.
2. **Filter rows** to exclude returns or negative amounts.
3. **Change type** for date and amount.
4. **Group** by month and category if you only need the summary.

## Tips

- Add small, clearly named steps; it is easier to fix one step than rebuild everything.
- Use **Preview** after each important change.
- Steps are saved in the project and can be edited again.
- If a transformation fails, check the specific step and the column types involved.
