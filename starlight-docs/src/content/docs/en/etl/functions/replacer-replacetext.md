---
title: "Replacer.ReplaceText"
description: "Declared stub. Direct invocation returns `Expression.Error`."
sidebar:
  label: "Replacer.ReplaceText"
---

## 1. Name
`Replacer.ReplaceText`

## 2. Category
Splitter/Combiner/Replacer/Error

## 3. Description
Declared stub. Direct invocation returns `Expression.Error`.

## 4. Exact Syntax
```powerquery
Replacer.ReplaceText(text as nullable text, old as text, new as text) as nullable text
```

## 5. Parameters
- `text` (nullable text): Target text
- `old` (text): Old substring
- `new` (text): New substring

## 6. Optional Parameters
None

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`nullable text`

## 9. Evaluation Semantics
Registered in BUILTINS as a stub; calling it raises `Expression.Error` (`not implemented yet`).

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
Declared in `BUILTINS` (`m_eval.rs:493`) but not implemented in `invoke_builtin`; direct invocation returns `Expression.Error`.

## 16. Basic Example
```powerquery
// Replacer.ReplaceText is declared in BUILTINS as a stub and raises Expression.Error at runtime.
```

## 17. Practical Example
```powerquery
// Replacer.ReplaceText is declared in BUILTINS as a stub and raises Expression.Error at runtime.
```

## 18. Input Data
In-memory `MValue` inputs matching parameter signature.

## 19. Expected Result
Expression.Error: built-in is not implemented yet

## 20. Edge Cases
See `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs` and `m_and_session.rs`.

## 21. Known Differences vs Microsoft Power Query M
Compatibility status: `UNSUPPORTED`. Declared in `BUILTINS` (`m_eval.rs:493`) but not implemented in `invoke_builtin`; direct invocation returns `Expression.Error`.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`UNSUPPORTED` (Implementation status: `stub`, Validation: `DECLARED_STUB`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:493`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
