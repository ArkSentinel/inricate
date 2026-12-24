---
title: Modeling and DAX measures
description: "Relationships, date tables, measures, and parameters for analyzing your data."
sidebar:
  label: Modeling and DAX
---

The model connects your tables and defines the calculations behind visuals. This guide covers the practical workflow in the interface.

## Tables and relationships

1. Go to **Model**.
2. Drag a fact column onto the dimension key.
3. A **many-to-one** relationship is created and filters flow from the dimension to the fact table.
4. Use a relationship's context menu to activate, deactivate, or change its direction.

Tip: model in a star shape (one sales fact table surrounded by dimensions: products, customers, calendar).

## Date table

Mark a calendar table as a **date table** from its context menu. Pick the date column and, if available, year, quarter, and month columns. This enables time intelligence functions (`TOTALYTD`, `SAMEPERIODLASTYEAR`, and others).

## DAX measures

1. In the data pane, open the **Measures** menu and choose **New measure**.
2. Enter a clear name and the formula. Examples:
   ```dax
   Net sales = SUMX(Sales, Sales[Quantity] * Sales[Price] * (1 - Sales[Discount]))
   Average ticket = DIVIDE([Net sales], [Transactions])
   YoY change = DIVIDE([Net sales] - [Prior year sales], [Prior year sales])
   ```
3. Choose **Validate** to check syntax and references.
4. Choose **Save**.

Measures recalculate with page filters, slicers, and cross-selections.

## What-if parameters

Create a parameter from **Parameters** to test scenarios (for example a discount rate or a target). The parameter acts as a slider and can be used in formulas.

## Row-level security (optional)

If each user should see only part of the data, create roles with table filters and assign them to users or the exported file. Filters are applied by the local engine.

## Good practices

- Name tables and measures for the people reading the report.
- Avoid ambiguous or circular relationships; one active relationship per table pair.
- Validate measures with real data and check blank values (`BLANK`).
- Document important measures with a description.

See the [DAX reference](/docs/bi/en/ravel/functions/) and the [compatibility guide](/docs/bi/en/ravel/compatibility/).
