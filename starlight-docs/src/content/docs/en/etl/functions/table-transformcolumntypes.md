---
title: "Table.TransformColumnTypes"
description: "Casts specified columns to target M types."
sidebar:
  label: "Table.TransformColumnTypes"
---

## 1. Name
`Table.TransformColumnTypes`

## 2. Category
Table

## 3. Description
Casts specified columns to target M types.

## 4. Exact Syntax
```powerquery
Table.TransformColumnTypes(table as table, typeTransformations as list) as table
```

## 5. Parameters
- `table` (table): Input table
- `typeTransformations` (list of list): List of `{columnName, typeValue}` pairs

## 6. Optional Parameters
None

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`table`

## 9. Evaluation Semantics
Casts specified columns to target M types.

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
Optional `culture` third parameter is ignored. Supports `Int64.Type`, `Number.Type`/`number`, `Decimal.Type`/`Currency.Type`, `Text.Type`/`text`, `Logical.Type`/`logical`, `Date.Type`/`date`, and `DateTime.Type`/`datetime`.

## 16. Basic Example
```powerquery
let
    Result = Table.TransformColumnTypes(table, typeTransformations)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = Table.TransformColumnTypes(table, typeTransformations)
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
Compatibility status: `PARTIAL`. Optional `culture` third parameter is ignored. Supports `Int64.Type`, `Number.Type`/`number`, `Decimal.Type`/`Currency.Type`, `Text.Type`/`text`, `Logical.Type`/`logical`, `Date.Type`/`date`, and `DateTime.Type`/`datetime`.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`PARTIAL` (Implementation status: `implemented`, Validation: `DECLARED_IMPLEMENTED`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:1967`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
