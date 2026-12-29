---
title: ACOTH
description: "Computes ACOTH(Number)."
sidebar:
  label: ACOTH
---

## 1. Name
`ACOTH`

## 2. Category
Math

## 3. Description
Computes ACOTH(Number).

## 4. Exact Syntax
```dax
ACOTH(Number)
```

## 5. Parameters
Number

## 6. Optional Parameters
None

## 7. Supported Types
Number / Decimal / Boolean

## 8. Return Type
Number

## 9. Evaluation Semantics
Computes ACOTH(Number).

## 10. Behavior with BLANK
BLANK coerces to 0 unless domain requires positive input.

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
ACOTH(2)
```

## 17. Practical Example
```dax
ACOTH(2)
```

## 18. Input Data
`ACOTH(2)`

## 19. Expected Result
`0.5493061443340548`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
Raises NonFinite or Domain on overflow/invalid input.

## 22. Related Functions
None

## 23. Support Status
`SUPPORTED_LOCAL_ONLY` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/runtime/mod.rs, src/runtime/numeric.rs`
- Tests: `tests/suite/hyperbolic.rs`
