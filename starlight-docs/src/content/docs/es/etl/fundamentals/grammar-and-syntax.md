---
title: Gramática y sintaxis de M
description: Reglas léxicas, límites del analizador, formas de expresión, precedencia de operadores y sintaxis no soportada en el subconjunto M de etl-transform.
sidebar:
  label: Gramática y sintaxis
---

El analizador del subconjunto Power Query M (`Engines/ETL/crates/etl-transform/src/m_lang.rs`) y su evaluador (`Engines/ETL/crates/etl-transform/src/m_eval.rs`) implementan un subconjunto determinista y acotado de Power Query M con diagnósticos anclados por desplazamiento en bytes y línea/columna base 1 (`SourceSpan`).

## Límites estrictos de seguridad

| Límite | Valor | Constante / Ubicación | Comportamiento ante error |
|---|---|---|---|
| Tamaño máximo de script M | `512 KiB` (`524_288` bytes) | `MAX_M_SCRIPT_BYTES` (`m_lang.rs:14`) | `TransformError::InvalidInput` antes del análisis léxico |
| Profundidad máxima de anidamiento sintáctico | `48` | `MAX_M_DEPTH` (`m_lang.rs:15`) | `TransformError::InvalidInput` con `SourceSpan` |
| Profundidad máxima de evaluación recursiva | `128` | `MAX_EVAL_DEPTH` (`m_eval.rs:25`) | `TransformError::Execution` con `SourceSpan` |
| Máximo de elementos en rango de lista | `1_000_000` | `m_eval.rs:596` | `MValue::Error` (`Expression.Error`) |
| Tamaño de script DSL de pipelines (analizador separado) | `256 KiB` (`262_144` bytes) | `MAX_SCRIPT_BYTES` (`lang.rs:25`) | `TransformError::InvalidInput` |
| Profundidad de expresión DSL (analizador separado) | `64` | `MAX_EXPR_DEPTH` (`lang.rs:26`) | `TransformError::InvalidInput` |

## Estructura léxica

### Comentarios y espacios

- Comentarios de una línea: `// ...` hasta el salto de línea (`\n`).
- Comentarios de bloque: `/* ... */` (no anidados). Los comentarios de bloque sin cierre fallan con `M syntax error at line:col: unterminated block comment`.

### Cadenas y escape de comillas

Las cadenas se delimitan con comillas dobles `"..."`. Las comillas internas se escapan duplicándolas (`""`), al igual que en Power Query M:

```powerquery
"hello ""world"""
```

### Identificadores, identificadores entrecomillados y `@ident`

- Los identificadores estándar comienzan por un carácter alfabético o `_`, seguido de alfanuméricos o `_`.
- Los nombres con punto como `Table.SelectRows` o `Int64.Type` se combinan en `parse_postfix` en un único nodo `MExpr::Ident("Table.SelectRows")` cuando la base es `MExpr::Ident`.
- Los identificadores con espacios o caracteres especiales usan `#"..."` (por ejemplo `#"Col Space"`) y admiten escape `""` en su interior (`TokenKind::QuotedIdent`).
- El prefijo `@` (`@ident` o `@#"name"`) se acepta en `parse_primary` (`m_lang.rs:1410-1417`) y elimina `@`, emitiendo `MExpr::Ident(name)` para referencias recursivas en `let` o funciones.
- Un `_` aislado se analiza como `MExpr::ImplicitParam` (resuelto contra `"_"` en el ámbito léxico).

### Literales

| Forma literal | Variante AST | Notas |
|---|---|---|
| `null` | `MLiteral::Null` | Evalúa a `MValue::Null` |
| `true`, `false` | `MLiteral::Logical(bool)` | Evalúa a `MValue::Logical` |
| `42` | `MLiteral::Int(i64)` | Pasa a `MLiteral::Decimal` si excede el rango `i64` |
| `12.34` | `MLiteral::Decimal(String)` | Lexema decimal exacto (sin exponente `e`/`E`) |
| `1e5`, `2.5E-3` | `MLiteral::Number(f64)` | La notación científica se analiza como IEEE 754 `f64` |
| `"text"` | `MLiteral::Text(String)` | Cadena UTF-8 |
| `#date(y, m, d)` | `MLiteral::Date(i32, u8, u8)` | Los argumentos deben ser literales enteros (`expect_int_lit`) |
| `#time(h, m, s)` | `MLiteral::Time(u8, u8, f64)` | `h < 24`, `m < 60`, `s < 60` |
| `#datetime(y, mo, d, h, mi, s)` | `MLiteral::DateTime(...)` | Milisegundos epoch UTC sin zona horaria |
| `#duration(d, h, m, s)` | `MLiteral::Duration(i64, i64, i64, f64)` | Almacenado en milisegundos |
| `#table(columns, rows)` | `MExpr::Invoke(Ident("#table"), [cols, rows])` | Reescrito a invocación de `#table` |

## Documentos y expresiones

### Expresiones `let ... in ...`

Una expresión `let` introduce enlaces ordenados evaluados de forma **perezosa con memoización**:

```powerquery
let
    a = b + 1,
    unused = error "never evaluated",
    b = 10
in
    a
```

- Se admiten referencias hacia adelante porque todos los enlaces se insertan en el `MEnv` hijo como `BindingState::Unevaluated` antes de evaluar `body`.
- Una vez resuelto, el enlace pasa a `BindingState::Evaluated` (memoizado).
- Los ciclos directos o mutuos atraviesan `BindingState::Evaluating` y devuelven un error M (`Expression.Error: cyclic reference to '<name>'`).
- Los nombres duplicados dentro del mismo bloque `let` se rechazan en análisis sintáctico (`m_lang.rs:906-911`).

### Documentos `section`

`parse_m_document` admite documentos `section` (`MDocument::Section`):

```powerquery
section MySection;
MinThreshold = 15;
shared Scaled = let x = MinThreshold * 2 in x;
```

- `MContext::eval_script` (`m_eval.rs:294-309`) inserta todos los miembros de forma perezosa en un `MEnv` hijo, evalúa cada miembro `shared` (más el último miembro si no estaba incluido) y devuelve un `MValue::Record`.
- `MContext::eval_step(script, step_name)` (`m_eval.rs:314-339`) evalúa directamente cualquier miembro nombrado de una `section` o enlace `let` de nivel superior.

### Funciones, cierres y `each`

- Funciones anónimas o parametrizadas: `(x, optional y as number) as number => x + (y ?? 0)`.
- Los cierres capturan su `Rc<MEnv>` de definición (`MFunction::Closure`), preservando el ámbito léxico ante sombreado en el llamador.
- Los parámetros `optional` toman `MValue::Null` si se omiten. Pasar menos parámetros que los obligatorios o más que el total produce `Expression.Error`.
- Las anotaciones de tipo (`as number`, retorno `as text`) se almacenan en `MParam.ty` y `MExpr::Function.return_type` como metadatos; **no** se comprueban ni fuerzan en tiempo de invocación.
- `each <expr>` es azúcar sintáctico para `(_) => <expr>`. Los accesos aislados `[Field]` y `[[A], [B]]` toman `MExpr::ImplicitParam` (`_`) como objetivo.

### Condicionales y manejo de errores

- `if cond then a else b` exige que `cond` evalúe estrictamente a `MValue::Logical(true)` o `MValue::Logical(false)`. Cualquier otro valor (incluido `null`) produce `Type.Error`. Los errores M en `cond` se propagan directamente.
- `try expr otherwise fallback` captura cualquier `MValue::Error` emitido por `expr` y evalúa `fallback`.
- `try expr` (sin `otherwise`) devuelve un registro de estado:
  - Éxito: `[HasError = false, Value = <result>]`
  - Error: `[HasError = true, Error = [Reason = <reason>, Message = <message>]]`
- `error expr` construye un `MValue::Error` a partir de un `Text` (usando `"Expression.Error"`) o un `Record` con campos `Reason` y `Message` (típicamente construido con `Error.Record(reason, message)`).

### Listas, rangos, registros e indexación

- Listas: `{1, 2, 3}`. Rangos: `{start..end}` donde ambos límites deben evaluar a enteros. Si `end < start`, devuelve `{}`; si `end - start > 1_000_000`, produce `Expression.Error`.
- Registros: `[a = 1, #"b c" = "x"]`. Los nombres de campo duplicados en un literal se rechazan en análisis sintáctico (`m_lang.rs:1693-1698`).
- Acceso a campos: `record[Field]` (error si falta) y `record[Field]?` (devuelve `null` si falta o el objetivo es `null`). Sobre una `Table`, `table[Col]` devuelve los valores de la columna como `List`.
- Proyección de registros: `record[[A], [B]]` (o `record[[A], [B]]?` para campos opcionales).
- Acceso por elemento: `list{idx}` (base 0) o `list{idx}?`; `table{idx}` (registro de fila base 0) o `table{idx}?`.

## Precedencia de operadores (de menor a mayor)

| Precedencia | Operadores | Asociatividad | Notas |
|---|---|---|---|
| 1 (menor) | `??` | Izquierda | Coalescencia nula con cortocircuito |
| 2 | `or` | Izquierda | Disyunción lógica trivaluada con cortocircuito |
| 3 | `and` | Izquierda | Conjunción lógica trivaluada con cortocircuito |
| 4 | `is`, `as`, `meta` | Izquierda | Comprobación/aserción de tipo en ejecución (`meta` devuelve el operando izquierdo sin cambios) |
| 5 | `=`, `<>` | Izquierda | Igualdad / desigualdad (nunca propaga `null` a `null`) |
| 6 | `<`, `<=`, `>`, `>=` | Izquierda | Comparación de orden (propaga `null`) |
| 7 | `+`, `-`, `&` | Izquierda | Suma, resta, concatenación (texto, lista o combinación de registros) |
| 8 | `*`, `/` | Izquierda | Multiplicación, división (`Int` exacto si es divisible, si no `Number`) |
| 9 | Unarios `+`, `-`, `not` | Prefijo | `not` propaga `null` |
| 10 (mayor) | `()`, `[]`, `{}`, `.` | Postfijo | Invocación, acceso a campo/proyección, acceso por índice, identificador con punto |

## Sintaxis y características explícitamente no implementadas

Las siguientes construcciones estándar de Power Query M **no están implementadas** en `m_lang.rs` ni en `m_eval.rs`:

| Característica | Comportamiento en `etl-transform` | Referencia en código |
|---|---|---|
| `try ... catch (...) => ...` | `catch` no es palabra clave; falla en análisis sintáctico | `m_lang.rs:290-291`, `959-976` |
| Selección de fila por clave `table{[Key = 1]}` | `MExpr::ItemAccess` sobre `MTable` exige un índice entero (`as_i64()`) y devuelve `Expression.Error: invalid table item selector` para registros | `m_eval.rs:782-802` |
| Proyección de columnas en tabla `table[[A], [B]]` | `MExpr::Projection` solo soporta `MValue::Record` y devuelve `Type.Error: cannot project fields on Table` | `m_eval.rs:732-755` |
| `#datetimezone(...)` y `#binary(...)` | Rechazados en análisis sintáctico con `unsupported '#' literal` | `m_lang.rs:1551-1554` |
| `Web.Contents`, `File.Contents`, `Sql.Database` | No declarados en `BUILTINS`; las fuentes de datos se registran mediante `MContext::add_source` | `m_eval.rs:278-281`, `401-495` |
| Metadatos en tiempo de ejecución (`x meta [y = 1]`) | Analiza y evalúa ambos operandos, descarta el registro de metadatos y devuelve `x` | `m_eval.rs:1148` |
| Validación dinámica de tipos en funciones | Las anotaciones `as <type>` en parámetros y retorno solo se guardan en el AST y no se aplican al invocar | `m_eval.rs:656-660`, `1539-1559` |
