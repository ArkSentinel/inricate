---
title: WINDOW
description: "Returns a slice of rows within relative/absolute bounds in the partition."
sidebar:
  label: WINDOW
---

## 1. Name
`WINDOW`

## 2. Category
Ranking & Window

## 3. Description
Returns a slice of rows within relative/absolute bounds in the partition.

## 4. Exact Syntax
```dax
WINDOW(From[, FromType], To[, ToType][, Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])
```

## 5. Parameters
...

## 6. Optional Parameters
None

## 7. Supported Types
Window Spec

## 8. Return Type
Number or Table

## 9. Evaluation Semantics
Returns a slice of rows within relative/absolute bounds in the partition.

## 10. Behavior with BLANK
Blanks parameter controls BLANK ordering (DEFAULT/FIRST/LAST).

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
WINDOW(From[, FromType], To[, ToType][, Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])
```

## 17. Practical Example
```dax
WINDOW(From[, FromType], To[, ToType][, Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])
```

## 18. Input Data
`Partitioned relation`

## 19. Expected Result
`Window output`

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
- Source: `src/model/window/spec.rs:206`
- Tests: `tests/suite/window_functions.rs`
