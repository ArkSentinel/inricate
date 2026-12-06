---
title: WORKDAY.INTL
description: "Variant of WORKDAY with custom weekend masks."
sidebar:
  label: WORKDAY.INTL
---

## 1. Name
`WORKDAY.INTL`

## 2. Category
Date & Time

## 3. Description
Variant of WORKDAY with custom weekend masks.

## 4. Exact Syntax
```dax
WORKDAY.INTL(StartDate, Days[, Weekend][, Holidays])
```

## 5. Parameters
StartDate, Days

## 6. Optional Parameters
Weekend, Holidays

## 7. Supported Types
Date + Number

## 8. Return Type
Date

## 9. Evaluation Semantics
Variant of WORKDAY with custom weekend masks.

## 10. Behavior with BLANK
BLANK StartDate returns BLANK.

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
WORKDAY.INTL(DATE(2025, 1, 1), 5, 1)
```

## 17. Practical Example
```dax
WORKDAY.INTL(DATE(2025, 1, 1), 5, "0000011")
```

## 18. Input Data
`2025-01-01, 5`

## 19. Expected Result
`2025-01-08`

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
- Source: `src/model/call_dispatch.rs:281,436`
- Tests: `tests/suite/workday.rs`
