---
title: DAX compatibility
description: "Which DAX functions and behaviors you can use in Decode BI, what the availability labels mean, and where to check differences."
sidebar:
  label: DAX compatibility
---

Decode BI uses its own local DAX engine. It does not require Power BI Desktop, SSAS, or an Internet connection. The function reference is here to help you find the function you need and understand its behavior; **it is not a certification report or a promise of full parity with other products**.

## What the labels mean

Every function in the [DAX reference](../functions/) shows an availability label:

| Label | What it means for you |
|---|---|
| **Available** | You can use the function in measures and queries. Its page includes examples and documented behavior. |
| **Partial support** | It works for the documented cases; some advanced variants or combinations may not be supported yet. |
| **Known difference** | It works, but in a specific case it behaves differently from what you might expect from Microsoft DAX. The function page explains the detail. |
| **Decode BI extension** | A function specific to Decode BI that does not exist in standard DAX. |
| **Not available** | Not implemented in the current version. |

## What to expect

- Most everyday aggregation, logical, text, date, math, statistical, financial, and filter-context functions are available.
- Some advanced window functions, calculation groups, calculated columns, and row-level security features have documented limits.
- Edge cases (division by zero, `BLANK`, non-numeric text, or out-of-range dates) return a defined result or an explanatory error; see each function page.
- If a function is missing or marked **Not available**, try an alternative built from available functions or contact support.

## Tips when migrating measures

1. Start with the functions for your area (aggregations, `CALCULATE`, `FILTER`, time intelligence).
2. Test measures with **Validate** in the measure editor or in the **DAX Query** view.
3. If a function is marked **Partial support** or **Known difference**, read its page and test a representative case with your own data before relying on it.
4. For business-critical calculations, document the measure and compare it with an independent source (Excel, a database, or an existing report).

> **Transparency note:** Decode BI is not certified by or affiliated with Microsoft or Power BI. References to DAX and spreadsheet functions only describe the formula language.
