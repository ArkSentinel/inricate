---
title: "Table.AddIndexColumn"
description: "Appends a sequential integer index column starting at `initialValue` with step `increment`."
sidebar:
  label: "Table.AddIndexColumn"
---

## 1. Name
`Table.AddIndexColumn`

## 2. Category
Table

## 3. Description
Appends a sequential integer index column starting at `initialValue` with step `increment`.

## 4. Exact Syntax
```powerquery
Table.AddIndexColumn(table as table, newColumnName as text, optional initialValue as number, optional increment as number) as table
```

## 5. Parameters
- `table` (table): Input table
- `newColumnName` (text): Name of index column

## 6. Optional Parameters
- `initialValue` (number): Defaults to 0
- `increment` (number): Defaults to 1

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`table`

## 9. Evaluation Semantics
Appends a sequential integer index column starting at `initialValue` with step `increment`.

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
Optional `columnType` fifth parameter is ignored; always emits `Int64`.

## 16. Basic Example
```powerquery
let
    Result = Table.AddIndexColumn(table, newColumnName, initialValue, increment)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = Table.AddIndexColumn(table, newColumnName, initialValue, increment)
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
Compatibility status: `PARTIAL`. Optional `columnType` fifth parameter is ignored; always emits `Int64`.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`PARTIAL` (Implementation status: `implemented`, Validation: `DECLARED_IMPLEMENTED`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2141`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
