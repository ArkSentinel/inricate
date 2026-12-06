---
title: REPT
description: "Repeats Text NumberTimes (max 32,767 scalar values)."
sidebar:
  label: REPT
---

## 1. Name
`REPT`

## 2. Category
Text

## 3. Description
Repeats Text NumberTimes (max 32,767 scalar values).

## 4. Exact Syntax
```dax
REPT(Text, NumberTimes)
```

## 5. Parameters
Text, NumberTimes

## 6. Optional Parameters
None

## 7. Supported Types
Text + Number

## 8. Return Type
Text

## 9. Evaluation Semantics
Repeats Text NumberTimes (max 32,767 scalar values).

## 10. Behavior with BLANK
0 returns BLANK; negative raises Domain error.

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
REPT("ab", 3)
```

## 17. Practical Example
```dax
REPT("-", 5)
```

## 18. Input Data
`"ab", 3`

## 19. Expected Result
`"ababab"`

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
- Source: `src/runtime/mod.rs:488, src/runtime/text.rs:678`
- Tests: `tests/suite/text_fold_pairs.rs`
