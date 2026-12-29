---
title: "Table.RowCount"
description: "Returns the total number of rows across all Arrow batches in the table."
sidebar:
  label: "Table.RowCount"
---

## 1. Name
`Table.RowCount`

## 2. Category
Table

## 3. Description
Returns the total number of rows across all Arrow batches in the table.

## 4. Exact Syntax
```powerquery
Table.RowCount(table as table) as number
```

## 5. Parameters
- `table` (table): Input table

## 6. Optional Parameters
None

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`number`

## 9. Evaluation Semantics
Returns the total number of rows across all Arrow batches in the table.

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
None documented.

## 16. Basic Example
```powerquery
let
    Result = Table.RowCount(table)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = Table.RowCount(table)
in
    Result
```

## 18. Input Data
In-memory `MValue` inputs matching parameter signature.

## 19. Expected Result
Value of type `number` (verified in `m_eval.rs` unit/integration suite)

## 20. Edge Cases
See `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs` and `m_and_session.rs`.

## 21. Known Differences vs Microsoft Power Query M
Compatibility status: `SUPPORTED_LOCAL_ONLY`. None documented.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`SUPPORTED_LOCAL_ONLY` (Implementation status: `implemented`, Validation: `DECLARED_IMPLEMENTED`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:1671`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
