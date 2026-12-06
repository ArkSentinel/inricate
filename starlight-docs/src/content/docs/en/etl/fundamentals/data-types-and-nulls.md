---
title: Data Types and Null Semantics
description: Runtime MValue types, exact Decimal representation, Arrow/IR TransformType mapping, tri-valued logic, and conversion rules in etl-transform.
sidebar:
  label: Data Types and Nulls
---

`etl-transform` represents values in two layers: the typed IR / Arrow layer (`TransformType` and `ScalarValue` in `Engines/ETL/crates/etl-transform/src/types.rs`) and the standalone M runtime layer (`MValue` in `Engines/ETL/crates/etl-transform/src/m_eval.rs`).

## Runtime `MValue` Variants

| `MValue` Variant | Internal Rust Representation | `type_name()` | Notes |
|---|---|---|---|
| `Null` | Unit | `"Null"` | Distinct from empty string `""` and `0` |
| `Logical` | `bool` | `"Logical"` | `true` or `false` |
| `Int` | `i64` | `"Int64"` | Exact 64-bit signed integer |
| `Decimal` | `{ value: i128, precision: u8, scale: i8 }` | `"Decimal"` | Exact fixed-point decimal (precision `1..=38`) |
| `Number` | `f64` | `"Number"` | IEEE 754 double-precision float |
| `Text` | `String` | `"Text"` | UTF-8 string |
| `Date` | `i32` | `"Date"` | Days since `1970-01-01` |
| `Time` | `i64` | `"Time"` | Milliseconds since midnight (`0..86_400_000`) |
| `DateTime` | `i64` | `"DateTime"` | Naive milliseconds since UNIX epoch |
| `Duration` | `i64` | `"Duration"` | Signed duration in milliseconds |
| `Binary` | `Vec<u8>` | `"Binary"` | Opaque byte vector (Arrow/internal only; `#binary(...)` literal is unsupported) |
| `List` | `Vec<MValue>` | `"List"` | Ordered heterogeneous list |
| `Record` | `Vec<(String, MValue)>` | `"Record"` | Ordered field/value pairs |
| `Table` | `MTable { schema, batches }` | `"Table"` | Arrow-backed columnar table |
| `Function` | `MFunction` (`Builtin`, `Configured`, `Closure`) | `"Function"` | First-class callable |
| `Type` | `String` | `"Type"` | Type descriptor string (e.g. `"Int64.Type"`, `"number"`) |
| `Error` | `{ reason: String, message: String }` | `"Error"` | First-class M error value caught by `try ... otherwise` |

## Exact `Decimal` vs. IEEE 754 `Number`

In `m_lang.rs:641-687`, numeric literals are tokenized into three distinct representations:

1. **Integer (`TokenKind::Int(i64)`)**: Digits without `.` or `e`/`E` that fit in `i64`. If an integer overflows `i64`, it falls back to `TokenKind::Decimal(raw)`.
2. **Exact Decimal (`TokenKind::Decimal(String)`)**: Numeric lexemes containing `.` without `e`/`E` (for example `0.1`, `19.99`). Stored as `MLiteral::Decimal(String)` and parsed by `parse_decimal_lexeme` into `MValue::Decimal { value: i128, precision, scale }`.
3. **Floating-Point (`TokenKind::Float(f64)`)**: Numeric lexemes with `e` or `E` scientific exponent (for example `1e5`).

In `m_eval.rs:1159-1337`:
- Adding or subtracting `Decimal` values (or `Decimal` and `Int`) uses `i128` rescaling (`eval_decimal_arith`), so `0.1 + 0.2` produces exact `Decimal(3, 1)` without binary floating-point drift.
- Multiplying `Decimal` values caps the resulting scale at `min(sa + sb, 12)`.
- Dividing `Decimal` values uses `out_scale = max(sa, sb, 4)`.
- Dividing two `Int` values (`a / b`) returns `MValue::Int(a / b)` when `a % b == 0`, and `MValue::Number(a as f64 / b as f64)` otherwise.
- Mixing `Number(f64)` with `Int` or `Decimal` promotes to `Number(f64)`.

## Arrow `DataType` and IR `TransformType` Mapping

When `MTable` converts between Arrow batches and `MValue` (`m_eval.rs:3186-3391`):

| Arrow `DataType` | IR `TransformType` | `MValue` Cell | Notes |
|---|---|---|---|
| `Boolean` | `Boolean` | `Logical(bool)` | |
| `Int8`..`Int64` | `Int8`..`Int64` | `Int(i64)` (from `Int64`) or text display fallback | `MTable::from_rows` infers `Int64` |
| `UInt8`..`UInt64` | `UInt8`..`UInt64` | `Int(i64)` (from `UInt64`) or text display fallback | |
| `Float32`, `Float64` | `Float32`, `Float64` | `Number(f64)` (from `Float64`) | |
| `Decimal128(p, s)` | `Decimal128 { precision, scale }` | `Decimal { value, precision, scale }` | |
| `Utf8`, `LargeUtf8`, `Utf8View`, `Dictionary(_, Utf8)` | `Utf8`, `DictionaryUtf8` | `Text(String)` | |
| `Date32`, `Date64` | `Date32`, `Date64` | `Date(i32)` (from `Date32`) | |
| `Timestamp(_, tz)` | `TimestampMs { tz }` | `DateTime(i64)` | Milliseconds; `MTable` drops timezone tag |
| `Time32(_)`, `Time64(_)` | `TimeMs` | Formatted string in `array_cell_to_mvalue` | |
| `Duration(_)` | `DurationMs` | Formatted string in `array_cell_to_mvalue` | |
| `Binary`, `LargeBinary`, `BinaryView` | `Binary` | Formatted string in `array_cell_to_mvalue` | |
| `Struct(fields)` | `Struct(Vec<(String, TransformType)>)` | `Record(Vec<(String, MValue)>)` | |
| `List(item)`, `LargeList(item)` | `List(Box<TransformType>)` | `List(Vec<MValue>)` | |
| `Null` | `Null` | `Null` | |

When `MTable::from_rows` infers a column type from heterogeneous rows (`infer_column_datatype`, `m_eval.rs:3274-3311`):
- `Decimal128` + `Int64` widens to `Decimal128(p.clamp(20, 38), s)`.
- `Int64` + `Float64` widens to `Float64`.
- Any incompatible mix (such as `Int64` and `Text`) falls back to `DataType::Utf8`.
- All-null columns infer `DataType::Null`.

## Tri-Valued Logic and `null` Semantics

### Logical Operators (`and`, `or`, `not`)

`m_eval.rs:947, 966-1057` implements short-circuiting tri-valued logic:

| Left (`L`) | Right (`R`) | `L and R` | `L or R` |
|---|---|---|---|
| `true` | `true` | `true` | `true` |
| `true` | `false` | `false` | `true` |
| `true` | `null` | `null` | `true` (short-circuits; `R` not evaluated) |
| `false` | `true` | `false` | `true` |
| `false` | `false` | `false` | `false` |
| `false` | `null` | `false` (short-circuits; `R` not evaluated) | `null` |
| `null` | `true` | `null` | `true` |
| `null` | `false` | `false` | `null` |
| `null` | `null` | `null` | `null` |

`not null` evaluates to `null`. Any non-`Logical`, non-`Null` operand raises `Type.Error`.

### Null Propagation, Equality, and Coalescing

- **Equality (`=`, `<>`)**: Never propagates `null` into `null`. `null = null` is `true`, `null <> null` is `false`, `null = 1` is `false`. Cross-type equality between non-numeric types (such as `1 = "1"`) returns `false`.
- **Arithmetic (`+`, `-`, `*`, `/`)**, **Concatenation (`&`)**, and **Ordering (`<`, `<=`, `>`, `>=`)**: If either operand is `null`, the result is `null`. Comparing incompatible types (such as `1 < "a"`) raises `Type.Error`.
- **Null-coalesce (`??`)**: Evaluates the left operand; if it is `MValue::Null`, evaluates and returns the right operand; otherwise returns the left operand without evaluating the right.
- **`if` condition**: Requires strict `Logical` (`true` or `false`). Passing `null` raises `Type.Error: cannot convert 'Null' to Logical`.

## Type Checks, Assertions, and Conversions

### `is` and `as` Operators

`m_eval.rs:1130-1147` supports `x is <type>` and `x as <type>` against recognized type identifiers (`any`/`Any.Type`, `null`, `logical`/`Logical.Type`, `number`/`Number.Type`/`Int64.Type`/`Decimal.Type`/`Currency.Type`, `text`/`Text.Type`, `date`/`Date.Type`, `time`/`Time.Type`, `datetime`/`DateTime.Type`, `duration`/`Duration.Type`, `binary`/`Binary.Type`, `list`, `record`, `table`, `function`). Note that `is` / `as` treat all numeric types (`Int`, `Decimal`, `Number`) as matching any numeric type name, and `null as <type>` always succeeds returning `null`.

### Built-in M Conversion Functions

- `Number.From(v)`: Converts `Int`, `Number`, `Decimal`, `Logical` (`true -> 1`, `false -> 0`), or parses trimmed `Text` (`i64`, then decimal lexeme, then `f64`). Propagates `null`.
- `Decimal.From(v)`: Formats via `format_mvalue_text`, strips leading `$` and `,`, and rescales to `Decimal128(38, 4)`.
- `Int64.From(v)`: Parses `Text` as `i64` or converts `Number` with zero fractional part.
- `Text.From(v)`: Formats any `MValue` to UTF-8 text (`null` returns `null`).
- `Date.From(v)` / `DateTime.From(v)`: Parses ISO strings (`%Y-%m-%d`, plus `%Y-%m-%dT%H:%M:%S` and `%Y-%m-%d %H:%M:%S` for `DateTime.From`).

### IR Culture-Aware Casts (`CastColumn` and `CastColumnWithCulture`)

Inside `TransformGraph` DAG pipelines (`types.rs:308-379`, `ops.rs:481-598`):
- `CastColumn` uses `CastErrorPolicy::Fail` (batch pass reporting exact 1-based `row_offset` and `column` in `TransformError::StepFailed`) or `CastErrorPolicy::Null` (DataFusion `Expr::TryCast`).
- `CastColumnWithCulture` accepts an optional BCP-47 culture tag (`"de-DE"`, `"es-CL"`, `"fr-FR"`, `"en-GB"`, `"en-US"`):
  - `parse_decimal_with_culture` strips leading `$`, `€`, `£` and treats `,` as decimal separator and `.`/space as thousands separator for `de*`, `es*`, `fr*`, `it*`, `pt*` locales (otherwise `.` decimal / `,` thousands).
  - `parse_date_with_culture` prioritizes DMY formats (`%d/%m/%Y`, `%d-%m-%Y`, `%d.%m.%Y`) for `de*`, `es*`, `fr*`, `en-gb*`, `it*`, `pt*` locales and MDY formats (`%m/%d/%Y`, `%m-%d-%Y`) otherwise, always attempting ISO `%Y-%m-%d` first.
