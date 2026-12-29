---
title: "List.Average"
description: "Computes the floating-point arithmetic mean of numeric elements in a list, or `null` if empty."
sidebar:
  label: "List.Average"
---

## 1. Name
`List.Average`

## 2. Category
List

## 3. Description
Computes the floating-point arithmetic mean of numeric elements in a list, or `null` if empty.

## 4. Exact Syntax
```powerquery
List.Average(list as list) as nullable number
```

## 5. Parameters
- `list` (list): List of numeric values

## 6. Optional Parameters
None

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`nullable number`

## 9. Evaluation Semantics
Computes the floating-point arithmetic mean of numeric elements in a list, or `null` if empty.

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
Optional `precision` second argument is ignored; always computes an IEEE 754 `f64` (`MValue::Number`) average and skips non-numeric/null items.

## 16. Basic Example
```powerquery
let
    Result = List.Average(list)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = List.Average(list)
in
    Result
```

## 18. Input Data
In-memory `MValue` inputs matching parameter signature.

## 19. Expected Result
Value of type `nullable number` (verified in `m_eval.rs` unit/integration suite)

## 20. Edge Cases
See `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs` and `m_and_session.rs`.

## 21. Known Differences vs Microsoft Power Query M
Compatibility status: `PARTIAL`. Optional `precision` second argument is ignored; always computes an IEEE 754 `f64` (`MValue::Number`) average and skips non-numeric/null items.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`PARTIAL` (Implementation status: `implemented`, Validation: `DECLARED_IMPLEMENTED`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2176`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
