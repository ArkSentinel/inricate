---
title: Power Query M Compatibility Matrix
description: Verifiable compatibility matrix for the etl-transform M-subset evaluator, detailing supported functions, partial implementations, known divergences, and stubs.
sidebar:
  label: Compatibility Matrix
---

This matrix reflects the verified implementation of the M-subset parser (`Engines/ETL/crates/etl-transform/src/m_lang.rs`) and evaluator (`Engines/ETL/crates/etl-transform/src/m_eval.rs`) as of commit `936787940edff00c7c1cc1fbdba7f7d058f3b62c`.

> **Complete Machine-Readable Inventory:** See [`catalogs/m-functions.json`](/docs/bi/catalogs/m-functions.json) for all 93 declared built-ins with parameter signatures, restrictions, and source line numbers.

## Support Status Taxonomy

| Status | Meaning |
|---|---|
| `SUPPORTED_LOCAL_ONLY` | Implemented and matches core Power Query M semantics locally in `MContext` (no remote connector or query folding). |
| `PARTIAL` | Implemented for common cases, but ignores optional arguments (such as `culture`, `comparer`, `missingField`, `columnType`, `roundingMode`) or omits advanced overloads. |
| `KNOWN_DIVERGENCE` | Implemented with an observable behavioral difference from Microsoft Power Query M. |
| `UNSUPPORTED` | Declared stub or unimplemented syntax; raises a syntax error or `Expression.Error: built-in '...' is not implemented yet`. |

## Built-in Coverage Summary (93 Declared)

| Family | Total Declared | Implemented / Partial | Stubs (`UNSUPPORTED`) | Known Divergences |
|---|---|---|---|---|
| `Table` | 38 | 30 | 8 | 3 (`Table.FromRows`, `Table.Join`, `Table.NestedJoin`) |
| `List` | 13 | 13 | 0 | 0 |
| `Text` | 14 | 14 | 0 | 0 |
| `Number/Decimal/Int64` | 8 | 8 | 0 | 0 |
| `Date/DateTime` | 9 | 9 | 0 | 0 |
| `Record` | 6 | 6 | 0 | 1 (`Record.Field`) |
| `Splitter/Combiner/Replacer/Error` | 5 | 3 | 2 | 0 |
| **Total** | **93** | **83** | **10** | **4** |

## Known Divergences vs. Power Query M

| Item | Power Query M Behavior | `etl-transform` (`MContext`) Behavior | Source Reference |
|---|---|---|---|
| `Table.FromRows` | Signature is `Table.FromRows(rows, optional columns)` (`rows` first) | Shares the `#table` implementation arm and expects `Table.FromRows(columns, rows)` (`columns` first) | `m_eval.rs:1625-1638` |
| `Table.Join` | Supports all 8 `JoinKind` values (`LeftSemi`, `RightSemi`, `LeftAnti`, `RightAnti`, etc.) and errors on colliding column names without join prefixing | Handles only `Inner` (0), `Left` (1), `Right` (2), `Full` (3); `LeftAnti` (4), `RightAnti` (5), `LeftSemi` (6), and `RightSemi` (7) silently fall back to `Inner`; colliding right columns are prefixed with `right.` | `m_eval.rs:2074-2091, 2914-2922` |
| `Table.NestedJoin` | Appends a nested `Table` column named `newColumnName` containing matching right rows | Ignores `newColumnName` and flattens right columns immediately (prefixing collisions with `right.`), using the same 4-kind fallback as `Table.Join` | `m_eval.rs:2074-2091` |
| `Record.Field` | Missing field raises catchable `Expression.Error` (`try Record.Field([a=1], "b") otherwise 0` -> `0`) | Missing field returns `Err(TransformError::InvalidInput(...))` instead of `MValue::Error`, bypassing `try ... otherwise` | `m_eval.rs:2580-2593` |

### Additional Semantic Notes (`PARTIAL`)

- **`Number.Round`**: Uses Rust `f64::round()` (half away from zero) rather than Power Query's default `RoundingMode.ToEven` (banker's rounding), and ignores the 3rd `roundingMode` argument (`m_eval.rs:2280-2290`).
- **`Table.ReplaceValue`**: Accepts a 4th `replacer` argument (such as `Replacer.ReplaceValue`) for call-site compatibility, but ignores it and always compares cells with `mvalue_eq` (`m_eval.rs:2782-2806`).
- **`Text.Range`**: Clamps out-of-bounds `offset` or `count` cleanly instead of raising `Expression.Error` (`m_eval.rs:2548-2563`).
- **`Table.Distinct` / `Table.Group` / `Table.Join`**: Key matching converts cell values via `format_mvalue_text` rather than structured M structural equality (`m_eval.rs:2025, 2750, 2931`).

## Declared Unimplemented Stubs (`10` Built-ins)

The following 10 identifiers exist in `BUILTINS` (`m_eval.rs:401-495`) so they resolve to `MFunction::Builtin`, but invoking them returns `MValue::Error` (`Expression.Error: built-in '<name>' is not implemented yet`):

1. `Table.TransformColumns` (`m_eval.rs:421`)
2. `Table.ReplaceErrorValues` (`m_eval.rs:423`)
3. `Table.SplitColumn` (`m_eval.rs:426`) — available in IR DAG as `TransformOp::SplitColumn`
4. `Table.CombineColumns` (`m_eval.rs:427`) — available in IR DAG as `TransformOp::CombineColumns`
5. `Table.ExpandTableColumn` (`m_eval.rs:432`)
6. `Table.ExpandListColumn` (`m_eval.rs:434`) — available in IR DAG as `TransformOp::ExpandListColumn`
7. `Table.Pivot` (`m_eval.rs:436`) — available in IR DAG as `TransformOp::Pivot`
8. `Table.Transpose` (`m_eval.rs:439`) — available in IR DAG as `TransformOp::Transpose`
9. `Replacer.ReplaceValue` (`m_eval.rs:492`) — usable only as ignored 4th argument to `Table.ReplaceValue`
10. `Replacer.ReplaceText` (`m_eval.rs:493`)

## Unimplemented Language Constructs (`UNSUPPORTED`)

- `try ... catch (...) => ...` (`catch` syntax is not parsed)
- Key-record table row selection `table{[Key = 1]}` (returns `Expression.Error: invalid table item selector`)
- Table column projection `table[[A], [B]]` (returns `Type.Error: cannot project fields on Table`; use `Table.SelectColumns`)
- `#datetimezone(...)` and `#binary(...)` hash literals
- External connector functions (`Web.Contents`, `File.Contents`, `Sql.Database`, `Csv.Document`, `Excel.Workbook`); sources are injected via `MContext::add_source` or `TransformSession::register_source`
- Runtime metadata attachment (`meta` parses and evaluates both sides, then returns the left value unchanged)
