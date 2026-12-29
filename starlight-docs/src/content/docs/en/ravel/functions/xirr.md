---
title: XIRR
description: "Internal rate of return for irregular cash flows."
sidebar:
  label: XIRR
---

## 1. Name
`XIRR`

## 2. Category
Financial

## 3. Description
Internal rate of return for irregular cash flows.

## 4. Exact Syntax
```dax
XIRR(Table, Values, Dates[, Guess][, AltResult])
```

## 5. Parameters
Table, Values, Dates

## 6. Optional Parameters
Guess, AltResult

## 7. Supported Types
Table + Expressions

## 8. Return Type
Number

## 9. Evaluation Semantics
Internal rate of return for irregular cash flows.

## 10. Behavior with BLANK
Skips BLANK.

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
XIRR(CashFlows, CashFlows[Amt], CashFlows[Date])
```

## 17. Practical Example
```dax
XIRR(CashFlows, CashFlows[Amt], CashFlows[Date], 0.1, BLANK())
```

## 18. Input Data
`CashFlows`

## 19. Expected Result
`Numeric rate`

## 20. Edge Cases
See Ravel unit and integration tests for boundary behavior.

## 21. Known Differences vs Microsoft DAX
No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.

## 22. Related Functions
None

## 23. Support Status
`SUPPORTED_LOCAL_ONLY` (Implementation status: `implemented`)

## 24. Version Introduced
`0.4.0-alpha.1`

## 25. Internal Implementation and Test References
- Source: `src/model/eval_scoped/iterators.rs:677`
- Tests: `tests/suite/financial.rs`
