---
title: FIXED
description: "Rounds Number to Decimals (default 2) and returns formatted text."
sidebar:
  label: FIXED
---

## 1. Name
`FIXED`

## 2. Category
Text

## 3. Description
Rounds Number to Decimals (default 2) and returns formatted text.

## 4. Exact Syntax
```dax
FIXED(Number[, Decimals][, NoCommas])
```

## 5. Parameters
Number

## 6. Optional Parameters
Decimals, NoCommas

## 7. Supported Types
Number / Decimal

## 8. Return Type
Text

## 9. Evaluation Semantics
Rounds Number to Decimals (default 2) and returns formatted text.

## 10. Behavior with BLANK
BLANK Number renders as "0.00" (with default decimals).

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
FIXED(1234.567, 2)
```

## 17. Practical Example
```dax
FIXED(1234.5, 1, TRUE())
```

## 18. Input Data
`1234.567, 2`

## 19. Expected Result
`"1,234.57"`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
Uses fixed en-US separators.

## 22. Related Functions
None

## 23. Support Status
`KNOWN_DIVERGENCE` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/runtime/mod.rs:471, src/runtime/text.rs:374`
- Tests: `tests/suite/fixed.rs`
