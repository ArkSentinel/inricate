---
title: "Decimal.From"
description: "Converts a value to exact fixed-point `Decimal` (`Decimal128` scale 4)."
sidebar:
  label: "Decimal.From"
---

## 1. Name
`Decimal.From`

## 2. Category
Number/Decimal/Int64

## 3. Description
Converts a value to exact fixed-point `Decimal` (`Decimal128` scale 4).

## 4. Exact Syntax
```powerquery
Decimal.From(value as any) as nullable number
```

## 5. Parameters
- `value` (any): Value to convert to Decimal128

## 6. Optional Parameters
None

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`nullable number`

## 9. Evaluation Semantics
Converts a value to exact fixed-point `Decimal` (`Decimal128` scale 4).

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
Optional `culture` second parameter is ignored; strips leading `$` and `,` and rescales to `Decimal(38, 4)`.

## 16. Basic Example
```powerquery
let
    Result = Decimal.From(value)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = Decimal.From(value)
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
Compatibility status: `PARTIAL`. Optional `culture` second parameter is ignored; strips leading `$` and `,` and rescales to `Decimal(38, 4)`.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`PARTIAL` (Implementation status: `implemented`, Validation: `DECLARED_IMPLEMENTED`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2369`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
