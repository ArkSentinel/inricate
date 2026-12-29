---
title: "Table.Sort"
description: "Sorts table rows by one or more columns with explicit ascending or descending order."
sidebar:
  label: "Table.Sort"
---

## 1. Name
`Table.Sort`

## 2. Category
Table

## 3. Description
Sorts table rows by one or more columns with explicit ascending or descending order.

## 4. Exact Syntax
```powerquery
Table.Sort(table as table, comparisonCriteria as list) as table
```

## 5. Parameters
- `table` (table): Input table
- `comparisonCriteria` (list): List of column names or `{column, Order.Ascending|Order.Descending}` pairs

## 6. Optional Parameters
None

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`table`

## 9. Evaluation Semantics
Sorts table rows by one or more columns with explicit ascending or descending order.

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
Custom comparison functions and single-text shorthand without a list are not supported; `null` always sorts before non-null values in ascending order.

## 16. Basic Example
```powerquery
let
    Result = Table.Sort(table, comparisonCriteria)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = Table.Sort(table, comparisonCriteria)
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
Compatibility status: `PARTIAL`. Custom comparison functions and single-text shorthand without a list are not supported; `null` always sorts before non-null values in ascending order.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`PARTIAL` (Implementation status: `implemented`, Validation: `TESTED_IN_SUITE`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:1909`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
