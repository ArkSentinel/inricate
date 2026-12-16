---
title: Grammar and Syntax
description: Formal expression grammar, UTF-8 lexical rules, comments, identifiers, literals, operators, precedence, IN membership, and VAR...RETURN scope in Ravel DAX.
sidebar:
  label: Grammar and Syntax
---

Ravel uses a single unified lexer (`Engines/Ravel/src/lexer.rs`) and recursive-descent Pratt parser (`Engines/Ravel/src/parser.rs`) shared across scalar expressions, model measures, calculated columns, and full DAX queries (`Engines/Ravel/src/query.rs`).

## Input Encoding and Parser Ceilings

Every input passed to `ravel::parse` or `ravel::parse_query` must be valid **UTF-8** and contain exactly one expression or query. Ravel enforces deterministic parser ceilings calibrated to prevent stack overflow and unbounded memory allocation:

| Ceiling | Limit | Diagnostic Behavior |
|---|---|---|
| Maximum input size (`MAX_EXPRESSION_BYTES`) | `1,048,576` bytes (1 MiB) | `ParseError` at the last valid UTF-8 character boundary at or before 1 MiB |
| Maximum lexical tokens (`MAX_TOKENS`) | `4,096` tokens | `ParseError` at the token exceeding 4,096 |
| Synthesized AST nodes | `4,096` nodes | Refuses nested omitted `RANKX` expressions that expand past 4,096 nodes |
| Parser nesting depth | `128` levels | `ParseError` (`expression nesting exceeds 128 levels`) |
| Model validation nesting depth | `32` combined expression + measure levels | `ModelErrorKind::ResourceLimit { limit: "model expression nesting" }` |
| Evaluation nesting backstop | `64` frame levels (`2 * 32`) | `ModelErrorKind::ResourceLimit` |

`ParseError` carries a zero-based UTF-8 byte `offset` guaranteed to fall on a character boundary, allowing editors to place carets directly without re-scanning.

## Locale-Invariant Separators (`ADR 0015`)

Ravel's grammar is strictly **locale-invariant**:

- **Decimal separator:** `.` (period).
- **Argument, list, and table-cell separator:** `,` (comma).

There is no localized grammar mode. A semicolon (`;`) fails lexing with an explicit message naming `,` and `.` as the required separators. A top-level decimal comma fails parsing, while `ROUND(1,5)` parses as a valid two-argument call; localized formula editors (such as Decode BI's UI) are responsible for translating localized separators before calling Ravel.

## Comments

Both expressions and queries skip standard DAX comments uniformly (`lexer.rs:72-97`):

```dax
// Single-line C-style comment
-- Single-line SQL-style comment
/* Multi-line
   block comment */
SUM(Sales[Amount])
```

An unclosed `/*` block comment returns a lexical error anchored at the starting offset of `/*`.

## Formal Expression Grammar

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
                   | "(" expression ("," expression)+ ")"   /* tuple for IN */

date-literal      := ("dt" | "DT") '"' YYYY-M[M]-D[D] [ ("T" | " ") hh:mm:ss ] '"'
table-constructor := "{" cell-or-row ("," cell-or-row)* "}"
var-return-expr   := ("VAR" identifier "=" expression)+ "RETURN" expression
```

## Identifiers and Object References

DAX keywords and function names are **case-insensitive** (`SUM`, `sum`, `Sum`). Object names (tables, columns, measures) resolve according to `ADR 0015`:

- **Name matching key:** Unicode default lowercase per scalar (`str::to_lowercase`), **culture-independent** and **accent-sensitive**, with no Unicode normalization. Thus `"SALES"` and `"Sales"` resolve to the same table, while `"Ventes régionales"` and `"Ventes regionales"` are distinct names (`ADR 0022` collation applies to data values, not object names).
- **Delimiters and escaping:**
  - Table names containing spaces, keywords, or Unicode characters are enclosed in single quotes: `'Internet Sales'`. Doubled single quotes escape a literal quote: `'Bob''s Sales'`.
  - Column and measure names are enclosed in square brackets: `[Net Amount]`. Doubled right brackets escape a literal `]`: `[Net]]Amount]`. Leading and internal spaces inside delimiters are significant (`[Net total]` differs from `[ Net total]`).
  - A quoted table name by itself is a valid table expression (`'Internet Sales'`).
  - Dotted names such as `Sales.Amount` are **not** table-column references; `.` is not a valid object-name delimiter, so `Sales.Amount` is tokenized as one identifier (permitted for namespaced query UDFs in `DEFINE FUNCTION` or built-in names like `VAR.P`, `ISO.CEILING`, `INFO.TABLES`).

### Bare `[Name]` vs. `Table[Name]` Resolution

| Reference Form | Resolution Rule |
|---|---|
| `Table[Name]` | Resolves physical column `Name` on `Table`. If `Table` exists but has no physical or `DEFINE COLUMN` column named `Name`, Ravel checks whether `Name` is a measure (because measures have no home table in Ravel) and evaluates it with context transition. Column aggregates such as `SUM(Sales[Measure])` still reject measures with `UnknownColumn`. |
| `[Name]` | Inside an active row context or projection, resolves an exposed column or `DEFINE COLUMN` on the iterated table; otherwise resolves a measure. **Never** resolves to a `VAR` binding (`Expr::Bracketed`). |
| `Name` (bare) | Resolves an in-scope `VAR` binding first, then an exposed column/measure depending on context. |

Missing tables raise `ModelErrorKind::UnknownTable`; an existing table lacking the column or measure raises `ModelErrorKind::UnknownColumn`; an unresolved `[Name]` raises `ModelErrorKind::UnknownMeasure`; empty (`[]`) or unterminated delimiters fail parsing at the delimiter byte offset.

## Literals

### Numeric and Scientific Literals

Numeric literals represent finite IEEE-754 `f64` values with optional decimal point and optional exponent (`1000`, `3.14`, `.5`, `1E3`, `1.5E-3`, `2E+10`, `3.1E-1`):

- `1E3` is parsed as the number `1000`, even if a column named `1E3` exists.
- A bare `E3` (no leading digits) remains an identifier.
- `1E` (exponent letter with no digits) lexes as the number `1` followed by identifier `E`.
- Fractional exponents (`1E1.5`) and values overflowing `f64` are refused with a parse error.

### String Literals

Strings are UTF-8 text enclosed in double quotes (`"hello"`). Doubled double quotes represent a literal double quote (`"He said ""hi"""`).

### Boolean and BLANK Literals

`TRUE`, `FALSE`, and `BLANK` (and function calls `TRUE()`, `FALSE()`, `BLANK()`) produce Boolean and `BLANK` values.

### Date and Datetime Literals (`dt"..."`)

Ravel supports the three standard DAX `dt"..."` forms (`lexer.rs:138-143, 204-211`):

- `dt"YYYY-MM-DD"` (evaluates to midnight `00:00:00`)
- `dt"YYYY-MM-DDThh:mm:ss"`
- `dt"YYYY-MM-DD hh:mm:ss"`

The `dt` prefix is case-insensitive (`dt"..."`, `DT"..."`) and must appear immediately before the opening `"`. Month and day allow 1 or 2 digits (e.g., `dt"2015-1-9T02:30:00"`). Dates must represent valid Gregorian dates within `1900-03-01` through `9999-12-31`; fractional seconds, out-of-range years, invalid calendar dates (such as `2023-02-29` or `2023-04-31`), and malformed shapes fail parsing at the literal's offset. `dt` without an adjacent `"` remains a normal identifier (`dt`, `dt.x`, `[dt]`).

## Operators and Precedence

Binary operators at equal precedence associate **left-to-right**. From lowest to highest precedence (`Engines/Ravel/src/parser.rs:604-609, 917-936`):

| Precedence | Operators | Category | Notes |
|---|---|---|---|
| 1 (lowest) | `\|\|`, `OR` | Logical OR | Short-circuits on `TRUE`; two `BLANK`s yield `BLANK` |
| 2 | `&&`, `AND` | Logical AND | Short-circuits on `FALSE`; two `BLANK`s yield `BLANK` |
| 3 | `=`, `==`, `<>`, `!=`, `<`, `<=`, `>`, `>=`, `IN`, prefix `NOT` / `!` | Comparison, Membership, Logical Negation | `NOT` binds at precedence 3 (so `NOT x IN {1, 2}` parses as `NOT (x IN {1, 2})`). `NOT IN` is not a single operator token. |
| 4 | `&` | Text Concatenation | Coerces operands to text (`BLANK` becomes `""`) |
| 5 | `+`, `-` | Addition, Subtraction | Binary arithmetic coerces numeric text and treats single `BLANK` as `0` |
| 6 | `*`, `/` | Multiplication, Division | `/` raises `DivisionByZero` / `NonFinite` on zero or `BLANK` divisor (`ADR 0005`) |
| 7 | Unary `+`, Unary `-` | Unary Sign | Unary `+` returns any operand unchanged (`+"abc"` = `"abc"`, `+TRUE()` = `TRUE`, `+BLANK()` = `BLANK`); unary `-` negates numerically and rejects text |
| 8 (highest) | `^` | Exponentiation | Left-associative in Ravel (`parser.rs:547`) |

### `IN` Membership Syntax

`IN` supports three forms using strict typed equality (`==` semantics, distinguishing `BLANK` from `0` and `""`):

1. **Scalar list:** `Sales[Category] IN {"A", "B", "C"}` (empty `{}` is a parse error).
2. **Positional tuple list:** `(Sales[Year], Sales[Region]) IN {(2024, "North"), (2025, "South")}` (supported in scalar expressions and single-table `CALCULATE` filters; preserves tuple correlation).
3. **Single-column table expression:** `Sales[ProductId] IN VALUES(TopProducts[ProductId])` (the right-hand table expression must expose exactly one column; zero rows evaluates to `FALSE` or selects no rows).

## `VAR ... RETURN`

`VAR` declares immutable sequential bindings evaluated in the definition's context:

```dax
VAR TotalSales = SUM(Sales[Amount])
VAR PriorYear = CALCULATE(SUM(Sales[Amount]), SAMEPERIODLASTYEAR('Date'[Date]))
RETURN
    DIVIDE(TotalSales - PriorYear, PriorYear)
```

- **Scalar vs. Table variables:** A `VAR` bound to a table expression (e.g., `FILTER`, `VALUES`, `SELECTCOLUMNS`, `ADDCOLUMNS`, `GENERATESERIES`, `{...}`, `ROW`, `DATATABLE`) materializes its rows once in definition context and preserves exposed column names and physical lineage.
- **Name rules:** A table variable cannot reuse the name of an existing model table (`ModelErrorKind::InvalidName`). A scalar variable shadows bare names of columns or aliases, whereas `Table[Column]` continues to read the physical column and `[Measure]` continues to read the measure (`C5`, `C8`).

## Scalar vs. Table Expressions

DAX separates expressions by return shape:

- **Scalar expressions** evaluate to one `Value` (`Number`, `String`, `Boolean`, `DateTime`, `Decimal`, or `Blank`). Passing a table expression where a scalar is required (or vice versa) fails validation with `TypeMismatch` or `InvalidCall`.
- **Table expressions** produce a sequence of `RowFrame` rows with column names and optional physical column lineage. Table expressions include model table names, `FILTER`, `VALUES`, `DISTINCT`, `ALL`, `ALLNOBLANKROW`, `ALLSELECTED`, `CALCULATETABLE`, `SUMMARIZE`, `SUMMARIZECOLUMNS`, `GROUPBY`, `ADDCOLUMNS`, `SELECTCOLUMNS`, `CROSSJOIN`, `GENERATE`, `GENERATEALL`, `UNION`, `INTERSECT`, `EXCEPT`, `NATURALINNERJOIN`, `NATURALLEFTOUTERJOIN`, `TOPN`, `GENERATESERIES`, `ADDMISSINGITEMS`, `SUBSTITUTEWITHINDEX`, window table functions (`INDEX`, `OFFSET`, `WINDOW`), time-intelligence table functions, `ROW(...)`, `DATATABLE(...)`, and rectangular table constructors (`{1, 2}` exposing `[Value]`, or `{(1, "A"), (2, "B")}` exposing `[Value1]`, `[Value2]`). A bare `{}` outside `DATATABLE`'s rows argument is a parse error.
