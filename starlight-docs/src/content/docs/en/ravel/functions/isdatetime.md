---
title: ISDATETIME
description: "Returns TRUE if Value is a native Date/DateTime value."
sidebar:
  label: ISDATETIME
---

## 1. Name
`ISDATETIME`

## 2. Category
Information

## 3. Description
Returns TRUE if Value is a native Date/DateTime value.

## 4. Exact Syntax
```dax
ISDATETIME(Value)
```

## 5. Parameters
Value

## 6. Optional Parameters
None

## 7. Supported Types
Any

## 8. Return Type
Boolean

## 9. Evaluation Semantics
Returns TRUE if Value is a native Date/DateTime value.

## 10. Behavior with BLANK
Returns FALSE for BLANK.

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
ISDATETIME(DATE(2025, 1, 1))
```

## 17. Practical Example
```dax
ISDATETIME("2025-01-01")
```

## 18. Input Data
`DATE(2025, 1, 1)`

## 19. Expected Result
`TRUE`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.

## 22. Related Functions
[`DATE`](../date/), [`DATEVALUE`](../datevalue/)

## 23. Support Status
`SUPPORTED_LOCAL_ONLY` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/runtime/mod.rs:545, src/runtime/logic.rs:247`
- Tests: `tests/suite/date_functions_native.rs`
