---
title: "Table.AddColumn"
description: "Evaluates `columnGenerator` for each row record and appends the resulting column to the table."
sidebar:
  label: "Table.AddColumn"
---

## 1. Name
`Table.AddColumn`

## 2. Category
Table

## 3. Description
Evaluates `columnGenerator` for each row record and appends the resulting column to the table.

## 4. Exact Syntax
```powerquery
Table.AddColumn(table as table, newColumnName as text, columnGenerator as function) as table
```

## 5. Parameters
- `table` (table): Input table
- `newColumnName` (text): Name of appended column
- `columnGenerator` (function): Function receiving each row as a record

## 6. Optional Parameters
None

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`table`

## 9. Evaluation Semantics
Evaluates `columnGenerator` for each row record and appends the resulting column to the table.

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
Optional `columnType` fourth parameter is ignored; the output column Arrow type is inferred from generated values.

## 16. Basic Example
```powerquery
let
    Result = Table.AddColumn(table, newColumnName, columnGenerator)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = Table.AddColumn(table, newColumnName, columnGenerator)
in
    Result
```

## 18. Input Data
In-memory `MValue` inputs matching parameter signature.

## 19. Expected Result
Value of type `table` 

## 20. Edge Cases
Edge-case behavior follows the M compatibility documentation.

## 21. Known Differences vs Microsoft Power Query M
Availability: `Partial support`. Optional `columnType` fourth parameter is ignored; the output column Arrow type is inferred from generated values.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`Partial support`

## 24. Version Introduced
`0.1.0` (el motor de preparación de datos)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:1770`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
