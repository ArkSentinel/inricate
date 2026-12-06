---
title: Perfilado, linaje, query folding y límites de recursos
description: Perfilado acotado de columnas, linaje estático de columnas, políticas de deriva de esquema, capacidades y brechas de query folding, streaming por lotes, cancelación y presupuestos de memoria.
sidebar:
  label: Perfilado, linaje y folding
---

Más allá de los operadores de filas y columnas, `etl-transform` y `etl-connectors` implementan garantías transversales para perfilado acotado, linaje determinista, control de deriva de esquema, plegado de consultas (query folding), ejecución en streaming, cancelación cooperativa y presupuestos de recursos.

## Perfilado acotado de columnas (`profile.rs`)

`profile_batches` (`Engines/ETL/crates/etl-transform/src/profile.rs`) calcula estadísticas de columna directamente sobre fragmentos `RecordBatch` de Arrow sin materializar vectores de filas en Rust:

| Métrica / Parámetro | Implementación / Valor por defecto | Referencia en código |
|---|---|---|
| `exact_row_bound` | `100_000` filas (pasada exacta hasta este límite) | `profile.rs:40` |
| `sample_rows` | `10_000` filas (muestreo determinista por paso por encima del límite) | `profile.rs:41` |
| `top_values` | `20` valores más frecuentes (empates ordenados lexicográficamente) | `profile.rs:17, 42` |
| `bins` | `32` intervalos de histograma numérico de igual ancho | `profile.rs:16, 43` |
| Cardinalidad distinta | HyperLogLog con `HLL_PRECISION = 14` (`16_384` registros, `HLL_ALPHA = 0.7213475204444817`) | `profile.rs:19-22, 75-132` |
| Media y desviación estándar poblacional | Algoritmo en línea de una pasada Welford (solo valores numéricos finitos) | `profile.rs:135-160` |
| `row_count` y `null_count` | Metadatos exactos de lotes y bitmap de nulos de Arrow incluso con `Sampling::Sampled` | `profile.rs:316-323` |
| Granularidad de cancelación | Comprobada por lote y cada `4_096` filas | `profile.rs:361-364` |
| Estimador de memoria | `estimated_profile_bytes(row_count, options)` | `profile.rs:163-175` |
| Indicador de folding | `ProfileFolding::NotApplicable` (lotes Arrow locales) | `profile.rs:250-253` |

## Linaje estático de columnas y caché de pasos (`schema.rs`)

Cada pipeline de consulta utiliza identificadores opacos validados (`QueryId`, `StepId`, `ColumnId`, `ParamId`; de 1 a 128 caracteres ASCII alfanuméricos, `-`, `_` o `.` en `ir.rs:18-74`).

- **`LineageEdge`** (`schema.rs:18-25`): Cada `ColumnMeta` registra `origin_query`, `origin_step` (`"source"` o el `StepId` productor) y `origin_columns: Vec<ColumnId>`.
- **`StepSchema` y `SchemaTrace`** (`schema.rs:51-143`): `infer_graph_schemas` ordena topológicamente el DAG (algoritmo de Kahn con desempate lexicográfico por `QueryId` y reconstrucción exacta de ciclos) y calcula estáticamente el `StepSchema` de salida y la bandera `has_blocking_operator` antes de la ejecución.
- **Caché de pasos direccionada por contenido (`query_hash`)** (`schema.rs:348-393`, `compiler.rs:537-587, 920-956`): Cada paso calcula un hash SHA-256 encadenado sobre el hash de época de la fuente, el JSON de parámetros del pipeline, el JSON serializado del paso y los `query_hash` aguas arriba. Las ejecuciones completas y vistas previas comparten un `StepCache` acotado por LRU indexado por `query_hash` (y `limit` en vistas previas).

## Deriva de esquema (`SchemaEvolutionPolicy`)

En `Engines/ETL/crates/etl-connectors/src/scan.rs:20-26`, los escaneos de fuentes declaran cómo se manejan los cambios de esquema entre páginas o actualizaciones:

- **`SchemaEvolutionPolicy::Strict`** (por defecto): Rechaza cualquier diferencia respecto al esquema descubierto para el escaneo.
- **`SchemaEvolutionPolicy::AddNullableAndWidenIntegers`**: Permite únicamente nuevas columnas anulables y ampliación entera sin pérdida.
- **Negociación de capacidades**: `ScanRequest::validate` (`scan.rs:157-183`) rechaza `AddNullableAndWidenIntegers` salvo que el conector declare `ScanCapabilities.schema_evolution = true`.

## Query folding y la brecha con conectores

Tanto `etl-transform` como `etl-connectors` definen abstracciones de pushdown, existiendo un límite arquitectónico explícito entre ambas:

### Query folding en el motor de transformación (`FoldableSource`)

En `Engines/ETL/crates/etl-transform/src/compiler.rs:68-459`:
- `QueryFolding` declara `projection`, `filter` y `limit`.
- `ExtendedQueryFolding` añade `sort` (`SortRows`) y `aggregate` (`GroupAggregate`).
- `inspect_query_folding` recorre los pasos iniciales habilitados hasta encontrar un paso no plegable, un filtro dependiente de parámetros (`predicate_uses_params`), una columna faltante o `LimitRows`, generando un `PushdownPlan` y el estado por paso `StepFoldingStatus` (`Folded`, `Disabled` o `LocalOnly { reason }`).

### Capacidades de conector (`ScanCapabilities`) y la brecha

En `Engines/ETL/crates/etl-connectors/src/scan.rs:7-16`:
- `ScanCapabilities` declara únicamente `projection`, `predicates`, `limit` y `schema_evolution`.
- **Brecha documentada**: `ScanCapabilities` **no tiene campos `sort` ni `aggregate`**, y `etl-connectors` no incluye en código de producción un adaptador genérico de `Connector` a `FoldableSource` (los adaptadores en `sql_live_folding.rs` y `power_query_exercises.rs` viven solo en suites de pruebas de integración). Los conectores que no implementan `FoldableSource` recurren a ejecución local en `TransformEngine` tras `open_batches` / `read_arrow`.

## Streaming, lotes, cancelación y límites de recursos

### Procesamiento por lotes y streaming bajo demanda

- **`TRANSFORM_BATCH_ROWS = 65_536`** (`compiler.rs:44`): Configura `SessionConfig::with_batch_size(65_536)` en DataFusion con `target_partitions(2)`.
- **`StreamingTableProvider` / `PullBatchStream`** (`streaming.rs:49-229`): Envuelve un `StreamingBatchSource` (`ArrowBatchReader` de `etl-connectors`), extrae un `RecordBatch` a la vez, añade `__etl_row_seq` monótono sobre la marcha y verifica `CancellationToken` en cada `poll_next`.
- **`OperatorStreamingClass`** (`compiler.rs:173-230`): Clasifica cada `TransformOp` como `Streaming` (23 ops), `PartiallyBlocking` (2 ops: `LimitRows`, `SkipRows`), `SortDependent` (1 op: `SortRows`), `GlobalAggregate` (2 ops: `GroupAggregate`, `Pivot`) o `Blocking` (9 ops: `Distinct`, `FillNulls`, `KeepLastRows`, `SampleRows`, `PromoteHeaders`, `RemoveEmptyColumns`, `Transpose`, `Join`, `FuzzyJoin`, `Append`).

### Cancelación cooperativa (`CancellationToken`)

`CancellationToken` (`domain.rs:187-211`) envuelve un `Arc<AtomicBool>`. Cuando se cancela:
- `TransformEngine` aborta antes de cada paso y en cada sondeo de `BatchStream::next()` / `collect_physical`, devolviendo `TransformError::Cancelled`.
- `MContext` invoca `check_cancel` en `eval_expr`, `resolve_name` e `invoke_function`, devolviendo `TransformError::Cancelled` (que no puede ser capturado por `try ... otherwise`).

### Presupuestos de memoria y volcado a disco

| Mecanismo | Ámbito | Valores por defecto / Reglas | Referencia en código |
|---|---|---|---|
| `CoordinatedMemoryPool` | Ejecución DataFusion + `AtomicU64` compartido | Exige `budget_bytes.max(1 MiB)`, registra `peak_bytes`, mapea OOM a `TransformError::ResourceLimit` | `resource.rs:18-130` |
| `build_runtime_env` | Volcado a disco DataFusion | Configura `DiskManagerBuilder` con `spill_dir` y `max_spill_bytes` opcionales | `resource.rs:134-154` |
| `EtlMemoryBudget` | Ingesta de `etl-connectors` | Por defecto: `max_bytes = 512 MiB`, `max_session_bytes = 1 GiB`, `max_rows = 1_000_000`, `max_columns = 1_024`, `max_cells = 8_000_000` | `etl-connectors/src/domain.rs:243-266` |
| `StepCache` | Caché de pasos/consultas en `TransformEngine` | Acotada por `cache_budget_bytes`; desalojo FIFO/LRU; omite entradas mayores que `max_bytes` | `compiler.rs:537-587` |
