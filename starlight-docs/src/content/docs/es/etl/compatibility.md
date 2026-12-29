---
title: Matriz de compatibilidad Power Query M
description: Matriz de compatibilidad verificable para el evaluador de subconjunto M en etl-transform, detallando funciones soportadas, implementaciones parciales, divergencias conocidas y stubs.
sidebar:
  label: Matriz de compatibilidad
---

Esta matriz refleja la implementación verificada del analizador de subconjunto M (`Engines/ETL/crates/etl-transform/src/m_lang.rs`) y del evaluador (`Engines/ETL/crates/etl-transform/src/m_eval.rs`) en el commit `936787940edff00c7c1cc1fbdba7f7d058f3b62c`.

> **Inventario completo legible por máquina:** Consulte [`catalogs/m-functions.json`](/docs/bi/catalogs/m-functions.json) para ver las 93 funciones integradas declaradas con firmas de parámetros, restricciones y números de línea en el código fuente.

## Taxonomía de estados de soporte

| Estado | Significado |
|---|---|
| `SUPPORTED_LOCAL_ONLY` | Implementada y coincide con la semántica base de Power Query M localmente en `MContext` (sin conector remoto ni query folding). |
| `PARTIAL` | Implementada para los casos habituales, pero ignora argumentos opcionales (como `culture`, `comparer`, `missingField`, `columnType`, `roundingMode`) u omite sobrecargas avanzadas. |
| `KNOWN_DIVERGENCE` | Implementada con una diferencia de comportamiento observable respecto a Microsoft Power Query M. |
| `UNSUPPORTED` | Stub declarado o sintaxis no implementada; produce error de sintaxis o `Expression.Error: built-in '...' is not implemented yet`. |

## Resumen de cobertura de funciones integradas (93 declaradas)

| Familia | Total declaradas | Implementadas / Parciales | Stubs (`UNSUPPORTED`) | Divergencias conocidas |
|---|---|---|---|---|
| `Table` | 38 | 30 | 8 | 3 (`Table.FromRows`, `Table.Join`, `Table.NestedJoin`) |
| `List` | 13 | 13 | 0 | 0 |
| `Text` | 14 | 14 | 0 | 0 |
| `Number/Decimal/Int64` | 8 | 8 | 0 | 0 |
| `Date/DateTime` | 9 | 9 | 0 | 0 |
| `Record` | 6 | 6 | 0 | 1 (`Record.Field`) |
| `Splitter/Combiner/Replacer/Error` | 5 | 3 | 2 | 0 |
| **Total** | **93** | **83** | **10** | **4** |

## Divergencias conocidas respecto a Power Query M

| Elemento | Comportamiento en Power Query M | Comportamiento en `etl-transform` (`MContext`) | Referencia en código |
|---|---|---|---|
| `Table.FromRows` | La firma es `Table.FromRows(rows, optional columns)` (`rows` primero) | Comparte la rama de `#table` y espera `Table.FromRows(columns, rows)` (`columns` primero) | `m_eval.rs:1625-1638` |
| `Table.Join` | Soporta los 8 valores `JoinKind` (`LeftSemi`, `RightSemi`, `LeftAnti`, `RightAnti`, etc.) y falla ante colisiones de nombres sin prefijo | Maneja únicamente `Inner` (0), `Left` (1), `Right` (2), `Full` (3); `LeftAnti` (4), `RightAnti` (5), `LeftSemi` (6) y `RightSemi` (7) degradan silenciosamente a `Inner`; las columnas derechas en colisión reciben prefijo `right.` | `m_eval.rs:2074-2091, 2914-2922` |
| `Table.NestedJoin` | Agrega una columna de tipo `Table` anidada llamada `newColumnName` con las filas derechas coincidentes | Ignora `newColumnName` y aplana las columnas derechas de inmediato (prefijando colisiones con `right.`), con la misma degradación de 4 tipos que `Table.Join` | `m_eval.rs:2074-2091` |
| `Record.Field` | Un campo faltante genera un `Expression.Error` capturable (`try Record.Field([a=1], "b") otherwise 0` -> `0`) | Un campo faltante devuelve `Err(TransformError::InvalidInput(...))` en lugar de `MValue::Error`, saltando `try ... otherwise` | `m_eval.rs:2580-2593` |

### Notas semánticas adicionales (`PARTIAL`)

- **`Number.Round`**: Usa `f64::round()` de Rust (mitad alejándose de cero) en lugar del predeterminado `RoundingMode.ToEven` de Power Query, e ignora el tercer argumento `roundingMode` (`m_eval.rs:2280-2290`).
- **`Table.ReplaceValue`**: Acepta el cuarto argumento `replacer` (como `Replacer.ReplaceValue`) por compatibilidad de llamada, pero lo ignora y compara celdas con `mvalue_eq` (`m_eval.rs:2782-2806`).
- **`Text.Range`**: Acota limpiamente `offset` o `count` fuera de rango en lugar de lanzar `Expression.Error` (`m_eval.rs:2548-2563`).
- **`Table.Distinct` / `Table.Group` / `Table.Join`**: La comparación de claves convierte las celdas mediante `format_mvalue_text` en lugar de igualdad estructural M (`m_eval.rs:2025, 2750, 2931`).

## Stubs declarados no implementados (`10` funciones integradas)

Los siguientes 10 identificadores existen en `BUILTINS` (`m_eval.rs:401-495`) y resuelven a `MFunction::Builtin`, pero su invocación devuelve `MValue::Error` (`Expression.Error: built-in '<name>' is not implemented yet`):

1. `Table.TransformColumns` (`m_eval.rs:421`)
2. `Table.ReplaceErrorValues` (`m_eval.rs:423`)
3. `Table.SplitColumn` (`m_eval.rs:426`) — disponible en DAG IR como `TransformOp::SplitColumn`
4. `Table.CombineColumns` (`m_eval.rs:427`) — disponible en DAG IR como `TransformOp::CombineColumns`
5. `Table.ExpandTableColumn` (`m_eval.rs:432`)
6. `Table.ExpandListColumn` (`m_eval.rs:434`) — disponible en DAG IR como `TransformOp::ExpandListColumn`
7. `Table.Pivot` (`m_eval.rs:436`) — disponible en DAG IR como `TransformOp::Pivot`
8. `Table.Transpose` (`m_eval.rs:439`) — disponible en DAG IR como `TransformOp::Transpose`
9. `Replacer.ReplaceValue` (`m_eval.rs:492`) — utilizable solo como 4.º argumento ignorado en `Table.ReplaceValue`
10. `Replacer.ReplaceText` (`m_eval.rs:493`)

## Construcciones de lenguaje no implementadas (`UNSUPPORTED`)

- `try ... catch (...) => ...` (la sintaxis `catch` no se analiza)
- Selección de fila de tabla por clave `table{[Key = 1]}` (devuelve `Expression.Error: invalid table item selector`)
- Proyección de columnas en tabla `table[[A], [B]]` (devuelve `Type.Error: cannot project fields on Table`; usar `Table.SelectColumns`)
- Literales con almohadilla `#datetimezone(...)` y `#binary(...)`
- Funciones de conectores externos (`Web.Contents`, `File.Contents`, `Sql.Database`, `Csv.Document`, `Excel.Workbook`); las fuentes se inyectan mediante `MContext::add_source` o `TransformSession::register_source`
- Adjunto de metadatos en tiempo de ejecución (`meta` analiza y evalúa ambos operandos y devuelve el izquierdo sin cambios)
