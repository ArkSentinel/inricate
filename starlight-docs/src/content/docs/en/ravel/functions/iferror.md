---
title: IFERROR
description: "Evaluates Value and returns ValueIfError if Value raises an evaluation error."
sidebar:
  label: IFERROR
---

## 1. Name
`IFERROR`

## 2. Category
Logical

## 3. Description
Evaluates Value and returns ValueIfError if Value raises an evaluation error.

## 4. Exact Syntax
```dax
IFERROR(Value, ValueIfError)
```

## 5. Parameters
Value, ValueIfError

## 6. Optional Parameters
None

## 7. Supported Types
Any

## 8. Return Type
Any

## 9. Evaluation Semantics
Evaluates Value and returns ValueIfError if Value raises an evaluation error.

## 10. Behavior with BLANK
Does not catch BLANK; BLANK passes through unchanged.

## 11. Null and Empty Value Handling
Ravel represents missing/null values as BLANK; empty strings ("") are distinct from BLANK.

## 12. Type Conversions
Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.

## 13. Error Behavior
Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.

## 14. Evaluation Context Interaction
Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.

## 15. Restrictions
Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).

## 16. Basic Example
```dax
IFERROR(1 / 0, -1)
```

## 17. Practical Example
```dax
IFERROR(VALUE(Sales[Code]), 0)
```

## 18. Input Data
`1 / 0`

## 19. Expected Result
`-1`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.

## 22. Related Functions
[`ISERROR`](../iserror/), [`ERROR`](../error/), [`DIVIDE`](../divide/)

## 23. Support Status
`SUPPORTED_VERIFIED` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/runtime/mod.rs:467, src/runtime/logic.rs:163`
- Tests: `tests/suite/structured_errors.rs`
