---
title: FIRSTNONBLANK
description: "Returns the first value in Column sorted ascending where Expression is not BLANK."
sidebar:
  label: FIRSTNONBLANK
---

## 1. Name
`FIRSTNONBLANK`

## 2. Category
Aggregation & Statistical

## 3. Description
Returns the first value in Column sorted ascending where Expression is not BLANK.

## 4. Exact Syntax
```dax
FIRSTNONBLANK(Column, Expression)
```

## 5. Parameters
Column, Expression

## 6. Optional Parameters
None

## 7. Supported Types
Column + Expr

## 8. Return Type
Scalar / 1-row Table

## 9. Evaluation Semantics
Returns the first value in Column sorted ascending where Expression is not BLANK.

## 10. Behavior with BLANK
Skips BLANK.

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
FIRSTNONBLANK(Sales[OrderDate], [Total Revenue])
```

## 17. Practical Example
```dax
FIRSTNONBLANK(Products[ProductName], [Total Revenue])
```

## 18. Input Data
`Sales`

## 19. Expected Result
`2025-01-05`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.

## 22. Related Functions
None

## 23. Support Status
`SUPPORTED_LOCAL_ONLY` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/model/eval_scoped.rs:635`
- Tests: `tests/suite/dax_scenarios.rs`
