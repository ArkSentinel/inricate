---
title: "Table.Group"
description: "Groups rows by key columns and evaluates each aggregate function against the group sub-table."
sidebar:
  label: "Table.Group"
---

## 1. Name
`Table.Group`

## 2. Category
Table

## 3. Description
Groups rows by key columns and evaluates each aggregate function against the group sub-table.

## 4. Exact Syntax
```powerquery
Table.Group(table as table, key as list, aggregatedColumns as list) as table
```

## 5. Parameters
- `table` (table): Input table
- `key` (list of text): Grouping key column names
- `aggregatedColumns` (list of list): Entries `{outputName, aggregatorFn, optional type}` receiving a sub-table

## 6. Optional Parameters
None

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`table`

## 9. Evaluation Semantics
Groups rows by key columns and evaluates each aggregate function against the group sub-table.

## 10. Behavior with BLANK / null
Propagates `null` on nullable scalar functions or skips `null` in list aggregations as implemented in `m_eval.rs`.

## 11. Null and Empty Value Handling
Empty lists/tables return empty structures or `0`/`null` depending on the function.

## 12. Type Conversions
Runtime dynamic typing (`MValue`); explicit type conversion functions (`Number.From`, `Text.From`, `Date.From`) do not accept `culture` parameters.

## 13. Error Behavior
Raises `TransformError` / `Expression.Error` on type mismatch, arity error, or stub invocation.

## 14. Evaluation Context Interaction
Evaluated row-wise in memory inside standalone `MContext`; not wired directly into `TransformEngine` or `etl-cli`.

## 15. Restrictions
Optional `groupKind` (`GroupKind.Local`) and `comparer` parameters are ignored; groups are keyed by formatted key text in sorted `BTreeMap` order.

## 16. Basic Example
```powerquery
let
    Result = Table.Group(table, key, aggregatedColumns)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = Table.Group(table, key, aggregatedColumns)
in
    Result
```

## 18. Input Data
In-memory `MValue` inputs matching parameter signature.

## 19. Expected Result
Value of type `table` (verified in `m_eval.rs` unit/integration suite)

## 20. Edge Cases
See `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs` and `m_and_session.rs`.

## 21. Known Differences vs Microsoft Power Query M
Compatibility status: `PARTIAL`. Optional `groupKind` (`GroupKind.Local`) and `comparer` parameters are ignored; groups are keyed by formatted key text in sorted `BTreeMap` order.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`PARTIAL` (Implementation status: `implemented`, Validation: `TESTED_IN_SUITE`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2007`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
