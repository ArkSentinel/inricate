---
title: PARALLELPERIOD
description: "Returns a full parallel period shifted by NumberOfIntervals."
sidebar:
  label: PARALLELPERIOD
---

## 1. Name
`PARALLELPERIOD`

## 2. Category
Time Intelligence

## 3. Description
Returns a full parallel period shifted by NumberOfIntervals.

## 4. Exact Syntax
```dax
PARALLELPERIOD(Dates, NumberOfIntervals, Interval)
```

## 5. Parameters
Dates

## 6. Optional Parameters
None

## 7. Supported Types
Marked Date Column

## 8. Return Type
Date Table or Scalar

## 9. Evaluation Semantics
Returns a full parallel period shifted by NumberOfIntervals.

## 10. Behavior with BLANK
Requires Model::mark_date_table; returns BLANK when no dates match.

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
PARALLELPERIOD(Dates, NumberOfIntervals, Interval)
```

## 17. Practical Example
```dax
PARALLELPERIOD(Dates, NumberOfIntervals, Interval)
```

## 18. Input Data
`Marked Date table`

## 19. Expected Result
`Date period or scalar`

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
- Source: `src/model/time_intelligence/`
- Tests: `tests/suite/time_intelligence.rs`
