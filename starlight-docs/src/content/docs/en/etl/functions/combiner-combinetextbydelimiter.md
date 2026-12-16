---
title: "Combiner.CombineTextByDelimiter"
description: "Returns a function that combines a list of text/scalar items into one string using `delimiter`."
sidebar:
  label: "Combiner.CombineTextByDelimiter"
---

## 1. Name
`Combiner.CombineTextByDelimiter`

## 2. Category
Splitter/Combiner/Replacer/Error

## 3. Description
Returns a function that combines a list of text/scalar items into one string using `delimiter`.

## 4. Exact Syntax
```powerquery
Combiner.CombineTextByDelimiter(delimiter as text) as function
```

## 5. Parameters
- `delimiter` (text): Delimiter string; defaults to empty string if omitted

## 6. Optional Parameters
None

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`function`

## 9. Evaluation Semantics
Returns a function that combines a list of text/scalar items into one string using `delimiter`.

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
Optional `quoteStyle` parameter is ignored; returns a configured combiner function `MFunction::Configured { kind: "combiner" }`.

## 16. Basic Example
```powerquery
let
    Result = Combiner.CombineTextByDelimiter(delimiter)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = Combiner.CombineTextByDelimiter(delimiter)
in
    Result
```

## 18. Input Data
In-memory `MValue` inputs matching parameter signature.

## 19. Expected Result
Value of type `function` (verified in `m_eval.rs` unit/integration suite)

## 20. Edge Cases
See `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs` and `m_and_session.rs`.

## 21. Known Differences vs Microsoft Power Query M
Compatibility status: `PARTIAL`. Optional `quoteStyle` parameter is ignored; returns a configured combiner function `MFunction::Configured { kind: "combiner" }`.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`PARTIAL` (Implementation status: `implemented`, Validation: `DECLARED_IMPLEMENTED`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2874`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
