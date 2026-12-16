---
title: IF.EAGER
description: "Evaluates both result branches before evaluating LogicalTest and returns the selected branch."
sidebar:
  label: IF.EAGER
---

## 1. Name
`IF.EAGER`

## 2. Category
Logical

## 3. Description
Evaluates both result branches before evaluating LogicalTest and returns the selected branch.

## 4. Exact Syntax
```dax
IF.EAGER(LogicalTest, ValueIfTrue[, ValueIfFalse])
```

## 5. Parameters
LogicalTest, ValueIfTrue

## 6. Optional Parameters
ValueIfFalse

## 7. Supported Types
Any

## 8. Return Type
Any

## 9. Evaluation Semantics
Evaluates both result branches before evaluating LogicalTest and returns the selected branch.

## 10. Behavior with BLANK
Same result semantics as IF, but both branches are evaluated eagerly.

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
IF.EAGER(10 > 5, 1, 2)
```

## 17. Practical Example
```dax
IF.EAGER([Flag], [MeasureA], [MeasureB])
```

## 18. Input Data
`10 > 5`

## 19. Expected Result
`1`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.

## 22. Related Functions
[`IF`](../if/), [`SWITCH`](../switch/)

## 23. Support Status
`SUPPORTED_LOCAL_ONLY` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/runtime/mod.rs:463, src/runtime/logic.rs:79`
- Tests: `tests/suite/dax_syntax.rs`
