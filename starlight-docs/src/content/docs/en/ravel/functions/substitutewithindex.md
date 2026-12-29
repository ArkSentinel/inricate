---
title: SUBSTITUTEWITHINDEX
description: "Left semijoin replacing common columns with a 0-based index into IndexTable."
sidebar:
  label: SUBSTITUTEWITHINDEX
---

## 1. Name
`SUBSTITUTEWITHINDEX`

## 2. Category
Table Manipulation

## 3. Description
Left semijoin replacing common columns with a 0-based index into IndexTable.

## 4. Exact Syntax
```dax
SUBSTITUTEWITHINDEX(Table, IndexColName, IndexTable[, OrderExpr, Dir...])
```

## 5. Parameters
Table, IndexColName, IndexTable, OrderExpr, Dir...

## 6. Optional Parameters
None

## 7. Supported Types
Table / Column / Expression

## 8. Return Type
Table

## 9. Evaluation Semantics
Left semijoin replacing common columns with a 0-based index into IndexTable.

## 10. Behavior with BLANK
See Ravel table evaluation semantics.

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
SUBSTITUTEWITHINDEX(Table, IndexColName, IndexTable[, OrderExpr, Dir...])
```

## 17. Practical Example
```dax
SUBSTITUTEWITHINDEX(Table, IndexColName, IndexTable[, OrderExpr, Dir...])
```

## 18. Input Data
`Model tables`

## 19. Expected Result
`Table result`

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
- Source: `src/model/table_rows/derived.rs:720`
- Tests: `tests/suite/table_expr_edges.rs`
