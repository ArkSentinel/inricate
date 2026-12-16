---
title: Descripción general de ETL y Power Query M
description: Descripción general de la arquitectura del motor DAG IR/DataFusion etl-transform, el evaluador autónomo MContext y los límites de integración del producto.
sidebar:
  label: Descripción general
---

El subsistema ETL de Inricate / Decode BI reside en `Engines/ETL/crates/etl-transform` y `Engines/ETL/crates/etl-connectors`, con integración en producto mediante `Applications/Prisma/crates/bi-transform`, el binario autónomo `etl-cli` y el editor nativo de macOS `DataPrepSheet.swift`.

> **Límite de arquitectura:** `etl-transform` expone **dos motores de ejecución distintos** que no comparten un transpilador general de M a IR:
> 1. **Motor DAG de transformación (`TransformEngine` / `TransformSession`)**: Compila una Representación Intermedia tipada, versionada y serializable (`TransformGraph`, `QueryPipeline`, 37 variantes `TransformOp` en `ir.rs`) sobre Apache DataFusion y pases de lotes Apache Arrow.
> 2. **Evaluador autónomo de subconjunto M (`MContext`)**: Analiza (`m_lang.rs`) e interpreta (`m_eval.rs`) expresiones Power Query M y documentos `section` directamente en memoria sobre objetos `MTable` y `MValue` respaldados por Arrow.

## Arquitectura dual de motores

```mermaid
flowchart TD
    UI["UI Decode BI macOS (DataPrepSheet.swift: 6 de 37 ops)"] --> BIT["bi-transform (adaptador Decode BI + JoinExtensions)"]
    CLI["etl-cli (3 ops: FilterRows, SelectColumns, GroupAggregate)"] --> ET["TransformEngine (etl-transform/src/compiler.rs)"]
    DSL["DSL de pipelines (lang.rs: select, filter, derive, cast, sort, limit, group)"] --> IR["DAG IR versionado (TransformGraph / 37 TransformOp)"]
    BIT --> ET
    IR --> ET
    ET --> DF["Planes lógicos/físicos Apache DataFusion"]
    ET --> AP["Pases sobre RecordBatch Arrow (ops.rs / expr.rs)"]

    MS["Script / Section Power Query M (m_lang.rs)"] --> ME["Evaluador MContext (m_eval.rs: 93 integradas, 83 activas / 10 stubs)"]
    SRC["TransformSource / MTable"] --> ME
```

## Selección de la superficie adecuada

| Superficie | Modelo de entrada | Motor de ejecución | Operaciones expuestas | Referencia en código |
|---|---|---|---|---|
| `TransformEngine` / `TransformSession` | IR JSON `TransformGraph` o DSL `lang.rs` | Apache DataFusion + pases Arrow | Todas las 37 variantes `TransformOp` | `Engines/ETL/crates/etl-transform/src/compiler.rs` |
| `bi-transform` | `TransformGraph` + `JoinExtensions` | Delega a `etl-transform` + combinación escalonada `Semi`/`Anti`/`Fuzzy` | Todas las 37 variantes `TransformOp` + extensiones de unión Decode BI | `Applications/Prisma/crates/bi-transform/src/lib.rs` |
| `MContext` | Expresiones Power Query M y documentos `section` | Intérprete AST directo en Rust sobre `MTable`/`MValue` | 93 funciones integradas declaradas (83 implementadas/parciales, 10 stubs) | `Engines/ETL/crates/etl-transform/src/m_eval.rs` |
| `etl-cli` | Banderas CLI (`--filter`, `--project`, `--group-by`, `--agg`) | `TransformEngine` | 3 variantes `TransformOp` (`FilterRows`, `SelectColumns`, `GroupAggregate`) | `Engines/ETL/crates/etl-cli/src/main.rs` |
| `DataPrepSheet.swift` | Hoja nativa Data Prep en macOS | FFI `V2SessionClient` -> `bi-transform` | 6 variantes `TransformOp` (`SelectColumns`, `FilterRows`, `RenameColumn`, `CastColumn`, `GroupAggregate`, `Join`) | `Applications/Prisma/apps/macos/Sources/Prisma/Views/DataPrepSheet.swift` |

## Qué soporta el DSL textual de pipelines

Junto al analizador de subconjunto M (`m_lang.rs`), `etl-transform` ofrece un DSL textual acotado de pipelines (`Engines/ETL/crates/etl-transform/src/lang.rs`) que **sí** compila directamente a IR `TransformGraph` (`parse_pipeline_script` y `parse_graph_script`). Acepta sentencias `query`, `source`, `select`, `filter`, `derive`, `cast`, `sort`, `limit` y `group` dentro de un límite de 256 KiB por script y profundidad de expresión de 64.

Por el contrario, los scripts analizados por `m_lang::parse_m_document` y evaluados por `MContext::eval_script` o `MContext::eval_step` se ejecutan en el intérprete autónomo de M y **no** se traducen a planes DataFusion ni a solicitudes de plegado (`FoldableSource`).

## Catálogos legibles por máquina

- [Catálogo de funciones integradas M](/assets/data/m-functions.json): Inventario estructurado de las 93 funciones declaradas con firmas, estado, restricciones y referencias de línea en fuente.
- [Catálogo de operaciones ETL](/assets/data/etl-operations.json): Inventario estructurado de las 37 variantes `TransformOp`, capacidades transversales y exposición por consumidor.

## Mapa de documentación

| Página | Contenido |
|---|---|
| [Gramática y sintaxis M](./fundamentals/grammar-and-syntax/) | Límites de script, reglas léxicas, `let/in`, `section`, cierres, operadores y sintaxis explícitamente no implementada |
| [Tipos de datos y semántica de nulos](./fundamentals/data-types-and-nulls/) | Tipos en tiempo de ejecución `MValue`, `Decimal` exacto, mapeo Arrow/IR, lógica trivaluada y conversiones |
| [Referencia de operaciones de transformación](./operations/) | Las 37 variantes `TransformOp`, rutas DataFusion vs. Arrow y extensiones de unión en `bi-transform` |
| [Perfilado, linaje, query folding y límites](./operations/profiling-lineage-folding/) | Perfilado HLL/Welford, seguimiento `LineageEdge`, deriva de esquema, brecha de query folding, streaming y presupuestos |
| [Matriz de compatibilidad Power Query M](./compatibility/) | Estado de paridad, divergencias conocidas y stubs declarados |
