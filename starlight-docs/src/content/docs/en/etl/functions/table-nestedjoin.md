---
title: "Table.NestedJoin"
description: "Performs a flattened join rather than returning a nested `Table` column, ignoring `newColumnName` and falling back Semi/Anti kinds to Inner."
sidebar:
  label: "Table.NestedJoin"
---

## 1. Name
`Table.NestedJoin`

## 2. Category
Table

## 3. Description
Performs a flattened join rather than returning a nested `Table` column, ignoring `newColumnName` and falling back Semi/Anti kinds to Inner.

## 4. Exact Syntax
```powerquery
Table.NestedJoin(table1 as table, key1 as list, table2 as table, key2 as list, newColumnName as text, optional joinKind as number) as table
```

## 5. Parameters
- `table1` (table): Left table
- `key1` (list of text): Left key column names
- `table2` (table): Right table
- `key2` (list of text): Right key column names
- `newColumnName` (text): Accepted for positional alignment but ignored

## 6. Optional Parameters
- `joinKind` (number): Defaults to `JoinKind.LeftOuter` (1)

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`table`

## 9. Evaluation Semantics
Performs a flattened join rather than returning a nested `Table` column, ignoring `newColumnName` and falling back Semi/Anti kinds to Inner.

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
Shares the `Table.Join` arm and immediately flattens right-hand columns (prefixing collisions with `right.`) instead of producing a nested table column named `newColumnName`.; `JoinKind.LeftAnti`, `RightAnti`, `LeftSemi`, and `RightSemi` silently fall back to `Inner`.

## 16. Basic Example
```powerquery
let
    Result = Table.NestedJoin(table1, key1, table2, key2, newColumnName, joinKind)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = Table.NestedJoin(table1, key1, table2, key2, newColumnName, joinKind)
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
Compatibility status: `KNOWN_DIVERGENCE`. Shares the `Table.Join` arm and immediately flattens right-hand columns (prefixing collisions with `right.`) instead of producing a nested table column named `newColumnName`.; `JoinKind.LeftAnti`, `RightAnti`, `LeftSemi`, and `RightSemi` silently fall back to `Inner`.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`KNOWN_DIVERGENCE` (Implementation status: `partial`, Validation: `DECLARED_IMPLEMENTED`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2074`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
