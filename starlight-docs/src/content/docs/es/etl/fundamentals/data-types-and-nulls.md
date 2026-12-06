---
title: Tipos de datos y semántica de nulos
description: Tipos MValue en tiempo de ejecución, representación Decimal exacta, mapeo Arrow/IR TransformType, lógica trivaluada y reglas de conversión en etl-transform.
sidebar:
  label: Tipos de datos y nulos
---

`etl-transform` representa valores en dos capas: la capa tipada de IR / Arrow (`TransformType` y `ScalarValue` en `Engines/ETL/crates/etl-transform/src/types.rs`) y la capa en tiempo de ejecución del evaluador M (`MValue` en `Engines/ETL/crates/etl-transform/src/m_eval.rs`).

## Variantes `MValue` en tiempo de ejecución

| Variante `MValue` | Representación interna en Rust | `type_name()` | Notas |
|---|---|---|---|
| `Null` | Unidad | `"Null"` | Distinto de cadena vacía `""` y de `0` |
| `Logical` | `bool` | `"Logical"` | `true` o `false` |
| `Int` | `i64` | `"Int64"` | Entero con signo exacto de 64 bits |
| `Decimal` | `{ value: i128, precision: u8, scale: i8 }` | `"Decimal"` | Decimal exacto de punto fijo (precisión `1..=38`) |
| `Number` | `f64` | `"Number"` | Flotante IEEE 754 de doble precisión |
| `Text` | `String` | `"Text"` | Cadena UTF-8 |
| `Date` | `i32` | `"Date"` | Días desde `1970-01-01` |
| `Time` | `i64` | `"Time"` | Milisegundos desde medianoche (`0..86_400_000`) |
| `DateTime` | `i64` | `"DateTime"` | Milisegundos desde epoch UNIX sin zona horaria |
| `Duration` | `i64` | `"Duration"` | Duración con signo en milisegundos |
| `Binary` | `Vec<u8>` | `"Binary"` | Vector opaco de bytes (solo Arrow/interno; el literal `#binary(...)` no está soportado) |
| `List` | `Vec<MValue>` | `"List"` | Lista ordenada heterogénea |
| `Record` | `Vec<(String, MValue)>` | `"Record"` | Pares ordenados campo/valor |
| `Table` | `MTable { schema, batches }` | `"Table"` | Tabla columnar respaldada por Arrow |
| `Function` | `MFunction` (`Builtin`, `Configured`, `Closure`) | `"Function"` | Valor invocable de primera clase |
| `Type` | `String` | `"Type"` | Descriptor de tipo (p. ej. `"Int64.Type"`, `"number"`) |
| `Error` | `{ reason: String, message: String }` | `"Error"` | Error M de primera clase capturado por `try ... otherwise` |

## `Decimal` exacto vs. `Number` IEEE 754

En `m_lang.rs:641-687`, los literales numéricos se tokenizan en tres representaciones distintas:

1. **Entero (`TokenKind::Int(i64)`)**: Dígitos sin `.` ni `e`/`E` que caben en `i64`. Si desborda `i64`, pasa a `TokenKind::Decimal(raw)`.
2. **Decimal exacto (`TokenKind::Decimal(String)`)**: Lexemas numéricos con `.` y sin `e`/`E` (por ejemplo `0.1`, `19.99`). Se almacenan como `MLiteral::Decimal(String)` y se analizan mediante `parse_decimal_lexeme` en `MValue::Decimal { value: i128, precision, scale }`.
3. **Punto flotante (`TokenKind::Float(f64)`)**: Lexemas con exponente científico `e` o `E` (por ejemplo `1e5`).

En `m_eval.rs:1159-1337`:
- Sumar o restar valores `Decimal` (o `Decimal` con `Int`) reescala en `i128` (`eval_decimal_arith`), de modo que `0.1 + 0.2` produce exactamente `Decimal(3, 1)` sin deriva de punto flotante binario.
- Multiplicar valores `Decimal` limita la escala resultante a `min(sa + sb, 12)`.
- Dividir valores `Decimal` utiliza `out_scale = max(sa, sb, 4)`.
- Dividir dos valores `Int` (`a / b`) devuelve `MValue::Int(a / b)` cuando `a % b == 0`, y `MValue::Number(a as f64 / b as f64)` en caso contrario.
- Mezclar `Number(f64)` con `Int` o `Decimal` promueve a `Number(f64)`.

## Mapeo entre Arrow `DataType` e IR `TransformType`

Cuando `MTable` convierte entre lotes Arrow y `MValue` (`m_eval.rs:3186-3391`):

| Arrow `DataType` | IR `TransformType` | Celda `MValue` | Notas |
|---|---|---|---|
| `Boolean` | `Boolean` | `Logical(bool)` | |
| `Int8`..`Int64` | `Int8`..`Int64` | `Int(i64)` (desde `Int64`) o texto formateado | `MTable::from_rows` infiere `Int64` |
| `UInt8`..`UInt64` | `UInt8`..`UInt64` | `Int(i64)` (desde `UInt64`) o texto formateado | |
| `Float32`, `Float64` | `Float32`, `Float64` | `Number(f64)` (desde `Float64`) | |
| `Decimal128(p, s)` | `Decimal128 { precision, scale }` | `Decimal { value, precision, scale }` | |
| `Utf8`, `LargeUtf8`, `Utf8View`, `Dictionary(_, Utf8)` | `Utf8`, `DictionaryUtf8` | `Text(String)` | |
| `Date32`, `Date64` | `Date32`, `Date64` | `Date(i32)` (desde `Date32`) | |
| `Timestamp(_, tz)` | `TimestampMs { tz }` | `DateTime(i64)` | Milisegundos; `MTable` omite la etiqueta `tz` |
| `Time32(_)`, `Time64(_)` | `TimeMs` | Cadena formateada en `array_cell_to_mvalue` | |
| `Duration(_)` | `DurationMs` | Cadena formateada en `array_cell_to_mvalue` | |
| `Binary`, `LargeBinary`, `BinaryView` | `Binary` | Cadena formateada en `array_cell_to_mvalue` | |
| `Struct(fields)` | `Struct(Vec<(String, TransformType)>)` | `Record(Vec<(String, MValue)>)` | |
| `List(item)`, `LargeList(item)` | `List(Box<TransformType>)` | `List(Vec<MValue>)` | |
| `Null` | `Null` | `Null` | |

Cuando `MTable::from_rows` infiere el tipo de columna desde filas heterogéneas (`infer_column_datatype`, `m_eval.rs:3274-3311`):
- `Decimal128` + `Int64` amplía a `Decimal128(p.clamp(20, 38), s)`.
- `Int64` + `Float64` amplía a `Float64`.
- Cualquier mezcla incompatible (como `Int64` y `Text`) decae a `DataType::Utf8`.
- Columnas totalmente nulas infieren `DataType::Null`.

## Lógica trivaluada y semántica de `null`

### Operadores lógicos (`and`, `or`, `not`)

`m_eval.rs:947, 966-1057` implementa lógica trivaluada con cortocircuito:

| Izquierdo (`L`) | Derecho (`R`) | `L and R` | `L or R` |
|---|---|---|---|
| `true` | `true` | `true` | `true` |
| `true` | `false` | `false` | `true` |
| `true` | `null` | `null` | `true` (cortocircuito; no evalúa `R`) |
| `false` | `true` | `false` | `true` |
| `false` | `false` | `false` | `false` |
| `false` | `null` | `false` (cortocircuito; no evalúa `R`) | `null` |
| `null` | `true` | `null` | `true` |
| `null` | `false` | `false` | `null` |
| `null` | `null` | `null` | `null` |

`not null` evalúa a `null`. Cualquier operando distinto de `Logical` y `Null` produce `Type.Error`.

### Propagación de nulos, igualdad y coalescencia

- **Igualdad (`=`, `<>`)**: Nunca propaga `null` a `null`. `null = null` es `true`, `null <> null` es `false`, `null = 1` es `false`. La igualdad entre tipos no numéricos distintos (como `1 = "1"`) devuelve `false`.
- **Aritmética (`+`, `-`, `*`, `/`)**, **Concatenación (`&`)** y **Orden (`<`, `<=`, `>`, `>=`)**: Si cualquiera de los operandos es `null`, el resultado es `null`. Comparar tipos incompatibles (como `1 < "a"`) produce `Type.Error`.
- **Coalescencia nula (`??`)**: Evalúa el operando izquierdo; si es `MValue::Null`, evalúa y devuelve el operando derecho; en caso contrario devuelve el izquierdo sin evaluar el derecho.
- **Condición `if`**: Exige `Logical` estricto (`true` o `false`). Pasar `null` produce `Type.Error: cannot convert 'Null' to Logical`.

## Comprobación de tipos, aserciones y conversiones

### Operadores `is` y `as`

`m_eval.rs:1130-1147` soporta `x is <type>` y `x as <type>` frente a identificadores de tipo reconocidos (`any`/`Any.Type`, `null`, `logical`/`Logical.Type`, `number`/`Number.Type`/`Int64.Type`/`Decimal.Type`/`Currency.Type`, `text`/`Text.Type`, `date`/`Date.Type`, `time`/`Time.Type`, `datetime`/`DateTime.Type`, `duration`/`Duration.Type`, `binary`/`Binary.Type`, `list`, `record`, `table`, `function`). `is` y `as` consideran cualquier tipo numérico (`Int`, `Decimal`, `Number`) compatible con cualquier nombre de tipo numérico, y `null as <type>` siempre tiene éxito devolviendo `null`.

### Funciones integradas de conversión en M

- `Number.From(v)`: Convierte `Int`, `Number`, `Decimal`, `Logical` (`true -> 1`, `false -> 0`) o analiza `Text` recortado (`i64`, luego lexema decimal, luego `f64`). Propaga `null`.
- `Decimal.From(v)`: Formatea mediante `format_mvalue_text`, retira `$` y `,` iniciales y reescala a `Decimal128(38, 4)`.
- `Int64.From(v)`: Analiza `Text` como `i64` o convierte `Number` sin parte fraccionaria.
- `Text.From(v)`: Formatea cualquier `MValue` a texto UTF-8 (`null` devuelve `null`).
- `Date.From(v)` / `DateTime.From(v)`: Analiza cadenas ISO (`%Y-%m-%d`, además de `%Y-%m-%dT%H:%M:%S` y `%Y-%m-%d %H:%M:%S` para `DateTime.From`).

### Conversiones culturales en IR (`CastColumn` y `CastColumnWithCulture`)

Dentro de pipelines DAG `TransformGraph` (`types.rs:308-379`, `ops.rs:481-598`):
- `CastColumn` utiliza `CastErrorPolicy::Fail` (pase por lotes que informa `row_offset` base 1 exacto y `column` en `TransformError::StepFailed`) o `CastErrorPolicy::Null` (`Expr::TryCast` en DataFusion).
- `CastColumnWithCulture` acepta una etiqueta cultural BCP-47 opcional (`"de-DE"`, `"es-CL"`, `"fr-FR"`, `"en-GB"`, `"en-US"`):
  - `parse_decimal_with_culture` retira `$`, `€`, `£` iniciales y trata `,` como separador decimal y `.`/espacio como separador de miles para configuraciones `de*`, `es*`, `fr*`, `it*`, `pt*` (en caso contrario `.` decimal / `,` miles).
  - `parse_date_with_culture` prioriza formatos DMY (`%d/%m/%Y`, `%d-%m-%Y`, `%d.%m.%Y`) para `de*`, `es*`, `fr*`, `en-gb*`, `it*`, `pt*` y formatos MDY (`%m/%d/%Y`, `%m-%d-%Y`) en el resto, intentando siempre primero ISO `%Y-%m-%d`.
