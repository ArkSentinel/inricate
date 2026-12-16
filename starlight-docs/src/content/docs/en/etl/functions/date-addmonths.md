---
title: "Date.AddMonths"
description: "Adds months to a `Date` or `DateTime`, clamping days to valid month boundaries."
sidebar:
  label: "Date.AddMonths"
---

## 1. Name
`Date.AddMonths`

## 2. Category
Date/DateTime

## 3. Description
Adds months to a `Date` or `DateTime`, clamping days to valid month boundaries.

## 4. Exact Syntax
```powerquery
Date.AddMonths(dateTime as any, numberOfMonths as number) as nullable date
```

## 5. Parameters
- `dateTime` (nullable date or datetime): Base Date or DateTime
- `numberOfMonths` (number): Signed integer month offset

## 6. Optional Parameters
None

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`nullable date`

## 9. Evaluation Semantics
Adds months to a `Date` or `DateTime`, clamping days to valid month boundaries.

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
Always returns `MValue::Date` and clamps end-of-month days to the target month length (leap-year aware).

## 16. Basic Example
```powerquery
let
    Result = Date.AddMonths(dateTime, numberOfMonths)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = Date.AddMonths(dateTime, numberOfMonths)
in
    Result
```

## 18. Input Data
In-memory `MValue` inputs matching parameter signature.

## 19. Expected Result
Value of type `nullable date` (verified in `m_eval.rs` unit/integration suite)

## 20. Edge Cases
See `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs` and `m_and_session.rs`.

## 21. Known Differences vs Microsoft Power Query M
Compatibility status: `SUPPORTED_LOCAL_ONLY`. Always returns `MValue::Date` and clamps end-of-month days to the target month length (leap-year aware).

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`SUPPORTED_LOCAL_ONLY` (Implementation status: `implemented`, Validation: `TESTED_IN_SUITE`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2410`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
