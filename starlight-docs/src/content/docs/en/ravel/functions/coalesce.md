---
title: COALESCE
description: "Returns the first expression that does not evaluate to BLANK, or BLANK if all are BLANK."
sidebar:
  label: COALESCE
---

## 1. Name
`COALESCE`

## 2. Category
Logical

## 3. Description
Returns the first expression that does not evaluate to BLANK, or BLANK if all are BLANK.

## 4. Exact Syntax
```dax
COALESCE(Expr1, Expr2[, ...])
```

## 5. Parameters
Expr1, Expr2

## 6. Optional Parameters
...

## 7. Supported Types
Any (>=2 args)

## 8. Return Type
Any

## 9. Evaluation Semantics
Returns the first expression that does not evaluate to BLANK, or BLANK if all are BLANK.

## 10. Behavior with BLANK
Skips BLANK values until a non-BLANK value is found.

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
COALESCE(BLANK(), 42, 99)
```

## 17. Practical Example
```dax
COALESCE([Total Revenue], 0)
```

## 18. Input Data
`BLANK(), 42, 99`

## 19. Expected Result
`42`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.

## 22. Related Functions
[`BLANK`](../blank/), [`IF`](../if/)

## 23. Support Status
`SUPPORTED_VERIFIED` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/runtime/mod.rs:465, src/runtime/logic.rs:146`
- Tests: `tests/suite/coalesce.rs`
