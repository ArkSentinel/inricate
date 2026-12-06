---
title: IRR
description: "Periodic internal rate of return (Ravel extension)."
sidebar:
  label: IRR
---

## 1. Name
`IRR`

## 2. Category
Financial

## 3. Description
Periodic internal rate of return (Ravel extension).

## 4. Exact Syntax
```dax
IRR(Table, Values[, Guess])
```

## 5. Parameters
Table, Values

## 6. Optional Parameters
Guess

## 7. Supported Types
Table + Expr

## 8. Return Type
Number

## 9. Evaluation Semantics
Periodic internal rate of return (Ravel extension).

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
IRR(Flows, Flows[Amount])
```

## 17. Practical Example
```dax
IRR(Flows, Flows[Amount], 0.1)
```

## 18. Input Data
`Flows`

## 19. Expected Result
`Numeric rate`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
Ravel extension; not standard DAX.

## 22. Related Functions
None

## 23. Support Status
`RAVEL_EXTENSION` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/model/eval_scoped/iterators.rs:627`
- Tests: `tests/suite/financial.rs`
