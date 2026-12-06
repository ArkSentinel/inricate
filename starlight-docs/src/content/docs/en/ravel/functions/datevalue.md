---
title: DATEVALUE
description: "Parses an ISO YYYY-MM-DD[THH:MM:SS] date string to a Date at midnight."
sidebar:
  label: DATEVALUE
---

## 1. Name
`DATEVALUE`

## 2. Category
Date & Time

## 3. Description
Parses an ISO YYYY-MM-DD[THH:MM:SS] date string to a Date at midnight.

## 4. Exact Syntax
```dax
DATEVALUE(DateText)
```

## 5. Parameters
DateText

## 6. Optional Parameters
None

## 7. Supported Types
ISO Text

## 8. Return Type
Date

## 9. Evaluation Semantics
Parses an ISO YYYY-MM-DD[THH:MM:SS] date string to a Date at midnight.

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
YEAR(DATEVALUE("2025-04-10"))
```

## 17. Practical Example
```dax
DATEVALUE("2025-04-10")
```

## 18. Input Data
`"2025-04-10"`

## 19. Expected Result
`2025-04-10`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
ISO format only; no regional date strings.

## 22. Related Functions
None

## 23. Support Status
`KNOWN_DIVERGENCE` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/runtime/mod.rs:492`
- Tests: `tests/suite/datevalue.rs`
