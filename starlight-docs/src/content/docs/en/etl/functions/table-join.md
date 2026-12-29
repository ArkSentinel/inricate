---
title: "Table.Join"
description: "Joins two tables on key columns. Supports Inner, LeftOuter, RightOuter, and FullOuter; Semi/Anti join kinds silently fall back to Inner."
sidebar:
  label: "Table.Join"
---

## 1. Name
`Table.Join`

## 2. Category
Table

## 3. Description
Joins two tables on key columns. Supports Inner, LeftOuter, RightOuter, and FullOuter; Semi/Anti join kinds silently fall back to Inner.

## 4. Exact Syntax
```powerquery
Table.Join(table1 as table, key1 as list, table2 as table, key2 as list, optional joinKind as number) as table
```

## 5. Parameters
- `table1` (table): Left table
- `key1` (list of text): Left key column names
- `table2` (table): Right table
- `key2` (list of text): Right key column names

## 6. Optional Parameters
- `joinKind` (number): Defaults to `JoinKind.Inner` (0); only 0..=3 are distinct

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`table`

## 9. Evaluation Semantics
Joins two tables on key columns. Supports Inner, LeftOuter, RightOuter, and FullOuter; Semi/Anti join kinds silently fall back to Inner.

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
Only `JoinKind.Inner` (0), `JoinKind.LeftOuter` (1), `JoinKind.RightOuter` (2), and `JoinKind.FullOuter` (3) are handled; `LeftAnti` (4), `RightAnti` (5), `LeftSemi` (6), and `RightSemi` (7) silently fall back to `Inner`.; Colliding right column names are automatically prefixed with `right.` instead of raising an error; `joinAlgorithm` and `keyEqualityComparers` are ignored.

## 16. Basic Example
```powerquery
let
    Result = Table.Join(table1, key1, table2, key2, joinKind)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = Table.Join(table1, key1, table2, key2, joinKind)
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
Compatibility status: `KNOWN_DIVERGENCE`. Only `JoinKind.Inner` (0), `JoinKind.LeftOuter` (1), `JoinKind.RightOuter` (2), and `JoinKind.FullOuter` (3) are handled; `LeftAnti` (4), `RightAnti` (5), `LeftSemi` (6), and `RightSemi` (7) silently fall back to `Inner`.; Colliding right column names are automatically prefixed with `right.` instead of raising an error; `joinAlgorithm` and `keyEqualityComparers` are ignored.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`KNOWN_DIVERGENCE` (Implementation status: `partial`, Validation: `DECLARED_IMPLEMENTED`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2074`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
