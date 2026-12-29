---
title: DATEDIFF
description: "Counts calendar boundaries between Date1 and Date2 (DAY, WEEK, MONTH, QUARTER, YEAR, HOUR, MINUTE, SECOND)."
sidebar:
  label: DATEDIFF
---

## 1. Name
`DATEDIFF`

## 2. Category
Date & Time

## 3. Description
Counts calendar boundaries between Date1 and Date2 (DAY, WEEK, MONTH, QUARTER, YEAR, HOUR, MINUTE, SECOND).

## 4. Exact Syntax
```dax
DATEDIFF(Date1, Date2, Interval)
```

## 5. Parameters
Date1, Date2, Interval

## 6. Optional Parameters
None

## 7. Supported Types
Date + Interval token

## 8. Return Type
Number

## 9. Evaluation Semantics
Counts calendar boundaries between Date1 and Date2 (DAY, WEEK, MONTH, QUARTER, YEAR, HOUR, MINUTE, SECOND).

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
DATEDIFF(DATE(2025, 1, 1), DATE(2025, 4, 1), MONTH)
```

## 17. Practical Example
```dax
DATEDIFF(HireDate, dt"2025-01-01", YEAR)
```

## 18. Input Data
`2025-01-01, 2025-04-01, MONTH`

## 19. Expected Result
`3`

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
- Source: `src/runtime/mod.rs:503`
- Tests: `tests/suite/date_catalogue_rest.rs`
