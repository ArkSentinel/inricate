---
title: Tipos de datos y BLANK
description: Variantes de valor escalar en Ravel, DataTypes de columna, decimales de punto fijo a escala 4, números serie de fecha, semántica de BLANK, conversiones, = frente a == y clases de error.
sidebar:
  label: Tipos de datos y BLANK
---

Ravel define un conjunto cerrado de seis variantes escalares en tiempo de ejecución (`ravel::Value`) y seis tipos de esquema de columna (`ravel::DataType`). Ambos enums están congelados para la línea de API 1.x (`Engines/Ravel/docs/API.md`).

## Sistema de tipos de valor y de columna

| Variante `Value` | Carga útil en Rust | `DataType` de columna | Descripción y límites |
|---|---|---|---|
| `Value::Number(f64)` | `f64` | `DataType::Number` | Número de punto flotante IEEE-754 binary64 finito. `NaN` y `+/-Infinity` se rechazan en la construcción y el cálculo (`ADR 0005`). |
| `Value::String(String)` | `String` | `DataType::Text` | Cadena UTF-8. Las comparaciones utilizan el intercalador ICU4X del modelo (`ADR 0022`). |
| `Value::Boolean(bool)` | `bool` | `DataType::Boolean` | Valor lógico `TRUE` o `FALSE`. |
| `Value::DateTime(f64)` | `f64` | `DataType::Date` | Número serie DAX: días desde `1899-12-30`, fracción del día como hora, canonicalizado a milisegundos enteros (`ADR 0011`). Perfil: `1900-03-01` hasta `9999-12-31` (`TIME`/`TIMEVALUE` usan la época `1899-12-30` con serie `< 1`). |
| `Value::Decimal(i64)` | `i64` | `DataType::Decimal` | Decimal de punto fijo a escala 4 (`raw / 10_000`), rango de `-922337203685477.5808` a `+922337203685477.5807` (`ADR 0021`). Representa tanto `CURRENCY` como `DECIMAL` de DAX. |
| `Value::Blank` | — | `DataType::Unknown` (si todas las celdas son BLANK) | Representa el valor ausente o vacío `BLANK` de DAX. Cualquier columna tipada puede contener celdas `Value::Blank`; la nulabilidad se registra por separado. |

### Un único tipo por columna (`ADR 0026`)

Toda columna en una `Table` de Ravel posee exactamente un `DataType` inferido a partir de sus celdas no `BLANK` en la construcción (`Table::new`), importación CSV, importación Parquet o materialización de columna calculada. Mezclar tipos distintos no `BLANK` en una misma columna se rechaza con `ModelErrorKind::InvalidTableData`.

`Variant` **no** es un tipo de columna (`DataType::Variant` no existe) y se rechaza como destino en `CONVERT(..., VARIANT)` o `DATATABLE`. Una expresión escalar (como un `IF` cuyas ramas devuelven `Number` y `Text`) puede evaluar a variantes `Value` distintas por fila, lo cual se resuelve dinámicamente mediante las reglas de comparación entre tipos de `ADR 0024`.

## Representación nativa DateTime (`ADR 0011`)

Ravel modela fechas y horas con un único tipo `Value::DateTime(f64)`:

- **Época y perfil:** Días desde `1899-12-30` dentro de `1900-03-01` (`61.0`) hasta `9999-12-31` (`2958465.0`), intervalo donde coinciden la convención de año bisiesto 1900 de Excel/DAX y el calendario gregoriano proléptico. Las fechas fuera de este rango lanzan un error `Domain`.
- **Valores solo de hora:** `TIME(h, m, s)` y `TIMEVALUE("HH:MM:SS")` producen `Value::DateTime` en la época `1899-12-30` (serie `< 1.0`).
- **Aritmética de fechas:** `DateTime + Number` y `DateTime - Number` suman o restan días y devuelven `DateTime`; `DateTime - DateTime` devuelve los días transcurridos como `Number`. `INT(date)` devuelve el número serie de día entero.
- **Sin zonas horarias ni análisis de fechas localizado:** Solo se analiza texto ISO `YYYY-MM-DD` / `YYYY-MM-DDTHH:MM:SS[.fff]`; se rechazan sufijos/desplazamientos de zona horaria y cadenas de fecha regionales (como `"March 3, 2008"`).

## Decimales de punto fijo (`ADR 0021`)

Tanto `CURRENCY` como `DECIMAL` se representan mediante `Value::Decimal(i64)` a escala fija 4:

- **Operaciones exactas:** Suma, resta, menos unario, comparaciones, `SUM`, `MIN`, `MAX`, `MEDIAN` y `ROUND` son exactos en aritmética entera a escala 4.
- **Multiplicación y división en 128 bits:** La multiplicación y la división se evalúan en enteros de 128 bits y redondean **la mitad alejándose del cero** (*half away from zero*) a 4 decimales (`1 / 3` resulta `0.3333`).
- **Desbordamiento:** La aritmética que excede los límites `i64` a escala 4 lanza un error `Domain` en lugar de desbordarse o convertirse silenciosamente a `f64`.
- **Promoción:** Mezclar un `Decimal` con un `Number` (`f64`) promueve la operación a `Number`, coincidiendo con la conversión implícita a doble precisión de DAX.
- **Literales decimales:** DAX no posee una sintaxis separada de literal decimal; los valores `Decimal` ingresan mediante `CONVERT(..., CURRENCY | DECIMAL)`, `CURRENCY(...)`, columnas `CURRENCY`/`DECIMAL` en `DATATABLE`, `Decimal128` en Parquet o ingestión CSV tipada.

## Semántica de `BLANK`

`BLANK` es distinto de `0`, `""` y `FALSE` en almacenamiento y comparaciones estrictas, pero se convierte contextualmente en operadores y funciones:

### Operadores aritméticos y lógicos

| Expresión | Comportamiento | Resultado para `BLANK` |
|---|---|---|
| `x + y`, `x - y` | Un único `BLANK` se trata como `0`; dos `BLANK` devuelven `BLANK` | `5 + BLANK() = 5`, `BLANK() + BLANK() = BLANK` |
| `x * y`, `x / y` | Cualquier operando `BLANK` propaga `BLANK`, **salvo** división por `BLANK` | `5 * BLANK() = BLANK`, `BLANK() / 5 = BLANK`, `4 / BLANK() = Error (DivisionByZero)` |
| `x ^ y` | `BLANK ^ n = BLANK`, `n ^ BLANK = 1` (`1 ^ BLANK() = 1`) | `BLANK() ^ 2 = BLANK`, `2 ^ BLANK() = 1` |
| `x && y`, `x \|\| y` | `BLANK` actúa como `FALSE` al emparejarse con un booleano; dos `BLANK` devuelven `BLANK` | `TRUE() \|\| BLANK() = TRUE`, `FALSE() && BLANK() = FALSE`, `BLANK() && BLANK() = BLANK` |
| `NOT(BLANK())` | Convierte `BLANK` a `FALSE` y niega | `TRUE` |
| `x & y` | Convierte `BLANK` a `""` | `"A" & BLANK() = "A"` |
| `INT(BLANK())` | Preserva `BLANK` | `BLANK` |

### Agregaciones y condicionales

- **`SUM`, `AVERAGE`, `MIN`, `MAX`, `MEDIAN`, `VAR.*`, `STDEV.*`, `PERCENTILE.*`, `PRODUCT`:** Ignoran celdas `BLANK`. Devuelven `BLANK` si no queda ningún valor aplicable no `BLANK` (`VAR.*`/`STDEV.*` lanzan error si quedan menos de 2 números no `BLANK`).
- **`MEDIANX`:** Cuenta los resultados `BLANK` de la expresión como `0` (regla de la página de `MEDIANX`), mientras ignora texto y valores lógicos.
- **`AVERAGEA`:** Cuenta `BLANK` y texto no numérico como `0` tanto en numerador como en denominador (`TRUE` = 1, `FALSE` = 0). Una fuente vacía devuelve `BLANK`; una fuente no vacía con cero filas seleccionadas devuelve `0`.
- **`MINA` / `MAXA`:** Ignoran `BLANK` y texto, convierten `TRUE`/`FALSE` a `1`/`0` y devuelven `0` si no queda ningún valor utilizable (o `BLANK` si la fuente tiene cero filas).
- **`COUNT` / `COUNTA` / `COUNTBLANK` / `COUNTROWS`:** Los cuatro devuelven `BLANK` ante una selección vacía. Sobre una selección no vacía sin celdas aplicables, `COUNT` y `COUNTBLANK` devuelven `BLANK`, mientras que `COUNTA` devuelve `0`.
- **`DISTINCTCOUNT` / `DISTINCTCOUNTNOBLANK`:** `DISTINCTCOUNT` incluye `BLANK` como un valor distinto; `DISTINCTCOUNTNOBLANK` excluye `BLANK` (devuelve `0` en una selección no vacía con todo `BLANK` y `BLANK` en una selección vacía).
- **`DIVIDE(num, den[, alt])`:** Si `num` es `BLANK`, devuelve `BLANK` inmediatamente (antes de inspeccionar `den` o `alt`). Si `den` es `0` o `BLANK`, devuelve `alt` (por defecto `BLANK`).
- **`COALESCE(a, b, ...)`:** Devuelve el primer argumento distinto de `BLANK` (`0`, `""` y `FALSE` no son `BLANK`).
- **`IF(cond, t, f)`:** Si una rama de resultado evalúa a `BLANK` y la otra rama es sintácticamente booleana, `BLANK` se convierte en `FALSE`; en caso contrario se conserva `BLANK`.

## Conversiones de tipo

### Conversiones implícitas

- **Aritmética binaria (`+`, `-`, `*`, `/`, `^`):** Convierte `Number`, `Decimal`, `Boolean` (`1`/`0`), `DateTime` (número serie) y texto numérico invariante válido (`"6" + "4" = 10`). El texto no numérico lanza `TypeMismatch`.
- **Funciones numéricas escalares (`ABS`, `SQRT`, `SIN`, etc.):** Convierten `Number`, `Boolean`, `BLANK` (`0`) y `DateTime` (cuando aplica), pero **rechazan** cadenas de texto (`SQRT("4")` produce error).
- **Negación unaria (`-`):** Convierte números/booleanos/fechas/BLANK numéricamente y rechaza texto. El operador `+` unario devuelve cada tipo sin modificar.
- **Concatenación (`&`) y `COMBINEVALUES`:** Convierten `Number`, `Decimal`, `Boolean` (`TRUE`/`FALSE`), `DateTime` (ISO canónico) y `BLANK` (`""`) a `String`.

### Conversiones explícitas

- **`VALUE(text)`:** Analiza texto recortado usando sintaxis `f64` de Rust invariante a configuración regional (incluyendo signos y notación científica). Rechaza `BLANK`, valores no textuales, comas decimales, símbolos de moneda y cadenas no finitas.
- **`CONVERT(expr, Datatype)`:** Acepta palabras clave de tipo sin comillas:
  - `BOOLEAN` / `LOGICAL` (rechaza `BLANK`)
  - `DOUBLE` (rechaza `BLANK`)
  - `INTEGER` / `INT64` (trunca hacia cero dentro del rango entero exacto de `f64`; `BLANK` devuelve `BLANK`)
  - `STRING` / `TEXT` (`BLANK` devuelve `""`)
  - `CURRENCY` / `DECIMAL` (punto fijo a escala 4; `BLANK` devuelve `BLANK`)
  - `DATETIME` (acepta `DateTime`, texto ISO de fecha/fecha-hora o `Number` serie dentro del perfil; `BLANK` devuelve `BLANK`)
- **`FORMAT(value, format_string[, locale])`:** Da formato a valores numéricos, decimales, de fecha y booleanos bajo un perfil fijo `en-US` (solo se acepta configuración regional omitida o `"en-US"`). Un valor `BLANK` devuelve `""`; un valor de texto se devuelve sin cambios.

## Comparaciones: `=` frente a `==` y ordenación entre tipos (`ADR 0024`)

Ravel implementa las reglas de comparación entre tipos de Microsoft DAX:

1. **Igualdad flexible (`=` y `<>`):**
   - `BLANK` se convierte en `0`, `""` o `FALSE` según el tipo del otro operando: `BLANK() = 0` es `TRUE`, `BLANK() = ""` es `TRUE`, `BLANK() = FALSE()` es `TRUE`.
   - `DateTime` es igual a su número serie (`DATE(2020, 1, 1) = 43831` es `TRUE`) y convierte texto de fecha ISO válido (`DATE(2020, 1, 1) = "2020-01-01"` es `TRUE`).
   - Valores de distinto rango sin conversión implícita son desiguales: `"12" = 12` es `FALSE`, `TRUE() = 1` es `FALSE`.
   - La igualdad de `String` utiliza el intercalador ICU4X del modelo (por defecto `en-US`, insensible a mayúsculas/minúsculas, sensible a acentos, normalizado canónicamente).
2. **Igualdad estricta (`==`), `IN`, `TREATAS`, `VALUES`, `SWITCH` y claves de relación:**
   - Sin conversión de `BLANK` ni conversión entre tipos: `BLANK() == 0` es `FALSE`, `BLANK() == ""` es `FALSE`, `DATE(2020, 1, 1) == 43831` es `FALSE`.
   - `BLANK() == BLANK()` es `TRUE`.
   - Excepción en `SWITCH`: conforme a la regla documentada de `SWITCH` de Microsoft, una expresión objetivo `BLANK` coincide con una rama `FALSE` si aparece antes de cualquier rama `BLANK`, y nunca coincide con `0` ni `TRUE`.
3. **Comparaciones ordenadas (`<`, `<=`, `>`, `>=`):**
   - Nunca producen errores de conversión entre tipos. Los tipos de operandos se ordenan por rango:
     $$\text{Boolean} > \text{Text} > (\text{Number} \equiv \text{Date} \equiv \text{Decimal})$$
   - Por lo tanto `FALSE() > "true"` es `TRUE` y `"12" > 12` es `TRUE`.
   - `BLANK` se convierte en `0`, `""` o `FALSE` según el tipo del otro operando (`BLANK() < 1` es `TRUE`; `BLANK() < ""` es `FALSE`).

## Precisión numérica y manejo de errores

- **División por cero y resultados no finitos (`ADR 0005`):** A diferencia de Power BI/Excel, que propagan `+Infinity`, `-Infinity` y `NaN` para `1 / 0`, `-1 / 0`, `0 / 0` y `4 / BLANK()`, Ravel lanza `EvalErrorKind::DivisionByZero` / `NonFinite` (o `ModelErrorKind::DivisionByZero` / `NonFinite`). Utilice `DIVIDE` para razones protegidas.
- **Núcleos numéricos compensados y estables:** `SUM` y `AVERAGE` usan el acumulador compensado `StableSum` de Ravel; `VAR.*` y `STDEV.*` usan el algoritmo en línea de Welford; `CORREL` reescala las desviaciones por la magnitud máxima para evitar desbordamientos o subdesbordamientos intermedios.
- **Dominio entero exacto en `f64` (`+/-(2^53 - 1)`):** `BITAND`, `BITOR`, `BITXOR`, `BITLSHIFT`, `BITRSHIFT`, `ODD`, `EVEN`, `ISODD`, `ISEVEN`, `GCD`, `LCM`, `COMBIN`, `COMBINA`, `PERMUT` y `RANDBETWEEN` validan límites enteros para que los resultados sigan siendo exactos en `f64`.
- **Captura de errores en tiempo de ejecución:** `IFERROR(expr, fallback)` e `ISERROR(expr)` capturan errores de evaluación en ejecución (`DivisionByZero`, `NonFinite`, `Domain`, `UserRaised` de `ERROR(...)`), mientras que los errores de validación (nombres desconocidos, aridad incorrecta, ausencia de contexto de fila) fallan de forma temprana antes de la ejecución.
- **Diagnósticos de error estructurados:** Los errores se exponen mediante `EvalError` (`EvalErrorKind`) y `ModelError` / `ExpressionDiagnostic` (`ModelErrorKind`), documentados en `Documentation/catalogs/error-codes.json`.
