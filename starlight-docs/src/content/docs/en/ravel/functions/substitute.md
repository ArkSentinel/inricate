---
title: SUBSTITUTE
description: "Replaces occurrences of OldText with NewText (case-sensitive)."
sidebar:
  label: SUBSTITUTE
---

## 1. Name
`SUBSTITUTE`

## 2. Category
Text

## 3. Description
Replaces occurrences of OldText with NewText (case-sensitive).

## 4. Exact Syntax
```dax
SUBSTITUTE(Text, OldText, NewText[, InstanceNum])
```

## 5. Parameters
Text, OldText, NewText

## 6. Optional Parameters
InstanceNum

## 7. Supported Types
Text

## 8. Return Type
Text

## 9. Evaluation Semantics
Replaces occurrences of OldText with NewText (case-sensitive).

## 10. Behavior with BLANK
Empty OldText is treated as no match.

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
SUBSTITUTE("foo bar foo", "foo", "baz")
```

## 17. Practical Example
```dax
SUBSTITUTE("a-b-c", "-", "/", 2)
```

## 18. Input Data
`"foo bar foo", "foo", "baz"`

## 19. Expected Result
`"baz bar baz"`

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
- Source: `src/runtime/mod.rs:477, src/runtime/text.rs:482`
- Tests: `tests/suite/substitute.rs`
