---
title: CONCATENATEX
description: "Concatenates expression results over table rows with optional delimiter and ordering."
sidebar:
  label: CONCATENATEX
---

## 1. Name
`CONCATENATEX`

## 2. Category
Aggregation & Statistical

## 3. Description
Concatenates expression results over table rows with optional delimiter and ordering.

## 4. Exact Syntax
```dax
CONCATENATEX(Table, Expression[, Delimiter][, OrderExpr, Order...])
```

## 5. Parameters
Table, Expression

## 6. Optional Parameters
Delimiter, OrderExpr, Order

## 7. Supported Types
Table + Expr

## 8. Return Type
Text

## 9. Evaluation Semantics
Concatenates expression results over table rows with optional delimiter and ordering.

## 10. Behavior with BLANK
Empty table returns BLANK; BLANK expressions become "".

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
CONCATENATEX(Products, Products[ProductName], ", ")
```

## 17. Practical Example
```dax
CONCATENATEX(Products, Products[ProductName], ", ", Products[UnitPrice], DESC)
```

## 18. Input Data
`Products`

## 19. Expected Result
`Comma-separated list`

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
- Source: `src/model/eval_scoped/iterators.rs:329`
- Tests: `tests/fixtures/dax_model/concatenatex-order.json`
