---
title: "Table.FromRows"
description: "Constructs a table from column names and row lists. Note that parameter order is `(columns, rows)` rather than Power Query M's `(rows, optional columns)`."
sidebar:
  label: "Table.FromRows"
---

## 1. Name
`Table.FromRows`

## 2. Category
Table

## 3. Description
Constructs a table from column names and row lists. Note that parameter order is `(columns, rows)` rather than Power Query M's `(rows, optional columns)`.

## 4. Exact Syntax
```powerquery
Table.FromRows(columns as list, rows as list) as table
```

## 5. Parameters
- `columns` (list of text): Passed as first argument in etl-transform (diverges from Power Query M)
- `rows` (list of list): Passed as second argument in etl-transform

## 6. Optional Parameters
None

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`table`

## 9. Evaluation Semantics
Constructs a table from column names and row lists. Note that parameter order is `(columns, rows)` rather than Power Query M's `(rows, optional columns)`.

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
Argument order is reversed relative to Power Query M: `m_eval.rs` shares the `#table` arm `(columns, rows)` instead of `(rows, optional columns)`.

## 16. Basic Example
```powerquery
let
    Result = Table.FromRows(columns, rows)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = Table.FromRows(columns, rows)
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
Compatibility status: `KNOWN_DIVERGENCE`. Argument order is reversed relative to Power Query M: `m_eval.rs` shares the `#table` arm `(columns, rows)` instead of `(rows, optional columns)`.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`KNOWN_DIVERGENCE` (Implementation status: `implemented`, Validation: `DECLARED_IMPLEMENTED`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:1625`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
