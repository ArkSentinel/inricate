---
title: SUMMARIZECOLUMNS
description: "Creates a summary table over requested group-by columns, filters, and measures."
sidebar:
  label: SUMMARIZECOLUMNS
---

## 1. Name
`SUMMARIZECOLUMNS`

## 2. Category
Table Manipulation

## 3. Description
Creates a summary table over requested group-by columns, filters, and measures.

## 4. Exact Syntax
```dax
SUMMARIZECOLUMNS([GroupCol...][, FilterTable...][, Name, Expr...])
```

## 5. Parameters
GroupCol..., FilterTable..., Name, Expr...

## 6. Optional Parameters
None

## 7. Supported Types
Table / Column / Expression

## 8. Return Type
Table

## 9. Evaluation Semantics
Creates a summary table over requested group-by columns, filters, and measures.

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
SUMMARIZECOLUMNS([GroupCol...][, FilterTable...][, Name, Expr...])
```

## 17. Practical Example
```dax
SUMMARIZECOLUMNS([GroupCol...][, FilterTable...][, Name, Expr...])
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
`KNOWN_DIVERGENCE` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/model/table_rows/summarize.rs:47`
- Tests: `tests/suite/table_expr_edges.rs`
