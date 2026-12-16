---
title: "Record.HasFields"
description: "Checks whether a record contains a given field name or all field names in a list."
sidebar:
  label: "Record.HasFields"
---

## 1. Name
`Record.HasFields`

## 2. Category
Record

## 3. Description
Checks whether a record contains a given field name or all field names in a list.

## 4. Exact Syntax
```powerquery
Record.HasFields(record as record, fields as any) as logical
```

## 5. Parameters
- `record` (record): Source record
- `fields` (text or list): Single field name or list of field names

## 6. Optional Parameters
None

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`logical`

## 9. Evaluation Semantics
Checks whether a record contains a given field name or all field names in a list.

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
    Result = Record.HasFields(record, fields)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = Record.HasFields(record, fields)
in
    Result
```

## 18. Input Data
In-memory `MValue` inputs matching parameter signature.

## 19. Expected Result
Value of type `logical` (verified in `m_eval.rs` unit/integration suite)

## 20. Edge Cases
See `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs` and `m_and_session.rs`.

## 21. Known Differences vs Microsoft Power Query M
Compatibility status: `SUPPORTED_LOCAL_ONLY`. None documented.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`SUPPORTED_LOCAL_ONLY` (Implementation status: `implemented`, Validation: `TESTED_IN_SUITE`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2606`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
