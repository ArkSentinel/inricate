---
title: SWITCH
description: "Evaluates Expression once and matches against Value/Result pairs in order using strict equality."
sidebar:
  label: SWITCH
---

## 1. Name
`SWITCH`

## 2. Category
Logical

## 3. Description
Evaluates Expression once and matches against Value/Result pairs in order using strict equality.

## 4. Exact Syntax
```dax
SWITCH(Expression, Value1, Result1[, ...][, Else])
```

## 5. Parameters
Expression, Value1, Result1

## 6. Optional Parameters
Else

## 7. Supported Types
Any

## 8. Return Type
Any

## 9. Evaluation Semantics
Evaluates Expression once and matches against Value/Result pairs in order using strict equality.

## 10. Behavior with BLANK
Returns BLANK if no value matches and Else is omitted.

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
SWITCH(2, 1, "One", 2, "Two", "Other")
```

## 17. Practical Example
```dax
SWITCH(Products[Category], "Electronics", 0.1, "Furniture", 0.15, 0.05)
```

## 18. Input Data
`Expression=2`

## 19. Expected Result
`"Two"`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.

## 22. Related Functions
[`IF`](../if/), [`COALESCE`](../coalesce/)

## 23. Support Status
`SUPPORTED_VERIFIED` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/runtime/mod.rs:464, src/runtime/logic.rs:95`
- Tests: `tests/suite/dax_scenarios.rs`
