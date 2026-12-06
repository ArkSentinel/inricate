---
title: Data Types and BLANK
description: Ravel scalar value types, column DataTypes, scale-4 fixed-point decimals, date serials, BLANK semantics, type conversions, = vs == comparisons, and error kinds.
sidebar:
  label: Data Types and BLANK
---

Ravel defines a closed set of six scalar runtime variants (`ravel::Value`) and six column schema types (`ravel::DataType`). Both enums are frozen for the 1.x API line (`Engines/Ravel/docs/API.md`).

## Value and Column Type System

| `Value` Variant | Rust Payload | Column `DataType` | Description and Bounds |
|---|---|---|---|
| `Value::Number(f64)` | `f64` | `DataType::Number` | Finite IEEE-754 binary64 floating-point number. `NaN` and `+/-Infinity` are rejected at construction and computation (`ADR 0005`). |
| `Value::String(String)` | `String` | `DataType::Text` | UTF-8 string. Comparisons use the model's ICU4X collator (`ADR 0022`). |
| `Value::Boolean(bool)` | `bool` | `DataType::Boolean` | Logical `TRUE` or `FALSE`. |
| `Value::DateTime(f64)` | `f64` | `DataType::Date` | DAX serial number: days since `1899-12-30`, fractional day as time, canonicalized to whole milliseconds (`ADR 0011`). Profile: `1900-03-01` through `9999-12-31` (`TIME`/`TIMEVALUE` use epoch `1899-12-30` with serial `< 1`). |
| `Value::Decimal(i64)` | `i64` | `DataType::Decimal` | Fixed-point decimal at scale 4 (`raw / 10_000`), range `-922337203685477.5808` to `+922337203685477.5807` (`ADR 0021`). Maps both DAX `CURRENCY` and `DECIMAL`. |
| `Value::Blank` | — | `DataType::Unknown` (if all-BLANK) | Represents missing/empty DAX `BLANK`. Any typed column can hold `Value::Blank` cells; nullability is tracked separately. |

### Single Type per Column (`ADR 0026`)

Every column in a Ravel `Table` has exactly one inferred `DataType` determined from its non-`BLANK` cells at construction (`Table::new`), CSV import, Parquet import, or calculated-column materialization. Mixing non-`BLANK` types in a single column is rejected with `ModelErrorKind::InvalidTableData`.

`Variant` is **not** a column type (`DataType::Variant` does not exist) and is rejected as a target of `CONVERT(..., VARIANT)` or `DATATABLE`. A scalar expression (such as an `IF` whose branches return `Number` and `Text`) may evaluate to different `Value` variants per row, which is handled dynamically by `ADR 0024`'s cross-type comparison rules.

## Native DateTime Representation (`ADR 0011`)

Ravel models dates and times with a single `Value::DateTime(f64)` type:

- **Epoch and profile:** Days since `1899-12-30` within `1900-03-01` (`61.0`) through `9999-12-31` (`2958465.0`), where the Excel/DAX 1900 leap-year convention and the proleptic Gregorian calendar agree. Dates outside this range raise a `Domain` error.
- **Time-only values:** `TIME(h, m, s)` and `TIMEVALUE("HH:MM:SS")` produce `Value::DateTime` at the `1899-12-30` epoch (serial `< 1.0`).
- **Date arithmetic:** `DateTime + Number` and `DateTime - Number` add/subtract days and return `DateTime`; `DateTime - DateTime` returns the elapsed days as `Number`. `INT(date)` yields the whole-day serial.
- **No time zones or localized date parsing:** Only ISO `YYYY-MM-DD` / `YYYY-MM-DDTHH:MM:SS[.fff]` text is parsed; timezone suffixes/offsets and regional date strings (such as `"March 3, 2008"`) are rejected.

## Fixed-Point Decimals (`ADR 0021`)

Both `CURRENCY` and `DECIMAL` map to `Value::Decimal(i64)` at fixed scale 4:

- **Exact operations:** Addition, subtraction, unary minus, comparisons, `SUM`, `MIN`, `MAX`, `MEDIAN`, and `ROUND` are exact in scale-4 integer arithmetic.
- **128-bit multiplication and division:** Multiplication and division evaluate in 128-bit integers and round **half away from zero** to 4 decimal places (`1 / 3` becomes `0.3333`).
- **Overflow:** Arithmetic exceeding `i64` scale-4 bounds raises a `Domain` error rather than wrapping or converting silently to `f64`.
- **Promotion:** Mixing a `Decimal` with a `Number` (`f64`) promotes the operation to `Number`, matching DAX's implicit double conversion.
- **Decimal literals:** DAX has no separate decimal literal syntax; `Decimal` values enter via `CONVERT(..., CURRENCY | DECIMAL)`, `CURRENCY(...)`, `DATATABLE` `CURRENCY`/`DECIMAL` columns, Parquet `Decimal128`, or typed CSV ingestion.

## `BLANK` Semantics

`BLANK` is distinct from `0`, `""`, and `FALSE` in storage and strict comparisons, but coerces contextually across operators and functions:

### Arithmetic and Logical Operators

| Expression | Behavior | Result for `BLANK` |
|---|---|---|
| `x + y`, `x - y` | Single `BLANK` treated as `0`; two `BLANK`s return `BLANK` | `5 + BLANK() = 5`, `BLANK() + BLANK() = BLANK` |
| `x * y`, `x / y` | Any `BLANK` operand propagates `BLANK`, **except** division by `BLANK` | `5 * BLANK() = BLANK`, `BLANK() / 5 = BLANK`, `4 / BLANK() = Error (DivisionByZero)` |
| `x ^ y` | `BLANK ^ n = BLANK`, `n ^ BLANK = 1` (`1 ^ BLANK() = 1`) | `BLANK() ^ 2 = BLANK`, `2 ^ BLANK() = 1` |
| `x && y`, `x \|\| y` | `BLANK` acts as `FALSE` when paired with a Boolean; two `BLANK`s return `BLANK` | `TRUE() \|\| BLANK() = TRUE`, `FALSE() && BLANK() = FALSE`, `BLANK() && BLANK() = BLANK` |
| `NOT(BLANK())` | Coerces `BLANK` to `FALSE`, then negates | `TRUE` |
| `x & y` | Coerces `BLANK` to `""` | `"A" & BLANK() = "A"` |
| `INT(BLANK())` | Preserves `BLANK` | `BLANK` |

### Aggregates and Conditionals

- **`SUM`, `AVERAGE`, `MIN`, `MAX`, `MEDIAN`, `VAR.*`, `STDEV.*`, `PERCENTILE.*`, `PRODUCT`:** Ignore `BLANK` cells. Return `BLANK` if no applicable non-`BLANK` value remains (`VAR.*`/`STDEV.*` error if fewer than 2 non-`BLANK` numbers remain).
- **`MEDIANX`:** Counts `BLANK` expression results as `0` (`MEDIANX` page rule), while ignoring text and logical results.
- **`AVERAGEA`:** Counts `BLANK` and non-numeric text as `0` in both numerator and denominator (`TRUE` = 1, `FALSE` = 0). Empty source returns `BLANK`; non-empty source with zero selected rows returns `0`.
- **`MINA` / `MAXA`:** Ignore `BLANK` and text, map `TRUE`/`FALSE` to `1`/`0`, and return `0` when no usable value remains (or `BLANK` on zero-row source).
- **`COUNT` / `COUNTA` / `COUNTBLANK` / `COUNTROWS`:** All four return `BLANK` on an empty selection. On a non-empty selection with no matching cells, `COUNT` and `COUNTBLANK` return `BLANK`, whereas `COUNTA` returns `0`.
- **`DISTINCTCOUNT` / `DISTINCTCOUNTNOBLANK`:** `DISTINCTCOUNT` includes `BLANK` as one distinct value; `DISTINCTCOUNTNOBLANK` excludes `BLANK` (returning `0` on a non-empty all-`BLANK` selection, `BLANK` on an empty selection).
- **`DIVIDE(num, den[, alt])`:** If `num` is `BLANK`, returns `BLANK` immediately (before inspecting `den` or `alt`). If `den` is `0` or `BLANK`, returns `alt` (default `BLANK`).
- **`COALESCE(a, b, ...)`:** Returns the first argument that is not `BLANK` (`0`, `""`, and `FALSE` are non-`BLANK`).
- **`IF(cond, t, f)`:** If one result branch evaluates to `BLANK` and the other branch is syntactically Boolean, `BLANK` converts to `FALSE`; otherwise `BLANK` is preserved.

## Type Conversions

### Implicit Conversions

- **Binary arithmetic (`+`, `-`, `*`, `/`, `^`):** Coerces `Number`, `Decimal`, `Boolean` (`1`/`0`), `DateTime` (serial), and valid invariant numeric text (`"6" + "4" = 10`). Non-numeric text raises `TypeMismatch`.
- **Scalar numeric functions (`ABS`, `SQRT`, `SIN`, etc.):** Coerce `Number`, `Boolean`, `BLANK` (`0`), and `DateTime` (where accepted), but **reject** text strings (`SQRT("4")` errors).
- **Unary `-`:** Coerces numbers/Booleans/dates/BLANK numerically and rejects text. Unary `+` returns every type unchanged.
- **Concatenation (`&`) & `COMBINEVALUES`:** Convert `Number`, `Decimal`, `Boolean` (`TRUE`/`FALSE`), `DateTime` (canonical ISO), and `BLANK` (`""`) to `String`.

### Explicit Conversions

- **`VALUE(text)`:** Parses trimmed text using locale-invariant Rust `f64` syntax (including signs and scientific notation). Rejects `BLANK`, non-text, decimal commas, currency symbols, and non-finite strings.
- **`CONVERT(expr, Datatype)`:** Accepts unquoted type keywords:
  - `BOOLEAN` / `LOGICAL` (rejects `BLANK`)
  - `DOUBLE` (rejects `BLANK`)
  - `INTEGER` / `INT64` (truncates toward zero within exact `f64` integer range; `BLANK` returns `BLANK`)
  - `STRING` / `TEXT` (`BLANK` returns `""`)
  - `CURRENCY` / `DECIMAL` (scale-4 fixed-point; `BLANK` returns `BLANK`)
  - `DATETIME` (accepts `DateTime`, ISO date/datetime text, or serial `Number` in profile; `BLANK` returns `BLANK`)
- **`FORMAT(value, format_string[, locale])`:** Formats numeric, decimal, date, and Boolean values under a fixed `en-US` profile (only omitted or `"en-US"` locale accepted). `BLANK` value yields `""`; text value returns unchanged.

## Comparisons: `=` vs. `==` and Cross-Type Ordering (`ADR 0024`)

Ravel implements Microsoft DAX's comparison rules across types:

1. **Loose equality (`=` and `<>`):**
   - `BLANK` converts to `0`, `""`, or `FALSE` according to the other operand's type: `BLANK() = 0` is `TRUE`, `BLANK() = ""` is `TRUE`, `BLANK() = FALSE()` is `TRUE`.
   - `DateTime` equals its numeric serial (`DATE(2020, 1, 1) = 43831` is `TRUE`) and coerces valid ISO date text (`DATE(2020, 1, 1) = "2020-01-01"` is `TRUE`).
   - Cross-rank values without coercion compare unequal: `"12" = 12` is `FALSE`, `TRUE() = 1` is `FALSE`.
   - `String` equality uses the model's ICU4X collator (default `en-US`, case-insensitive, accent-sensitive, canonically normalized).
2. **Strict equality (`==`), `IN`, `TREATAS`, `VALUES`, `SWITCH`, and relationship keys:**
   - No `BLANK` coercion and no cross-type conversion: `BLANK() == 0` is `FALSE`, `BLANK() == ""` is `FALSE`, `DATE(2020, 1, 1) == 43831` is `FALSE`.
   - `BLANK() == BLANK()` is `TRUE`.
   - Exception in `SWITCH`: per Microsoft's documented `SWITCH` rule, a `BLANK` target expression matches a `FALSE` arm if it appears before any `BLANK` arm, and never matches `0` or `TRUE`.
3. **Ordered comparisons (`<`, `<=`, `>`, `>=`):**
   - Never raise cross-type coercion errors. Operand types are ranked:
     $$\text{Boolean} > \text{Text} > (\text{Number} \equiv \text{Date} \equiv \text{Decimal})$$
   - Thus `FALSE() > "true"` is `TRUE` and `"12" > 12` is `TRUE`.
   - `BLANK` converts to `0`, `""`, or `FALSE` according to the other operand's type (`BLANK() < 1` is `TRUE`; `BLANK() < ""` is `FALSE`).

## Numeric Precision and Error Handling

- **Division by zero & non-finite results (`ADR 0005`):** Unlike Power BI/Excel which propagate `+Infinity`, `-Infinity`, and `NaN` for `1 / 0`, `-1 / 0`, `0 / 0`, and `4 / BLANK()`, Ravel raises `EvalErrorKind::DivisionByZero` / `NonFinite` (or `ModelErrorKind::DivisionByZero` / `NonFinite`). Use `DIVIDE` for guarded ratios.
- **Compensated & stable numeric kernels:** `SUM` and `AVERAGE` use Ravel's compensated `StableSum` accumulator; `VAR.*` and `STDEV.*` use Welford's online algorithm; `CORREL` rescales deviations by maximum magnitude to prevent intermediate overflow/underflow.
- **Exact `f64` integer domain (`+/-(2^53 - 1)`):** `BITAND`, `BITOR`, `BITXOR`, `BITLSHIFT`, `BITRSHIFT`, `ODD`, `EVEN`, `ISODD`, `ISEVEN`, `GCD`, `LCM`, `COMBIN`, `COMBINA`, `PERMUT`, and `RANDBETWEEN` validate integer bounds so results remain exact in `f64`.
- **Runtime error trapping:** `IFERROR(expr, fallback)` and `ISERROR(expr)` trap runtime evaluation errors (`DivisionByZero`, `NonFinite`, `Domain`, `UserRaised` from `ERROR(...)`), while validation errors (unknown names, wrong arity, missing row context) fail eagerly before execution.
- **Structured error diagnostics:** Errors surface through `EvalError` (`EvalErrorKind`) and `ModelError` / `ExpressionDiagnostic` (`ModelErrorKind`), documented in `Documentation/catalogs/error-codes.json`.
