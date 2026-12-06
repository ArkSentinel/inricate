---
title: FORMAT
description: "Formats Value as text using predefined or custom numeric/date patterns."
sidebar:
  label: FORMAT
---

## 1. Name
`FORMAT`

## 2. Category
Text

## 3. Description
Formats Value as text using predefined or custom numeric/date patterns.

## 4. Exact Syntax
```dax
FORMAT(Value, FormatString[, LocaleName])
```

## 5. Parameters
Value, FormatString

## 6. Optional Parameters
LocaleName

## 7. Supported Types
Any + Text

## 8. Return Type
Text

## 9. Evaluation Semantics
Formats Value as text using predefined or custom numeric/date patterns.

## 10. Behavior with BLANK
BLANK Value returns ""; BLANK FormatString uses General Number / General Date.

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
FORMAT(1234.5, "#,##0.00")
```

## 17. Practical Example
```dax
FORMAT(DATE(2025, 3, 15), "yyyy-mm-dd")
```

## 18. Input Data
`1234.5, "#,##0.00"`

## 19. Expected Result
`"1,234.50"`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
Fixed en-US profile only; rejects locales other than "en-US".

## 22. Related Functions
None

## 23. Support Status
`KNOWN_DIVERGENCE` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/runtime/mod.rs:470, src/runtime/text.rs:392`
- Tests: `tests/suite/format.rs`
