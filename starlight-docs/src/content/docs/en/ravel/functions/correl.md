---
title: CORREL
description: "Pearson correlation coefficient (Ravel extension, ADR 0012)."
sidebar:
  label: CORREL
---

## 1. Name
`CORREL`

## 2. Category
Aggregation & Statistical

## 3. Description
Pearson correlation coefficient (Ravel extension, ADR 0012).

## 4. Exact Syntax
```dax
CORREL(Table[X], Table[Y])
```

## 5. Parameters
Table[X], Table[Y]

## 6. Optional Parameters
None

## 7. Supported Types
Two numeric columns of same table

## 8. Return Type
Number

## 9. Evaluation Semantics
Pearson correlation coefficient (Ravel extension, ADR 0012).

## 10. Behavior with BLANK
Drops pairs with BLANK on either side.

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
CORREL(Sales[Quantity], Sales[Amount])
```

## 17. Practical Example
```dax
CORREL(Financial[UnitsSold], Financial[Profit])
```

## 18. Input Data
`Same-table X, Y`

## 19. Expected Result
`Number in [-1, 1]`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
Ravel-specific extension; not a standard DAX function.

## 22. Related Functions
None

## 23. Support Status
`RAVEL_EXTENSION` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/model/eval_scoped/aggregates.rs:25,361`
- Tests: `tests/suite/correl.rs`
