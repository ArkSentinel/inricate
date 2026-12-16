---
title: Referencia de operaciones de transformación
description: Inventario completo de las 37 variantes TransformOp del IR, ejecución DataFusion vs. pases Arrow, clases de streaming, exposición en CLI/UI y extensiones de unión de bi-transform.
sidebar:
  label: Operaciones
---

El IR de `etl-transform` (`Engines/ETL/crates/etl-transform/src/ir.rs:454-710`) define **37 variantes tipadas `TransformOp`** (`CURRENT_IR_VERSION = 1`). Todas las operaciones referencian columnas mediante un `ColumnId` estable en lugar de nombres de visualización mutables, por lo que renombrar una columna nunca rompe referencias de pasos posteriores.

## Motores de ejecución: DataFusion vs. pases sobre lotes Arrow

Durante `TransformEngine::execute_pipeline_internal` (`compiler.rs:1002-1258`), cada paso se despacha a uno de dos motores de ejecución:

1. **Pase `DataFrame` de DataFusion (`apply_df_step`)**: Expresiones lógicas, filtros, proyecciones, agregaciones, uniones, anexos, dinamización y anulación de dinamización se compilan a un plan lógico/físico de DataFusion con una columna interna monótona `__etl_row_seq` (`UInt64`) para desempate determinista.
2. **Pase sobre `RecordBatch` de Arrow (`ops.rs` / `expr.rs`)**: Las operaciones que requieren diagnósticos de error por desplazamiento de fila, estado direccional entre filas, expansión estructural de listas/registros, conversión cultural o esquema dinámico recopilan el `DataFrame` actual, ejecutan sobre lotes Arrow y re-registran la salida en el `SessionContext` de DataFusion.

> **Regla de respaldo en streaming:** En `stream_pipeline_internal` (`compiler.rs:2012-2055`), si un pipeline habilitado contiene cualquier operación de pase por lotes Arrow, `TransformEngine` ejecuta el pipeline mediante materialización acotada y envuelve los lotes resultantes en `BatchStream`.

## Las 37 variantes `TransformOp` por categoría

### 1. Selección y proyección de columnas (5)

| Variante | Motor | Clase de streaming | `etl-cli` | `DataPrepSheet.swift` | Notas |
|---|---|---|---|---|---|
| `SelectColumns` | DataFusion | `Streaming` | Sí (`--project`) | Sí | Operación plegable de prefijo |
| `DropColumns` | DataFusion | `Streaming` | No | No | También usada como marcador `drop_step` por el planificador `Semi`/`Anti` de `bi-transform` |
| `RenameColumn` | DataFusion | `Streaming` | No | Sí | Preserva `ColumnId` |
| `ReorderColumns` | DataFusion | `Streaming` | No | No | Debe listar exactamente todas las columnas activas |
| `DuplicateColumn` | DataFusion | `Streaming` | No | No | Copia la columna Arrow bajo un nuevo `ColumnId` |

### 2. Conversión de tipos (2)

| Variante | Motor | Clase de streaming | `etl-cli` | `DataPrepSheet.swift` | Notas |
|---|---|---|---|---|---|
| `CastColumn` | Híbrido (`Null` -> DataFusion `TryCast`; `Fail` -> pase Arrow) | `Streaming` | No | Sí | `Fail` informa `row_offset` base 1 exacto y `column` en `TransformError::StepFailed` |
| `CastColumnWithCulture` | Pase Arrow | `Streaming` | No | No | Analiza decimales y fechas usando una etiqueta cultural BCP-47 opcional (`de-DE`, `es-CL`, `en-US`, etc.) |

### 3. Texto y columnas derivadas (4)

| Variante | Motor | Clase de streaming | `etl-cli` | `DataPrepSheet.swift` | Notas |
|---|---|---|---|---|---|
| `SplitColumn` | Pase Arrow | `Streaming` | No | No | `SplitMode::FromLeft` o `SplitMode::FirstOccurrence` |
| `CombineColumns` | DataFusion (`concat_ws`) | `Streaming` | No | No | Une columnas como `Utf8` con separador |
| `AddDerivedColumn` | DataFusion | `Streaming` | No | No | Evalúa `DerivedExpr` (`Column`, `Literal`, `Param`, `Binary`, `Coalesce`, `CaseWhen`) |
| `TextTransform` | DataFusion | `Streaming` | No | No | `TextOp`: `Trim`, `Upper`, `Lower`, `Length` (`Int32`), `Extract` (base 1), `ReplaceText` |

### 4. Filtrado, ordenamiento y conformado de filas (8)

| Variante | Motor | Clase de streaming | `etl-cli` | `DataPrepSheet.swift` | Notas |
|---|---|---|---|---|---|
| `FilterRows` | DataFusion | `Streaming` | Sí (`--filter`) | Sí | Operación plegable de prefijo (salvo si el predicado usa `ParamId`); soporta 13 variantes `FilterPredicate` |
| `SortRows` | DataFusion | `SortDependent` | No | No | Plegable (`ExtendedQueryFolding.sort`); desempate por `__etl_row_seq` |
| `Distinct` | DataFusion (`distinct_on`) | `Blocking` | No | No | Preserva la primera aparición mediante `__etl_row_seq` |
| `LimitRows` | DataFusion | `PartiallyBlocking` | No | No | Operación plegable de prefijo; detiene el plegado posterior |
| `SkipRows` | Pase Arrow | `PartiallyBlocking` | No | No | Descarta las primeras `count` filas |
| `KeepLastRows` | Pase Arrow | `Blocking` | No | No | Conserva las últimas `count` filas |
| `SampleRows` | Pase Arrow | `Blocking` | No | No | Muestra determinista Fisher-Yates LCG con `seed` opcional |
| `AddIndexColumn` | Pase Arrow | `Streaming` | No | No | Columna `Int64` monótona `(start, start + step, ...)` con control de desbordamiento |

### 5. Nulos y limpieza de valores (5)

| Variante | Motor | Clase de streaming | `etl-cli` | `DataPrepSheet.swift` | Notas |
|---|---|---|---|---|---|
| `ReplaceValue` | DataFusion (`Expr::Case`) | `Streaming` | No | No | Reemplazo por igualdad escalar exacta |
| `DropNulls` | DataFusion | `Streaming` | No | No | Elimina filas donde cualquier columna objetivo sea `NULL` |
| `FillNulls` | Híbrido (`Literal` -> DataFusion `coalesce`; `Down`/`Up` -> pase Arrow) | `Blocking` | No | No | Clasificada como `Blocking` en `compiler.rs:220` |
| `RemoveEmptyRows` | Pase Arrow | `Streaming` | No | No | Elimina filas donde todas las columnas de usuario son `NULL` o texto `Utf8` solo con espacios |
| `RemoveEmptyColumns` | Pase Arrow | `Blocking` | No | No | Elimina columnas donde todas las celdas son `NULL` |

### 6. Operaciones temporales (3)

| Variante | Motor | Clase de streaming | `etl-cli` | `DataPrepSheet.swift` | Notas |
|---|---|---|---|---|---|
| `DateExtract` | DataFusion (`date_part`) | `Streaming` | No | No | `DatePart`: `Year`, `Quarter`, `Month`, `Day`, `Hour` -> `Int32` |
| `DateAdd` | DataFusion (`IntervalMonthDayNano`) | `Streaming` | No | No | Desplazamiento entero `i64` con signo según unidad `DatePart` |
| `ConvertTimezone` | DataFusion (`Expr::Cast`) | `Streaming` | No | No | Convierte a `Timestamp(Millisecond, target_tz)` |

### 7. Agregación y reestructuración (5)

| Variante | Motor | Clase de streaming | `etl-cli` | `DataPrepSheet.swift` | Notas |
|---|---|---|---|---|---|
| `GroupAggregate` | DataFusion | `GlobalAggregate` | Sí (`--group-by`/`--agg`) | Sí | Plegable (`ExtendedQueryFolding.aggregate`); `Sum`, `Count`, `CountDistinct`, `Min`, `Max`, `Avg` |
| `Pivot` | DataFusion | `GlobalAggregate` | No | No | La lista estática `pivot_values` determina las columnas de salida en inferencia de esquema |
| `Unpivot` | DataFusion (`union` + sort) | `Streaming` | No | No | Convierte `value_cols` en filas `(name_col, value_col)` |
| `PromoteHeaders` | Pase Arrow | `Blocking` | No | No | Omite `skip_rows` filas de metadatos y promueve la siguiente fila; `headers` estáticos opcionales para inferencia |
| `Transpose` | Pase Arrow | `Blocking` | No | No | Emite columnas `Utf8` llamadas `Column1..ColumnN` |

### 8. Expansión semiestructurada (2)

| Variante | Motor | Clase de streaming | `etl-cli` | `DataPrepSheet.swift` | Notas |
|---|---|---|---|---|---|
| `ExpandRecordColumn` | Pase Arrow | `Streaming` | No | No | Expande campos `Struct` de Arrow en su posición original |
| `ExpandListColumn` | Pase Arrow | `Streaming` | No | No | Explota listas Arrow en filas (emite una fila `NULL` para listas vacías o nulas) |

### 9. Combinación relacional y anexado (3)

| Variante | Motor | Clase de streaming | `etl-cli` | `DataPrepSheet.swift` | Notas |
|---|---|---|---|---|---|
| `Join` | DataFusion (o escalonada en `bi-transform`) | `Blocking` | No | Sí | 8 variantes `JoinKind` (`Inner`, `Left`, `Right`, `Full`, `LeftSemi`, `RightSemi`, `LeftAnti`, `RightAnti`) |
| `FuzzyJoin` | Pase Arrow | `Blocking` | No | No | Similitud Jaro-Winkler (`0.0..=1.0`); `DataPrepSheet.swift` usa `JoinExtension::fuzzy` de `bi-transform` |
| `Append` | DataFusion (`union` / `union_by_name`) | `Blocking` | No | No | `AppendMode::ByName` o `AppendMode::StrictSchema` |

## Resumen de exposición por consumidor

- **`bi-transform`** (`Applications/Prisma/crates/bi-transform/src/ir.rs`): Reexporta `etl_transform::ir::*`, exponiendo las **37 de 37** variantes `TransformOp`.
- **`etl-cli`** (`Engines/ETL/crates/etl-cli/src/main.rs`): Expone **3 de 37** variantes mediante `--filter` (`FilterRows`), `--project` (`SelectColumns`) y `--group-by` / `--agg` (`GroupAggregate`).
- **UI macOS de Decode BI** (`Applications/Prisma/apps/macos/Sources/Prisma/Views/DataPrepSheet.swift:15-33`): Expone **6 de 37** variantes mediante `DataPrepStepKind` (`selectColumns`, `filterRows`, `renameColumn`, `castColumn`, `groupAggregate`, `join`).

## Uniones extendidas de `bi-transform` (`Semi`, `Anti` y `Fuzzy`)

Aunque `etl-transform` soporta `LeftSemi`, `RightSemi`, `LeftAnti`, `RightAnti` y `FuzzyJoin` en su IR, `bi-transform` añade una estructura lateral de metadatos (`JoinExtensions`, `Applications/Prisma/crates/bi-transform/src/joins.rs` y `planner.rs`) junto al `TransformGraph` persistido para que los documentos guardados de Decode BI conserven compatibilidad hacia atrás con lectores antiguos:

```mermaid
flowchart LR
    G["TransformGraph (paso Join Inner o Left) + JoinExtensions"] --> P["planner.rs: TransformEngine::plan()"]
    P -->|"ExtendedJoinKind::Semi / Anti"| C1["combine.rs: existence_select()"]
    P -->|"ExtendedJoinKind::Fuzzy"| C2["combine.rs: fuzzy_select() (fold_key + jaro_winkler)"]
    C1 --> S["TransformSource escalonado + JoinDiagnostics (DuplicateKeyReport)"]
    C2 --> S
    S --> DF["Los pasos restantes del DAG se ejecutan en DataFusion"]
```

Garantías clave de las uniones extendidas de `bi-transform` (`joins.rs:20-38`, `planner.rs:21-36`, `combine.rs:1-106`):
- **Uniones de existencia (`Semi` / `Anti`)**: Se redactan sobre una unión base `Inner` o `Left` (con un `drop_step` opcional de `DropColumns` retirado durante la planificación) y se evalúan una vez sobre ambos lados materializados.
- **Uniones difusas (`FuzzyJoinSpec`)**: Registran `algorithm = "jaro_winkler"`, `version = 1` (`FUZZY_ALGORITHM_VERSION`) y `threshold` en `[0.0, 1.0]`. Las claves se normalizan mediante NFC Unicode (`icu_normalizer::ComposingNormalizerBorrowed::new_nfc`) seguido de `char::to_lowercase` independiente de configuración regional (`fold_key`), y se puntúan con Jaro-Winkler (`p = 0.1`, prefijo máximo `4`). Protegidas por `MAX_CANDIDATE_PAIRS = 1_000_000` y `MAX_COMBINE_BYTES = 256 MiB`.
- **Evidencia de claves duplicadas (`DuplicateKeyReport`)**: Informa `left_duplicate_keys`, `right_duplicate_keys`, `left_extra_rows`, `right_extra_rows`, `left_null_keys`, `right_null_keys` y `multiplies_rows` en `DataPrepSheet.swift` antes de que una multiplicación silenciosa de filas sorprenda al autor.
