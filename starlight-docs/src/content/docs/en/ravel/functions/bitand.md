---
title: BITAND
description: "Bitwise AND of two integers within +-(2^53-1)."
sidebar:
  label: BITAND
---

## 1. Name
`BITAND`

## 2. Category
Math

## 3. Description
Bitwise AND of two integers within +-(2^53-1).

## 4. Exact Syntax
```dax
BITAND(Number1, Number2)
```

## 5. Parameters
Number1, Number2

## 6. Optional Parameters
None

## 7. Supported Types
Number

## 8. Return Type
Number

## 9. Evaluation Semantics
Bitwise AND of two integers within +-(2^53-1).

## 10. Behavior with BLANK
BLANK coerces to 0.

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
BITAND(13, 11)
```

## 17. Practical Example
```dax
BITAND(6, 3)
```

## 18. Input Data
`13, 11`

## 19. Expected Result
`9`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
Bounded to 53-bit integers with Domain error on overflow.

## 22. Related Functions
None

## 23. Support Status
`KNOWN_DIVERGENCE` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/runtime/mod.rs:592`
- Tests: `tests/suite/bitwise.rs`
