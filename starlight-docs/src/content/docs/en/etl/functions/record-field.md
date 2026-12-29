---
title: "Record.Field"
description: "Returns the value of `field` in `record`. Diverges from Power Query M because missing fields raise a host `TransformError` not caught by `try ... otherwise`."
sidebar:
  label: "Record.Field"
---

## 1. Name
`Record.Field`

## 2. Category
Record

## 3. Description
Returns the value of `field` in `record`. Diverges from Power Query M because missing fields raise a host `TransformError` not caught by `try ... otherwise`.

## 4. Exact Syntax
```powerquery
Record.Field(record as record, field as text) as any
```

## 5. Parameters
- `record` (record): Source record
- `field` (text): Field name to look up

## 6. Optional Parameters
None

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`any`

## 9. Evaluation Semantics
Returns the value of `field` in `record`. Diverges from Power Query M because missing fields raise a host `TransformError` not caught by `try ... otherwise`.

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
When `field` is missing from `record`, returns `Err(TransformError::InvalidInput)` rather than `MValue::Error`, so `try Record.Field(...) otherwise ...` does NOT catch a missing-field lookup.

## 16. Basic Example
```powerquery
let
    Result = Record.Field(record, field)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = Record.Field(record, field)
in
    Result
```

## 18. Input Data
In-memory `MValue` inputs matching parameter signature.

## 19. Expected Result
Value of type `any` (verified in `m_eval.rs` unit/integration suite)

## 20. Edge Cases
See `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs` and `m_and_session.rs`.

## 21. Known Differences vs Microsoft Power Query M
Compatibility status: `KNOWN_DIVERGENCE`. When `field` is missing from `record`, returns `Err(TransformError::InvalidInput)` rather than `MValue::Error`, so `try Record.Field(...) otherwise ...` does NOT catch a missing-field lookup.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`KNOWN_DIVERGENCE` (Implementation status: `implemented`, Validation: `TESTED_IN_SUITE`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2580`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
