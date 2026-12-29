---
title: VALUE
description: "Converts a trimmed text string to a Number using Ravel's locale-invariant '.' decimal syntax."
sidebar:
  label: VALUE
---

## 1. Name
`VALUE`

## 2. Category
Conversion

## 3. Description
Converts a trimmed text string to a Number using Ravel's locale-invariant '.' decimal syntax.

## 4. Exact Syntax
```dax
VALUE(Text)
```

## 5. Parameters
Text

## 6. Optional Parameters
None

## 7. Supported Types
Text

## 8. Return Type
Number

## 9. Evaluation Semantics
Converts a trimmed text string to a Number using Ravel's locale-invariant '.' decimal syntax.

## 10. Behavior with BLANK
BLANK returns BLANK or error depending on conversion path; rejects non-text.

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
VALUE("123.45")
```

## 17. Practical Example
```dax
VALUE("1.5E3")
```

## 18. Input Data
`"123.45"`

## 19. Expected Result
`123.45`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
Locale-invariant '.' decimal only; rejects regional formats, dates, and times.

## 22. Related Functions
[`CONVERT`](../convert/), [`FORMAT`](../format/)

## 23. Support Status
`KNOWN_DIVERGENCE` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/runtime/mod.rs:522, src/runtime/convert.rs:8`
- Tests: `tests/suite/convert.rs`
