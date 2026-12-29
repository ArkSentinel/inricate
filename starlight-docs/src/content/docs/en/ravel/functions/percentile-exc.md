---
title: PERCENTILE.EXC
description: "Exclusive percentile."
sidebar:
  label: PERCENTILE.EXC
---

## 1. Name
`PERCENTILE.EXC`

## 2. Category
Aggregation & Statistical

## 3. Description
Exclusive percentile.

## 4. Exact Syntax
```dax
PERCENTILE.EXC(Table[Column], k)
```

## 5. Parameters
Table[Column], k

## 6. Optional Parameters
None

## 7. Supported Types
Numeric Column + k in (0,1)

## 8. Return Type
Number

## 9. Evaluation Semantics
Exclusive percentile.

## 10. Behavior with BLANK
Ignores BLANK.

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
PERCENTILE.EXC(Sales[Amount], 0.5)
```

## 17. Practical Example
```dax
PERCENTILE.EXC(Sales[Amount], 0.75)
```

## 18. Input Data
`0.5`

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
- Source: `src/model/eval_scoped/aggregates.rs:22`
- Tests: `tests/suite/percentile_exc.rs`
