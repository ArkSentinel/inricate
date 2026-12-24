---
title: "Number.From"
description: "Converts a compatible value or numeric string into `Int64`, `Decimal`, or `Number`."
sidebar:
  label: "Number.From"
---

## 1. Name
`Number.From`

## 2. Category
Number/Decimal/Int64

## 3. Description
Converts a compatible value or numeric string into `Int64`, `Decimal`, or `Number`.

## 4. Exact Syntax
```powerquery
Number.From(value as any) as nullable number
```

## 5. Parameters
- `value` (any): Number, Logical, or numeric Text

## 6. Optional Parameters
None

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`nullable number`

## 9. Evaluation Semantics
Converts a compatible value or numeric string into `Int64`, `Decimal`, or `Number`.

## 10. Behavior with BLANK / null
Propagates `null` on nullable scalar functions or skips `null` in list aggregations as implemented in el motor M local.

## 11. Null and Empty Value Handling
Empty lists/tables return empty structures or `0`/`null` depending on the function.

## 12. Type Conversions
Runtime dynamic typing (`MValue`); explicit type conversion functions (`Number.From`, `Text.From`, `Date.From`) do not accept `culture` parameters.

## 13. Error Behavior
Raises `TransformError` / `Expression.Error` on type mismatch, arity error, or stub invocation.

## 14. Evaluation Context Interaction
Evaluated row-wise in memory inside standalone `MContext`; not wired directly into `TransformEngine` or `etl-cli`.

## 15. Restrictions
Optional `culture` second parameter is ignored; parses integer, decimal lexeme, or f64 text.

## 16. Basic Example
```powerquery
let
    Result = Number.From(value)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = Number.From(value)
in
    Result
```

## 18. Input Data
In-memory `MValue` inputs matching parameter signature.

## 19. Expected Result
Value of type `nullable number` 

## 20. Edge Cases
Edge-case behavior follows the M compatibility documentation.

## 21. Known Differences vs Microsoft Power Query M
Availability: `Partial support`. Optional `culture` second parameter is ignored; parses integer, decimal lexeme, or f64 text.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`Partial support`

## 24. Version Introduced
`0.1.0` (el motor de preparación de datos)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2342`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
