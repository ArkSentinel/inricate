---
title: "Text.Range"
description: "Extracts a substring starting at 0-based `offset` with optional length `count`."
sidebar:
  label: "Text.Range"
---

## 1. Name
`Text.Range`

## 2. Category
Text

## 3. Description
Extracts a substring starting at 0-based `offset` with optional length `count`.

## 4. Exact Syntax
```powerquery
Text.Range(text as nullable text, offset as number, optional count as number) as nullable text
```

## 5. Parameters
- `text` (nullable text): Input text
- `offset` (number): 0-based character offset

## 6. Optional Parameters
- `count` (number): Optional character count

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`nullable text`

## 9. Evaluation Semantics
Extracts a substring starting at 0-based `offset` with optional length `count`.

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
Out-of-bounds offset or count clamps cleanly to empty/available characters rather than raising `Expression.Error`.

## 16. Basic Example
```powerquery
let
    Result = Text.Range(text, offset, count)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = Text.Range(text, offset, count)
in
    Result
```

## 18. Input Data
In-memory `MValue` inputs matching parameter signature.

## 19. Expected Result
Value of type `nullable text` (verified in `m_eval.rs` unit/integration suite)

## 20. Edge Cases
See `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs` and `m_and_session.rs`.

## 21. Known Differences vs Microsoft Power Query M
Compatibility status: `SUPPORTED_LOCAL_ONLY`. Out-of-bounds offset or count clamps cleanly to empty/available characters rather than raising `Expression.Error`.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`SUPPORTED_LOCAL_ONLY` (Implementation status: `implemented`, Validation: `TESTED_IN_SUITE`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2548`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
