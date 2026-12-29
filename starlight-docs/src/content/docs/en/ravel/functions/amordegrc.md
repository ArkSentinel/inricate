---
title: AMORDEGRC
description: "Returns French degressive depreciation for each accounting period."
sidebar:
  label: AMORDEGRC
---

## 1. Name
`AMORDEGRC`

## 2. Category
Financial

## 3. Description
Returns French degressive depreciation for each accounting period.

## 4. Exact Syntax
```dax
AMORDEGRC(Cost, DatePurchased, FirstPeriod, Salvage, Period, Rate[, Basis])
```

## 5. Parameters
Cost, DatePurchased, FirstPeriod, Salvage, Period, Rate, Basis

## 6. Optional Parameters
None

## 7. Supported Types
Number / Date

## 8. Return Type
Number

## 9. Evaluation Semantics
Returns French degressive depreciation for each accounting period.

## 10. Behavior with BLANK
Numeric blanks coerce to 0; required date blanks raise error.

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
AMORDEGRC(2400, DATE(2024,8,19), DATE(2024,12,31), 300, 1, 0.15, 1)
```

## 17. Practical Example
```dax
AMORDEGRC(2400, DATE(2024,8,19), DATE(2024,12,31), 300, 1, 0.15, 1)
```

## 18. Input Data
`AMORDEGRC(2400, DATE(2024,8,19), DATE(2024,12,31), 300, 1, 0.15, 1)`

## 19. Expected Result
`776`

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
- Source: `src/runtime/mod.rs:511,561-569, src/runtime/financial.rs`
- Tests: `tests/suite/financial.rs`
