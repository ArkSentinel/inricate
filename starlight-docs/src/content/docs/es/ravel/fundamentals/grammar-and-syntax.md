---
title: Gramática y sintaxis
description: Gramática formal de expresiones, reglas léxicas UTF-8, comentarios, identificadores, literales, operadores, precedencia, pertenencia IN y alcance VAR...RETURN en Ravel DAX.
sidebar:
  label: Gramática y sintaxis
---

Ravel utiliza un único analizador léxico unificado (`Engines/Ravel/src/lexer.rs`) y un analizador sintáctico descendente recursivo de Pratt (`Engines/Ravel/src/parser.rs`) compartidos entre expresiones escalares, medidas del modelo, columnas calculadas y consultas DAX completas (`Engines/Ravel/src/query.rs`).

## Codificación de entrada y límites del analizador

Toda entrada enviada a `ravel::parse` o `ravel::parse_query` debe ser **UTF-8** válido y contener exactamente una expresión o consulta. Ravel aplica límites deterministas calibrados para evitar desbordamientos de pila y asignaciones de memoria no acotadas:

| Límite | Tope | Comportamiento diagnóstico |
|---|---|---|
| Tamaño máximo de entrada (`MAX_EXPRESSION_BYTES`) | `1,048,576` bytes (1 MiB) | `ParseError` en el último límite de carácter UTF-8 válido igual o anterior a 1 MiB |
| Máximo de tokens léxicos (`MAX_TOKENS`) | `4,096` tokens | `ParseError` en el token que supera los 4,096 |
| Nodos AST sintetizados | `4,096` nodos | Rechaza expresiones `RANKX` con omisiones anidadas que superen los 4,096 nodos |
| Profundidad de anidamiento del analizador | `128` niveles | `ParseError` (`expression nesting exceeds 128 levels`) |
| Profundidad de validación en modelo | `32` niveles combinados de expresión + medida | `ModelErrorKind::ResourceLimit { limit: "model expression nesting" }` |
| Tope de respaldo en evaluación | `64` niveles de marco (`2 * 32`) | `ModelErrorKind::ResourceLimit` |

`ParseError` incluye un `offset` de bytes UTF-8 basado en cero garantizado sobre un límite de carácter válido, lo que permite a los editores ubicar el cursor sin volver a explorar el texto.

## Separadores invariantes a la configuración regional (`ADR 0015`)

La gramática de Ravel es estrictamente **invariante a la configuración regional**:

- **Separador decimal:** `.` (punto).
- **Separador de argumentos, listas y celdas de tabla:** `,` (coma).

No existe ningún modo gramatical localizado. Un punto y coma (`;`) falla en el análisis léxico con un mensaje explícito que nombra `,` y `.` como separadores obligatorios. Una coma decimal en el nivel superior falla al analizar, mientras que `ROUND(1,5)` se analiza como una llamada válida de dos argumentos; los editores de fórmulas localizados (como la interfaz de Decode BI) son responsables de traducir los separadores locales antes de invocar a Ravel.

## Comentarios

Tanto las expresiones como las consultas omiten de forma uniforme los comentarios estándar de DAX (`lexer.rs:72-97`):

```dax
// Comentario de una línea estilo C
-- Comentario de una línea estilo SQL
/* Comentario de bloque
   multilínea */
SUM(Sales[Amount])
```

Un comentario de bloque `/*` sin cierre devuelve un error léxico anclado en el desplazamiento inicial de `/*`.

## Gramática formal de expresiones

```text
expression        := primary | unary expression | expression binary-op expression
primary           := number
                   | string
                   | date-literal
                   | TRUE | FALSE | BLANK
                   | identifier
                   | identifier "[" bracketed-name "]"
                   | quoted-table "[" bracketed-name "]"
                   | "[" measure-name "]"
                   | identifier "(" [arg-list] ")"
                   | scalar-expression "IN" "{" expression ("," expression)* "}"
                   | scalar-expression "IN" table-expression
                   | table-constructor
                   | var-return-expr
                   | "(" expression ")"
                   | "(" expression ("," expression)+ ")"   /* tupla para IN */

date-literal      := ("dt" | "DT") '"' YYYY-M[M]-D[D] [ ("T" | " ") hh:mm:ss ] '"'
table-constructor := "{" cell-or-row ("," cell-or-row)* "}"
var-return-expr   := ("VAR" identifier "=" expression)+ "RETURN" expression
```

## Identificadores y referencias a objetos

Las palabras clave y los nombres de funciones DAX no distinguen entre mayúsculas y minúsculas (`SUM`, `sum`, `Sum`). Los nombres de objetos (tablas, columnas, medidas) se resuelven conforme a `ADR 0015`:

- **Clave de coincidencia de nombres:** Minúsculas predeterminadas Unicode por escalar (`str::to_lowercase`), **independiente de la cultura** y **sensible a acentos**, sin normalización Unicode. Así, `"SALES"` y `"Sales"` resuelven a la misma tabla, mientras que `"Ventes régionales"` y `"Ventes regionales"` son nombres distintos (la intercalación de `ADR 0022` rige los valores de datos, no los nombres de objetos).
- **Delimitadores y escape:**
  - Los nombres de tabla que contienen espacios, palabras clave o caracteres Unicode se encierran entre comillas simples: `'Internet Sales'`. Las comillas simples duplicadas escapan una comilla literal: `'Bob''s Sales'`.
  - Los nombres de columnas y medidas se encierran entre corchetes: `[Net Amount]`. Los corchetes derechos duplicados escapan un `]` literal: `[Net]]Amount]`. Los espacios iniciales e internos dentro de los delimitadores son significativos (`[Net total]` difiere de `[ Net total]`).
  - Un nombre de tabla entrecomillado por sí solo es una expresión de tabla válida (`'Internet Sales'`).
  - Los nombres con punto como `Sales.Amount` **no** son referencias tabla-columna; `.` no es un delimitador válido de objeto, por lo que `Sales.Amount` se tokeniza como un único identificador (permitido para UDFs con espacio de nombres en `DEFINE FUNCTION` o nombres integrados como `VAR.P`, `ISO.CEILING`, `INFO.TABLES`).

### Resolución de `[Name]` frente a `Table[Name]`

| Forma de referencia | Regla de resolución |
|---|---|
| `Table[Name]` | Resuelve la columna física `Name` en `Table`. Si `Table` existe pero no posee una columna física o `DEFINE COLUMN` llamada `Name`, Ravel comprueba si `Name` es una medida (ya que en Ravel las medidas no tienen tabla base fija) y la evalúa con transición de contexto. Las agregaciones de columna como `SUM(Sales[Measure])` siguen rechazando medidas con `UnknownColumn`. |
| `[Name]` | Dentro de un contexto de fila o proyección activa, resuelve una columna expuesta o `DEFINE COLUMN` en la tabla iterada; en caso contrario resuelve una medida. **Nunca** resuelve a una vinculación `VAR` (`Expr::Bracketed`). |
| `Name` (sin corchetes) | Resuelve primero una vinculación `VAR` en alcance y después una columna expuesta o medida según el contexto. |

Las tablas inexistentes producen `ModelErrorKind::UnknownTable`; una tabla existente sin esa columna ni medida produce `ModelErrorKind::UnknownColumn`; un `[Name]` sin resolver produce `ModelErrorKind::UnknownMeasure`; los delimitadores vacíos (`[]`) o sin cerrar fallan al analizar en el desplazamiento en bytes del delimitador.

## Literales

### Literales numéricos y científicos

Los literales numéricos representan valores IEEE-754 `f64` finitos con punto decimal opcional y exponente opcional (`1000`, `3.14`, `.5`, `1E3`, `1.5E-3`, `2E+10`, `3.1E-1`):

- `1E3` se analiza como el número `1000`, incluso si existe una columna llamada `1E3`.
- Un `E3` aislado (sin dígitos iniciales) sigue siendo un identificador.
- `1E` (letra de exponente sin dígitos) se tokeniza como el número `1` seguido del identificador `E`.
- Los exponentes fraccionarios (`1E1.5`) y los valores que desbordan `f64` se rechazan con error de análisis.

### Literales de cadena

Las cadenas son texto UTF-8 entre comillas dobles (`"hello"`). Las comillas dobles duplicadas representan una comilla doble literal (`"He said ""hi"""`).

### Literales booleanos y BLANK

`TRUE`, `FALSE` y `BLANK` (así como las llamadas `TRUE()`, `FALSE()`, `BLANK()`) producen valores booleanos y `BLANK`.

### Literales de fecha y fecha-hora (`dt"..."`)

Ravel soporta las tres formas estándar DAX `dt"..."` (`lexer.rs:138-143, 204-211`):

- `dt"YYYY-MM-DD"` (evalúa a medianoche `00:00:00`)
- `dt"YYYY-MM-DDThh:mm:ss"`
- `dt"YYYY-MM-DD hh:mm:ss"`

El prefijo `dt` no distingue mayúsculas/minúsculas (`dt"..."`, `DT"..."`) y debe aparecer inmediatamente antes de `"` de apertura. El mes y el día aceptan 1 o 2 dígitos (por ejemplo, `dt"2015-1-9T02:30:00"`). Las fechas deben representar fechas gregorianas válidas entre `1900-03-01` y `9999-12-31`; las fracciones de segundo, los años fuera de rango, las fechas de calendario inválidas (como `2023-02-29` o `2023-04-31`) y las formas mal estructuradas fallan en el análisis en el desplazamiento del literal. `dt` sin `"` adyacente permanece como identificador ordinario (`dt`, `dt.x`, `[dt]`).

## Operadores y precedencia

Los operadores binarios de igual precedencia se asocian de **izquierda a derecha**. De menor a mayor precedencia (`Engines/Ravel/src/parser.rs:604-609, 917-936`):

| Precedencia | Operadores | Categoría | Notas |
|---|---|---|---|
| 1 (menor) | `\|\|`, `OR` | OR lógico | Cortocircuita en `TRUE`; dos `BLANK` devuelven `BLANK` |
| 2 | `&&`, `AND` | AND lógico | Cortocircuita en `FALSE`; dos `BLANK` devuelven `BLANK` |
| 3 | `=`, `==`, `<>`, `!=`, `<`, `<=`, `>`, `>=`, `IN`, prefijo `NOT` / `!` | Comparación, pertenencia, negación lógica | `NOT` enlaza con precedencia 3 (por lo que `NOT x IN {1, 2}` se analiza como `NOT (x IN {1, 2})`). `NOT IN` no es un único token operador. |
| 4 | `&` | Concatenación de texto | Convierte operandos a texto (`BLANK` se convierte en `""`) |
| 5 | `+`, `-` | Suma, resta | La aritmética binaria convierte texto numérico y trata un único `BLANK` como `0` |
| 6 | `*`, `/` | Multiplicación, división | `/` lanza `DivisionByZero` / `NonFinite` ante divisor cero o `BLANK` (`ADR 0005`) |
| 7 | `+` unario, `-` unario | Signo unario | `+` unario devuelve cualquier operando sin cambios (`+"abc"` = `"abc"`, `+TRUE()` = `TRUE`, `+BLANK()` = `BLANK`); `-` unario niega numéricamente y rechaza texto |
| 8 (mayor) | `^` | Exponenciación | Asociativo a la izquierda en Ravel (`parser.rs:547`) |

### Sintaxis de pertenencia `IN`

`IN` admite tres formas usando igualdad estricta con tipo (semántica `==`, distinguiendo `BLANK` de `0` y `""`):

1. **Lista escalar:** `Sales[Category] IN {"A", "B", "C"}` (`{}` vacío es error de análisis).
2. **Lista posicional de tuplas:** `(Sales[Year], Sales[Region]) IN {(2024, "North"), (2025, "South")}` (soportado en expresiones escalares y filtros `CALCULATE` de una sola tabla; preserva la correlación de tuplas).
3. **Expresión de tabla de una columna:** `Sales[ProductId] IN VALUES(TopProducts[ProductId])` (la expresión de tabla derecha debe exponer exactamente una columna; cero filas evalúa a `FALSE` o no selecciona filas).

## `VAR ... RETURN`

`VAR` declara vinculaciones secuenciales inmutables evaluadas en el contexto de su definición:

```dax
VAR TotalSales = SUM(Sales[Amount])
VAR PriorYear = CALCULATE(SUM(Sales[Amount]), SAMEPERIODLASTYEAR('Date'[Date]))
RETURN
    DIVIDE(TotalSales - PriorYear, PriorYear)
```

- **Variables escalares frente a variables de tabla:** Un `VAR` vinculado a una expresión de tabla (por ejemplo, `FILTER`, `VALUES`, `SELECTCOLUMNS`, `ADDCOLUMNS`, `GENERATESERIES`, `{...}`, `ROW`, `DATATABLE`) materializa sus filas una sola vez en el contexto de definición y conserva los nombres de columna expuestos y el linaje físico.
- **Reglas de nombres:** Una variable de tabla no puede reutilizar el nombre de una tabla existente del modelo (`ModelErrorKind::InvalidName`). Una variable escalar oculta nombres sin corchetes de columnas o alias, mientras que `Table[Column]` sigue leyendo la columna física y `[Measure]` sigue leyendo la medida (`C5`, `C8`).

## Expresiones escalares frente a expresiones de tabla

DAX separa las expresiones según la forma de su resultado:

- **Expresiones escalares:** Evalúan a un único `Value` (`Number`, `String`, `Boolean`, `DateTime`, `Decimal` o `Blank`). Pasar una expresión de tabla donde se espera un escalar (o viceversa) falla la validación con `TypeMismatch` o `InvalidCall`.
- **Expresiones de tabla:** Producen una secuencia de filas `RowFrame` con nombres de columna y linaje físico opcional de columnas. Incluyen nombres de tablas del modelo, `FILTER`, `VALUES`, `DISTINCT`, `ALL`, `ALLNOBLANKROW`, `ALLSELECTED`, `CALCULATETABLE`, `SUMMARIZE`, `SUMMARIZECOLUMNS`, `GROUPBY`, `ADDCOLUMNS`, `SELECTCOLUMNS`, `CROSSJOIN`, `GENERATE`, `GENERATEALL`, `UNION`, `INTERSECT`, `EXCEPT`, `NATURALINNERJOIN`, `NATURALLEFTOUTERJOIN`, `TOPN`, `GENERATESERIES`, `ADDMISSINGITEMS`, `SUBSTITUTEWITHINDEX`, funciones de tabla de ventana (`INDEX`, `OFFSET`, `WINDOW`), funciones de tabla de inteligencia de tiempo, `ROW(...)`, `DATATABLE(...)` y constructores rectangulares de tabla (`{1, 2}` exponiendo `[Value]`, o `{(1, "A"), (2, "B")}` exponiendo `[Value1]`, `[Value2]`). Un `{}` aislado fuera del argumento de filas de `DATATABLE` es un error de análisis.
