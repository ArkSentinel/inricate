---
title: COUNTAX
description: "Counts all non-BLANK results including Boolean."
sidebar:
  label: COUNTAX
---

## 1. Name
`COUNTAX`

## 2. Category
Aggregation & Statistical

## 3. Description
Counts all non-BLANK results including Boolean.

## 4. Exact Syntax
```dax
COUNTAX(Table, Expression)
```

## 5. Parameters
Table, Expression

## 6. Optional Parameters
None

## 7. Supported Types
Table + Scalar Expr

## 8. Return Type
Number / Decimal / BLANK

## 9. Evaluation Semantics
Counts all non-BLANK results including Boolean.

## 10. Behavior with BLANK
Ignores BLANK results (except MEDIANX treats BLANK as 0).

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
COUNTAX(Sales, Sales[Quantity] * RELATED(Products[UnitPrice]))
```

## 17. Practical Example
```dax
COUNTAX(FILTER(Sales, Sales[Quantity] > 1), Sales[Amount])
```

## 18. Input Data
`Sales table`

## 19. Expected Result
`Numeric`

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
- Source: `src/model/eval_scoped/iterators.rs`
- Tests: `tests/suite/statistical_iterators.rs`
