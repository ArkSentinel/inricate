---
title: UTCTODAY
description: "Returns the host-supplied evaluation date floored to midnight (identical to TODAY in Ravel)."
sidebar:
  label: UTCTODAY
---

## 1. Name
`UTCTODAY`

## 2. Category
Date & Time

## 3. Description
Returns the host-supplied evaluation date floored to midnight (identical to TODAY in Ravel).

## 4. Exact Syntax
```dax
UTCTODAY()
```

## 5. Parameters
None

## 6. Optional Parameters
None

## 7. Supported Types
None

## 8. Return Type
DateTime

## 9. Evaluation Semantics
Returns the host-supplied evaluation date floored to midnight (identical to TODAY in Ravel).

## 10. Behavior with BLANK
No arguments.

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
UTCTODAY()
```

## 17. Practical Example
```dax
YEAR(UTCTODAY())
```

## 18. Input Data
`Model::set_evaluation_timestamp(2025-01-15T10:00:00)`

## 19. Expected Result
`2025-01-15`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
Never reads OS wall clock; requires Model::set_evaluation_timestamp; UTC equals local.

## 22. Related Functions
None

## 23. Support Status
`KNOWN_DIVERGENCE` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/runtime/mod.rs:510, src/model/call_dispatch.rs:255`
- Tests: `tests/suite/date_catalogue_rest.rs`
