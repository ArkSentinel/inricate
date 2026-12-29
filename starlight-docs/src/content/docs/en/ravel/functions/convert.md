---
title: CONVERT
description: "Converts Expression to BOOLEAN/LOGICAL, DOUBLE, INTEGER/INT64, STRING/TEXT, CURRENCY/DECIMAL, or DATETIME."
sidebar:
  label: CONVERT
---

## 1. Name
`CONVERT`

## 2. Category
Conversion

## 3. Description
Converts Expression to BOOLEAN/LOGICAL, DOUBLE, INTEGER/INT64, STRING/TEXT, CURRENCY/DECIMAL, or DATETIME.

## 4. Exact Syntax
```dax
CONVERT(Expression, Datatype)
```

## 5. Parameters
Expression, Datatype

## 6. Optional Parameters
None

## 7. Supported Types
Any + unquoted Datatype token

## 8. Return Type
Target Datatype

## 9. Evaluation Semantics
Converts Expression to BOOLEAN/LOGICAL, DOUBLE, INTEGER/INT64, STRING/TEXT, CURRENCY/DECIMAL, or DATETIME.

## 10. Behavior with BLANK
BLANK converts to BLANK for INTEGER/CURRENCY/DECIMAL/DATETIME and "" for STRING; refused for BOOLEAN and DOUBLE.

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
CONVERT("42.5", DOUBLE)
```

## 17. Practical Example
```dax
CONVERT("12.3456", CURRENCY)
```

## 18. Input Data
`"42.5", DOUBLE`

## 19. Expected Result
`42.5`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
VARIANT is refused (ADR 0026); uses invariant en-US formatting.

## 22. Related Functions
[`VALUE`](../value/), [`CURRENCY`](../currency/)

## 23. Support Status
`KNOWN_DIVERGENCE` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/runtime/mod.rs:523, src/runtime/convert.rs:42`
- Tests: `tests/suite/convert_matrix.rs`
