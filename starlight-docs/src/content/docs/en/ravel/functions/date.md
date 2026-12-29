---
title: DATE
description: "Constructs a native Date value (1900-03-01..9999-12-31) with DAX short-year mapping (0-49 -> 2000s, 50-99 -> 1900s) and positive overflow normalization."
sidebar:
  label: DATE
---

## 1. Name
`DATE`

## 2. Category
Date & Time

## 3. Description
Constructs a native Date value (1900-03-01..9999-12-31) with DAX short-year mapping (0-49 -> 2000s, 50-99 -> 1900s) and positive overflow normalization.

## 4. Exact Syntax
```dax
DATE(Year, Month, Day)
```

## 5. Parameters
Year, Month, Day

## 6. Optional Parameters
None

## 7. Supported Types
Number

## 8. Return Type
Date

## 9. Evaluation Semantics
Constructs a native Date value (1900-03-01..9999-12-31) with DAX short-year mapping (0-49 -> 2000s, 50-99 -> 1900s) and positive overflow normalization.

## 10. Behavior with BLANK
BLANK components coerce to 0.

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
YEAR(DATE(2025, 3, 15))
```

## 17. Practical Example
```dax
DATE(2025, 13, 1)
```

## 18. Input Data
`2025, 3, 15`

## 19. Expected Result
`2025-03-15`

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
- Source: `src/runtime/mod.rs:498, src/runtime/datetime/calls.rs:148`
- Tests: `tests/suite/date_function.rs`
