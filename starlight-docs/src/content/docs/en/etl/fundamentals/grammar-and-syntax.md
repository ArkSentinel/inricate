---
title: M Grammar and Syntax
description: Lexical rules, parser limits, expression forms, operator precedence, and unsupported syntax in the etl-transform M-subset parser and evaluator.
sidebar:
  label: Grammar and Syntax
---

The Power Query M-subset parser (`Engines/ETL/crates/etl-transform/src/m_lang.rs`) and evaluator (`Engines/ETL/crates/etl-transform/src/m_eval.rs`) implement a deterministic, bounded subset of Power Query M with byte-offset and 1-based line/column diagnostics (`SourceSpan`).

## Hard Safety Limits

| Limit | Value | Constant / Location | Error Behavior |
|---|---|---|---|
| Maximum M script size | `512 KiB` (`524_288` bytes) | `MAX_M_SCRIPT_BYTES` (`m_lang.rs:14`) | `TransformError::InvalidInput` before lexing |
| Maximum parser nesting depth | `48` | `MAX_M_DEPTH` (`m_lang.rs:15`) | `TransformError::InvalidInput` with `SourceSpan` |
| Maximum evaluator recursion depth | `128` | `MAX_EVAL_DEPTH` (`m_eval.rs:25`) | `TransformError::Execution` with `SourceSpan` |
| Maximum list range elements | `1_000_000` | `m_eval.rs:596` | `MValue::Error` (`Expression.Error`) |
| Pipeline DSL script size (separate parser) | `256 KiB` (`262_144` bytes) | `MAX_SCRIPT_BYTES` (`lang.rs:25`) | `TransformError::InvalidInput` |
| Pipeline DSL expression depth (separate parser) | `64` | `MAX_EXPR_DEPTH` (`lang.rs:26`) | `TransformError::InvalidInput` |

## Lexical Structure

### Comments and Whitespace

- Single-line comments: `// ...` until newline (`\n`).
- Block comments: `/* ... */` (non-nested). Unterminated block comments fail with `M syntax error at line:col: unterminated block comment`.

### Strings and Escaping

Strings are enclosed in double quotes `"..."`. Embedded double quotes are escaped by doubling (`""`), matching Power Query M:

```powerquery
"hello ""world"""
```

### Identifiers, Quoted Identifiers, and `@ident`

- Standard identifiers start with an alphabetic character or `_`, followed by alphanumeric characters or `_`.
- Dotted names such as `Table.SelectRows` or `Int64.Type` are combined in `parse_postfix` into a single `MExpr::Ident("Table.SelectRows")` node when the base is an `MExpr::Ident`.
- Quoted identifiers use `#"..."` (for example `#"Col Space"`) and support `""` quote escaping inside the quotes (`TokenKind::QuotedIdent`).
- The `@` prefix (`@ident` or `@#"name"`) is accepted in `parse_primary` (`m_lang.rs:1410-1417`) and strips `@`, emitting `MExpr::Ident(name)` to support recursive `let` / function references.
- A bare `_` identifier parses as `MExpr::ImplicitParam` (resolved against `"_"` in lexical scope).

### Literals

| Literal Form | AST Variant | Notes |
|---|---|---|
| `null` | `MLiteral::Null` | Evaluates to `MValue::Null` |
| `true`, `false` | `MLiteral::Logical(bool)` | Evaluates to `MValue::Logical` |
| `42` | `MLiteral::Int(i64)` | Falls back to `MLiteral::Decimal` if outside `i64` range |
| `12.34` | `MLiteral::Decimal(String)` | Exact decimal lexeme (no `e`/`E` exponent) |
| `1e5`, `2.5E-3` | `MLiteral::Number(f64)` | Scientific notation parses as IEEE 754 `f64` |
| `"text"` | `MLiteral::Text(String)` | UTF-8 string |
| `#date(y, m, d)` | `MLiteral::Date(i32, u8, u8)` | Arguments must be integer literals (`expect_int_lit`) |
| `#time(h, m, s)` | `MLiteral::Time(u8, u8, f64)` | `h < 24`, `m < 60`, `s < 60` |
| `#datetime(y, mo, d, h, mi, s)` | `MLiteral::DateTime(...)` | Naive UTC-epoch milliseconds |
| `#duration(d, h, m, s)` | `MLiteral::Duration(i64, i64, i64, f64)` | Stored in milliseconds |
| `#table(columns, rows)` | `MExpr::Invoke(Ident("#table"), [cols, rows])` | Rewritten to built-in `#table` call |

## Documents and Expressions

### `let ... in ...` Expressions

A `let` expression introduces ordered step bindings evaluated **lazily with memoization**:

```powerquery
let
    a = b + 1,
    unused = error "never evaluated",
    b = 10
in
    a
```

- Forward references are supported because all bindings are inserted into the child `MEnv` as `BindingState::Unevaluated` before evaluating `body`.
- Once resolved, a binding transitions to `BindingState::Evaluated` (memoized).
- Self-referential or mutually cyclic bindings transition through `BindingState::Evaluating` and return an M error (`Expression.Error: cyclic reference to '<name>'`).
- Duplicate binding names inside the same `let` block are rejected at parse time (`m_lang.rs:906-911`).

### `section` Documents

`parse_m_document` supports `section` documents (`MDocument::Section`):

```powerquery
section MySection;
MinThreshold = 15;
shared Scaled = let x = MinThreshold * 2 in x;
```

- `MContext::eval_script` (`m_eval.rs:294-309`) inserts all members lazily into a child `MEnv`, then evaluates every `shared` member (plus the final member if not already included) and returns an `MValue::Record`.
- `MContext::eval_step(script, step_name)` (`m_eval.rs:314-339`) evaluates any named member of a `section` or top-level `let` binding directly.

### Functions, Closures, and `each`

- Anonymous / parameterized functions: `(x, optional y as number) as number => x + (y ?? 0)`.
- Closures capture their defining `Rc<MEnv>` (`MFunction::Closure`), preserving lexical scoping even when shadowed in the caller.
- `optional` parameters default to `MValue::Null` when omitted. Passing fewer than the required parameters or more than the total parameters raises `Expression.Error`.
- Type annotations (`as number`, return `as text`) are parsed into `MParam.ty` and `MExpr::Function.return_type` as metadata; they are **not** coerced or checked at call time.
- `each <expr>` is syntactic sugar for `(_) => <expr>`. Standalone `[Field]` and `[[A], [B]]` parse with `MExpr::ImplicitParam` (`_`) as their target.

### Conditionals and Error Handling

- `if cond then a else b` requires `cond` to evaluate strictly to `MValue::Logical(true)` or `MValue::Logical(false)`. Any other value (including `null`) yields `Type.Error`. M errors in `cond` propagate directly.
- `try expr otherwise fallback` catches any `MValue::Error` produced by `expr` and evaluates `fallback`.
- `try expr` (without `otherwise`) returns a status record:
  - Success: `[HasError = false, Value = <result>]`
  - Error: `[HasError = true, Error = [Reason = <reason>, Message = <message>]]`
- `error expr` constructs an `MValue::Error` from a `Text` message (using `"Expression.Error"`) or from a `Record` containing `Reason` and `Message` fields (typically built with `Error.Record(reason, message)`).

### Lists, Ranges, Records, and Indexing

- Lists: `{1, 2, 3}`. Ranges: `{start..end}` where both bounds must evaluate to integers. If `end < start`, an empty list `{}` is returned; if `end - start > 1_000_000`, `Expression.Error` is raised.
- Records: `[a = 1, #"b c" = "x"]`. Duplicate field names in a literal are rejected at parse time (`m_lang.rs:1693-1698`).
- Field access: `record[Field]` (errors if missing) and `record[Field]?` (returns `null` if missing or target is `null`). On a `Table`, `table[Col]` returns the column values as a `List`.
- Record projection: `record[[A], [B]]` (or `record[[A], [B]]?` for optional fields).
- Item access: `list{idx}` (0-based) or `list{idx}?`; `table{idx}` (0-based row record) or `table{idx}?`.

## Operator Precedence (Lowest to Highest)

| Precedence | Operators | Associativity | Notes |
|---|---|---|---|
| 1 (lowest) | `??` | Left | Short-circuiting null-coalesce |
| 2 | `or` | Left | Short-circuiting tri-valued logical OR |
| 3 | `and` | Left | Short-circuiting tri-valued logical AND |
| 4 | `is`, `as`, `meta` | Left | Runtime type check/assertion (`meta` returns left operand unchanged) |
| 5 | `=`, `<>` | Left | Equality / inequality (never propagates `null` into `null`) |
| 6 | `<`, `<=`, `>`, `>=` | Left | Ordering comparison (propagates `null`) |
| 7 | `+`, `-`, `&` | Left | Addition, subtraction, concatenation (text, list, or record merge) |
| 8 | `*`, `/` | Left | Multiplication, division (`Int` exact if divisible, else `Number`) |
| 9 | Unary `+`, `-`, `not` | Prefix | `not` propagates `null` |
| 10 (highest) | `()`, `[]`, `{}`, `.` | Postfix | Function call, field/projection access, item access, dotted identifier |

## Explicitly Unimplemented Syntax and Features

The following standard Power Query M constructs are **not implemented** in `m_lang.rs` or `m_eval.rs`:

| Feature | Behavior in `etl-transform` | Source Reference |
|---|---|---|
| `try ... catch (...) => ...` | `catch` is not a keyword; fails to parse | `m_lang.rs:290-291`, `959-976` |
| Table row lookup by key `table{[Key = 1]}` | `MExpr::ItemAccess` on `MTable` requires an integer index (`as_i64()`) and returns `Expression.Error: invalid table item selector` for records | `m_eval.rs:782-802` |
| Table column projection `table[[A], [B]]` | `MExpr::Projection` only supports `MValue::Record` and returns `Type.Error: cannot project fields on Table` | `m_eval.rs:732-755` |
| `#datetimezone(...)` and `#binary(...)` | Rejected at parse time with `unsupported '#' literal` | `m_lang.rs:1551-1554` |
| `Web.Contents`, `File.Contents`, `Sql.Database` | Not declared in `BUILTINS`; data sources must be registered via `MContext::add_source` | `m_eval.rs:278-281`, `401-495` |
| Runtime metadata attachment (`x meta [y = 1]`) | Parses and evaluates both operands, then discards the metadata record and returns `x` | `m_eval.rs:1148` |
| Dynamic function type enforcement | Parameter and return `as <type>` annotations are stored on the AST only and not enforced at invocation | `m_eval.rs:656-660`, `1539-1559` |
