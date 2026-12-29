---
title: DIVIDE
description: "Safe division returning BLANK or AlternateResult when Denominator is zero or BLANK."
sidebar:
  label: DIVIDE
---

## 1. Name
`DIVIDE`

## 2. Category
Math

## 3. Description
Safe division returning BLANK or AlternateResult when Denominator is zero or BLANK.

## 4. Exact Syntax
```dax
DIVIDE(Numerator, Denominator[, AlternateResult])
```

## 5. Parameters
Numerator, Denominator

## 6. Optional Parameters
AlternateResult

## 7. Supported Types
Number / Decimal

## 8. Return Type
Number / Decimal / BLANK

## 9. Evaluation Semantics
Safe division returning BLANK or AlternateResult when Denominator is zero or BLANK.

## 10. Behavior with BLANK
BLANK numerator returns BLANK even if denominator is 0; BLANK denominator returns BLANK or AlternateResult.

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
DIVIDE(10, 0, -1)
```

## 17. Practical Example
```dax
DIVIDE([Total Profit], [Total Sales])
```

## 18. Input Data
`10, 0, -1`

## 19. Expected Result
`-1`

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
- Source: `src/runtime/mod.rs:557`
- Tests: `tests/suite/divide.rs`
