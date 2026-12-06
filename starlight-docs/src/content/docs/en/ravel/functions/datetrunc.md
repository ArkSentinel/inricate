---
title: DATETRUNC
description: "Truncates a date/datetime to the specified granularity (YEAR, QUARTER, MONTH, WEEK, DAY, etc.)."
sidebar:
  label: DATETRUNC
---

## 1. Name
`DATETRUNC`

## 2. Category
Date & Time

## 3. Description
Truncates a date/datetime to the specified granularity (YEAR, QUARTER, MONTH, WEEK, DAY, etc.).

## 4. Exact Syntax
```dax
DATETRUNC(Date, Granularity)
```

## 5. Parameters
Date, Granularity

## 6. Optional Parameters
None

## 7. Supported Types
Date + Granularity

## 8. Return Type
Date

## 9. Evaluation Semantics
Truncates a date/datetime to the specified granularity (YEAR, QUARTER, MONTH, WEEK, DAY, etc.).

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
DAY(DATETRUNC(DATE(2025, 3, 18), "MONTH"))
```

## 17. Practical Example
```dax
DATETRUNC(DATE(2025, 3, 18), "QUARTER")
```

## 18. Input Data
`2025-03-18, "MONTH"`

## 19. Expected Result
`1`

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
- Source: `src/runtime/mod.rs:507`
- Tests: `tests/suite/datatrunc.rs`
