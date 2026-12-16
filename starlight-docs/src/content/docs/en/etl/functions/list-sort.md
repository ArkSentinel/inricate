---
title: "List.Sort"
description: "Sorts a list in ascending or descending order."
sidebar:
  label: "List.Sort"
---

## 1. Name
`List.Sort`

## 2. Category
List

## 3. Description
Sorts a list in ascending or descending order.

## 4. Exact Syntax
```powerquery
List.Sort(list as list, optional comparisonCriteria as number) as list
```

## 5. Parameters
- `list` (list): Input list

## 6. Optional Parameters
- `comparisonCriteria` (number): `Order.Ascending` (0, default) or `Order.Descending` (1)

## 7. Supported Types
Dynamic `MValue` (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Return Type
`list`

## 9. Evaluation Semantics
Sorts a list in ascending or descending order.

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
Custom comparison functions or `{criteria, order}` lists are not supported; only `Order.Ascending` (0) and `Order.Descending` (1) are recognized.

## 16. Basic Example
```powerquery
let
    Result = List.Sort(list, comparisonCriteria)
in
    Result
```

## 17. Practical Example
```powerquery
let
    Result = List.Sort(list, comparisonCriteria)
in
    Result
```

## 18. Input Data
In-memory `MValue` inputs matching parameter signature.

## 19. Expected Result
Value of type `list` (verified in `m_eval.rs` unit/integration suite)

## 20. Edge Cases
See `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs` and `m_and_session.rs`.

## 21. Known Differences vs Microsoft Power Query M
Compatibility status: `PARTIAL`. Custom comparison functions or `{criteria, order}` lists are not supported; only `Order.Ascending` (0) and `Order.Descending` (1) are recognized.

## 22. Related Functions
See [ETL M Function Index](../).

## 23. Support Status
`PARTIAL` (Implementation status: `implemented`, Validation: `TESTED_IN_SUITE`)

## 24. Version Introduced
`0.1.0` (`etl-transform`)

## 25. Internal Implementation and Test References
- Source: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2515`
- Tests: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
