---
title: ETL and Power Query M Overview
description: Architecture overview of the etl-transform IR/DataFusion DAG engine, the standalone MContext M-subset evaluator, and product integration boundaries.
sidebar:
  label: Overview
---

The Inricate / Decode BI ETL subsystem lives in `Engines/ETL/crates/etl-transform` and `Engines/ETL/crates/etl-connectors`, with product integration through `Applications/Prisma/crates/bi-transform`, the standalone `etl-cli` binary, and the native macOS `DataPrepSheet.swift` editor.

> **Architecture Boundary:** `etl-transform` exposes **two distinct execution engines** that do not share a general M-to-IR transpiler:
> 1. **Transform DAG Engine (`TransformEngine` / `TransformSession`)**: Compiles a typed, versioned, serializable Intermediate Representation (`TransformGraph`, `QueryPipeline`, 37 `TransformOp` variants in `ir.rs`) onto Apache DataFusion and Apache Arrow batch passes.
> 2. **Standalone M-Subset Evaluator (`MContext`)**: Parses (`m_lang.rs`) and interprets (`m_eval.rs`) Power Query M expressions and `section` documents directly in memory over Arrow-backed `MTable` and `MValue` objects.

## Dual Engine Architecture

```mermaid
flowchart TD
    UI["Decode BI macOS UI (DataPrepSheet.swift: 6 of 37 ops)"] --> BIT["bi-transform (Decode BI adapter + JoinExtensions)"]
    CLI["etl-cli (3 ops: FilterRows, SelectColumns, GroupAggregate)"] --> ET["TransformEngine (etl-transform/src/compiler.rs)"]
    DSL["Pipeline DSL (lang.rs: select, filter, derive, cast, sort, limit, group)"] --> IR["Versioned IR DAG (TransformGraph / 37 TransformOp)"]
    BIT --> ET
    IR --> ET
    ET --> DF["Apache DataFusion Logical/Physical Plans"]
    ET --> AP["Arrow RecordBatch Passes (ops.rs / expr.rs)"]

    MS["Power Query M Script / Section (m_lang.rs)"] --> ME["MContext Evaluator (m_eval.rs: 93 built-ins, 83 active / 10 stubs)"]
    SRC["TransformSource / MTable"] --> ME
```

## Choosing the Right Surface

| Surface | Input Model | Execution Backend | Exposed Operations | Source Reference |
|---|---|---|---|---|
| `TransformEngine` / `TransformSession` | `TransformGraph` JSON IR or `lang.rs` Pipeline DSL | Apache DataFusion + Arrow batch passes | All 37 `TransformOp` variants | `Engines/ETL/crates/etl-transform/src/compiler.rs` |
| `bi-transform` | `TransformGraph` + `JoinExtensions` | Delegates to `etl-transform` + staged `Semi`/`Anti`/`Fuzzy` combine | All 37 `TransformOp` variants + Decode BI join extensions | `Applications/Prisma/crates/bi-transform/src/lib.rs` |
| `MContext` | Power Query M expressions and `section` documents | Direct Rust AST interpreter over `MTable`/`MValue` | 93 declared built-ins (83 implemented/partial, 10 stubs) | `Engines/ETL/crates/etl-transform/src/m_eval.rs` |
| `etl-cli` | CLI flags (`--filter`, `--project`, `--group-by`, `--agg`) | `TransformEngine` | 3 `TransformOp` variants (`FilterRows`, `SelectColumns`, `GroupAggregate`) | `Engines/ETL/crates/etl-cli/src/main.rs` |
| `DataPrepSheet.swift` | Native macOS Data Prep sheet | `V2SessionClient` FFI -> `bi-transform` | 6 `TransformOp` variants (`SelectColumns`, `FilterRows`, `RenameColumn`, `CastColumn`, `GroupAggregate`, `Join`) | `Applications/Prisma/apps/macos/Sources/Prisma/Views/DataPrepSheet.swift` |

## What the Standalone Pipeline DSL Supports

Alongside the M-subset parser (`m_lang.rs`), `etl-transform` provides a bounded textual Pipeline DSL (`Engines/ETL/crates/etl-transform/src/lang.rs`) that **does** compile directly to `TransformGraph` IR (`parse_pipeline_script` and `parse_graph_script`). It accepts `query`, `source`, `select`, `filter`, `derive`, `cast`, `sort`, `limit`, and `group` statements within a 256 KiB script limit and 64 expression-depth limit.

By contrast, scripts parsed by `m_lang::parse_m_document` and evaluated by `MContext::eval_script` or `MContext::eval_step` execute inside the standalone M interpreter and are **not** lowered into DataFusion SQL/DataFrame plans or `FoldableSource` pushdown requests.

## Machine-Readable Catalogs

- [M Built-in Functions Catalog](/assets/data/m-functions.json): Structured inventory of all 93 declared M built-ins with signatures, status, restrictions, and source line references.
- [ETL Operations Catalog](/assets/data/etl-operations.json): Structured inventory of all 37 `TransformOp` variants, cross-cutting capabilities, and consumer exposure.

## Documentation Map

| Page | Contents |
|---|---|
| [M Grammar and Syntax](./fundamentals/grammar-and-syntax/) | Script limits, lexical rules, `let/in`, `section`, closures, operators, and explicitly unimplemented M syntax |
| [Data Types and Null Semantics](./fundamentals/data-types-and-nulls/) | `MValue` runtime types, exact `Decimal`, Arrow/IR mapping, tri-valued logic, and conversions |
| [Transform Operations Reference](./operations/) | All 37 `TransformOp` variants, DataFusion vs. Arrow execution paths, and `bi-transform` join extensions |
| [Profiling, Lineage, Folding, and Limits](./operations/profiling-lineage-folding/) | HLL/Welford profiling, `LineageEdge` tracking, schema drift, query folding gap, streaming, and memory budgets |
| [Power Query M Compatibility Matrix](./compatibility/) | Parity status, known divergences, and declared stubs |
