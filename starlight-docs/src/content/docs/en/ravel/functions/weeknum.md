---
title: WEEKNUM
description: "Returns week number (types 1, 2, 11..17, and ISO-8601 type 21)."
sidebar:
  label: WEEKNUM
---

## 1. Name
`WEEKNUM`

## 2. Category
Date & Time

## 3. Description
Returns week number (types 1, 2, 11..17, and ISO-8601 type 21).

## 4. Exact Syntax
```dax
WEEKNUM(Date[, ReturnType])
```

## 5. Parameters
Date

## 6. Optional Parameters
ReturnType

## 7. Supported Types
Date + Number

## 8. Return Type
Number

## 9. Evaluation Semantics
Returns week number (types 1, 2, 11..17, and ISO-8601 type 21).

## 10. Behavior with BLANK
BLANK returns BLANK.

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
WEEKNUM(DATE(2025, 1, 1), 21)
```

## 17. Practical Example
```dax
WEEKNUM("2025-01-01", 1)
```

## 18. Input Data
`DATE(2025, 1, 1), 21`

## 19. Expected Result
`1`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.

## 22. Related Functions
None

## 23. Support Status
`SUPPORTED_VERIFIED` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/runtime/mod.rs:502`
- Tests: `tests/suite/weeknum_types.rs`
