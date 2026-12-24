---
title: "Power Query M compatibility"
description: "Which M functions you can use in Decode BI, what the labels mean, and which differences to know."
sidebar:
  label: "M compatibility"
---

Decode BI includes a local evaluator for a subset of **Power Query M** to prepare and transform data without leaving the app. This guide explains what to expect and which limits matter.

## What the labels mean

| Label | What it means for you |
|---|---|
| **Available** | You can use the function in your data preparation queries. |
| **Partial support** | Works for everyday cases; some optional arguments or advanced variants may be ignored or unavailable. |
| **Known difference** | Works, but in a specific case it behaves differently from Power Query M. The function page explains it. |
| **Not available** | Not implemented yet; calling it returns an error. |

There are **93 declared M functions**: most are available for everyday work (tables, lists, text, numbers, dates, and records), while a small group is missing or has documented differences.

## Differences to know

| Function / case | What happens in Decode BI | What to do |
|---|---|---|
| `Table.FromRows` | Expects columns first and rows second (like `#table`) | Check the argument order or use `#table` |
| `Table.Join` | Only distinguishes `Inner`, `LeftOuter`, `RightOuter`, and `FullOuter`; `Semi`/`Anti` kinds behave like `Inner` | Filter before joining if you need semi/anti |
| `Table.NestedJoin` | Flattens right-side columns instead of creating a nested table column | Use `Table.Join` or prepare columns beforehand |
| `Record.Field` with a missing field | Returns an error instead of a value catchable with `try … otherwise` | Check the field exists before accessing it |
| `Number.Round` | Rounds 0.5 away from zero and ignores the optional rounding mode | Adjust the calculation if you need banker's rounding |
| `Table.ReplaceValue` | Accepts the fourth argument but compares values simply | Test with a sample first |
| `Text.Range` | Clamps out-of-range offsets instead of throwing an error | Check the result for short text |
| `Table.Distinct`, `Table.Group`, `Table.Join` | Compare keys as formatted text, not exact structural equality | Review mixed types or decimals before grouping |

## Functions not available yet

These standard functions are not implemented yet or cannot be called directly in M queries:

`Table.TransformColumns`, `Table.ReplaceErrorValues`, `Table.SplitColumn`, `Table.CombineColumns`, `Table.ExpandTableColumn`, `Table.ExpandListColumn`, `Table.Pivot`, `Table.Transpose`, `Replacer.ReplaceValue`, `Replacer.ReplaceText`.

Several of them are available as steps in the **visual data preparation editor** (for example split/expand columns, pivot, or transpose). If you need an unavailable function, consider the visual steps or contact support.

## Unsupported constructs

- `try … catch` (error catching with `catch` is not available).
- Table row access by key `table{[Key = 1]}`.
- Column projection `table[[A], [B]]`; use **Select columns** or `Table.SelectColumns`.
- `#datetimezone(...)` and `#binary(...)` literals.

> **Transparency note:** Decode BI is not certified by or affiliated with Microsoft or Power Query. References to Power Query M only describe the supported formula language.
