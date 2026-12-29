---
title: SEARCH
description: "Case-insensitive search supporting * and ? wildcards; returns 1-based UTF-16 index."
sidebar:
  label: SEARCH
---

## 1. Name
`SEARCH`

## 2. Category
Text

## 3. Description
Case-insensitive search supporting * and ? wildcards; returns 1-based UTF-16 index.

## 4. Exact Syntax
```dax
SEARCH(FindText, WithinText[, StartNum][, NotFoundValue])
```

## 5. Parameters
FindText, WithinText

## 6. Optional Parameters
StartNum, NotFoundValue

## 7. Supported Types
Text + Number

## 8. Return Type
Number / Any

## 9. Evaluation Semantics
Case-insensitive search supporting * and ? wildcards; returns 1-based UTF-16 index.

## 10. Behavior with BLANK
Returns NotFoundValue or raises error when not found.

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
SEARCH("pro", "Laptop Pro", 1, -1)
```

## 17. Practical Example
```dax
SEARCH("xyz", "Laptop Pro", 1, 0)
```

## 18. Input Data
`"pro", "Laptop Pro", 1, -1`

## 19. Expected Result
`8`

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
- Source: `src/runtime/mod.rs:485, src/runtime/text.rs:609`
- Tests: `tests/suite/text_fold_pairs.rs`
