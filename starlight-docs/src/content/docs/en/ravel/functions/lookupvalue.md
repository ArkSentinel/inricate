---
title: LOOKUPVALUE
description: "Searches for a value in ResultCol matching all SearchCol=SearchVal pairs."
sidebar:
  label: LOOKUPVALUE
---

## 1. Name
`LOOKUPVALUE`

## 2. Category
Search & Lookup

## 3. Description
Searches for a value in ResultCol matching all SearchCol=SearchVal pairs.

## 4. Exact Syntax
```dax
LOOKUPVALUE(ResultCol, SearchCol, SearchVal, ...[, AltResult])
```

## 5. Parameters
ResultCol, SearchCol, SearchVal, ..., AltResult

## 6. Optional Parameters
None

## 7. Supported Types
Model / Table / Column

## 8. Return Type
Scalar or Table

## 9. Evaluation Semantics
Searches for a value in ResultCol matching all SearchCol=SearchVal pairs.

## 10. Behavior with BLANK
See Ravel evaluation model semantics for BLANK handling.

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
LOOKUPVALUE(ResultCol, SearchCol, SearchVal, ...[, AltResult])
```

## 17. Practical Example
```dax
LOOKUPVALUE(ResultCol, SearchCol, SearchVal, ...[, AltResult])
```

## 18. Input Data
`Model tables`

## 19. Expected Result
`Context-dependent result`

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
- Source: `src/model/eval_scoped/search.rs:113`
- Tests: `tests/suite/dax_scenarios.rs`
