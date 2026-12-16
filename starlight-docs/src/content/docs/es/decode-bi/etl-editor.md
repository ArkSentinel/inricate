---
title: Editor ETL y Preparacion de Datos
description: Editor DataPrepSheet en macOS, las 6 variantes de TransformOp expuestas en UI frente a las 37 del IR, estado de TransformStep.enabled, vista previa acotada, perfilado, linaje y limites de query folding.
sidebar:
  label: Editor ETL y Prep. de Datos
---

El subsistema de preparacion de datos de Decode BI compila pipelines de transformacion tipados y serializables (`TransformGraph`) sobre Apache Arrow y Apache DataFusion (`bi-transform` sobre `etl-transform`). Los pipelines son deterministas, se almacenan en cache por hash de contenido/paso y se persisten en `transforms.json` junto con las instantaneas de origen en `sources/*.parquet`.

---

## 1. Arquitectura de `DataPrepSheet` (`apps/macos`)

El editor ETL de macOS (`apps/macos/Sources/Prisma/Views/DataPrepSheet.swift`) es una hoja modal de tres paneles respaldada por `V2SessionClient` (`DataPrepBridge.swift`), que delega toda inferencia de esquema, vista previa, deshacer/rehacer y aplicacion transaccional directamente a `AppSession` en Rust:

```text
+------------------------------------------------------------------------+
| Barra de Consulta: Selector | Nueva Consulta | Registrar CSV | Cargar  |
|                    Linaje y Folding | Deshacer | Rehacer               |
+----------------+----------------------------------+--------------------+
| Lista Consultas| Rejilla Vista Previa (<=200 filas)| Pasos Aplicados   |
| (Panel Izq.)   | + Metricas (compile/exec ms)     | (Reordenar / Edit /|
|                |----------------------------------|  Eliminar)         |
|                | ColumnProfilePane                |--------------------|
|                | (Estadisticas, HLL, Distribucion)| Constructor Pasos  |
+----------------+----------------------------------+--------------------+
| Etiqueta Estado                       [Vista Previa] [Cerrar] [Aplicar]|
+------------------------------------------------------------------------+
```

### Exposicion en UI frente al IR Subyacente (`DataPrepStepKind` vs. `TransformOp`)

> **Nota Importante de Alcance:** Aunque el IR subyacente de `bi-transform` / `etl-transform` define **37 variantes de `TransformOp`**, `DataPrepSheet.swift` (`DataPrepStepKind`, lineas 15–33) expone actualmente **6 operaciones de transformacion** en la interfaz del constructor de pasos en macOS:

| `DataPrepStepKind` (UI macOS) | `TransformOp` Subyacente | Parametros Expuestos en UI |
|---|---|---|
| `selectColumns` | `TransformOp::SelectColumns` | Lista de columnas separadas por coma |
| `filterRows` | `TransformOp::FilterRows` | Columna, operador (`FilterOperatorDTO`), valor literal |
| `renameColumn` | `TransformOp::RenameColumn` | Columna origen, nombre nuevo |
| `castColumn` | `TransformOp::CastColumn` | Columna, tipo destino (`CastTargetTypeDTO`), politica de error (`Fail` / `Null`) |
| `groupAggregate` | `TransformOp::GroupAggregate` | Claves de agrupacion, columna de valor, funcion (`AggFuncDTO`), columna de salida |
| `join` | `TransformOp::Join` / `TransformOp::FuzzyJoin` | Consulta derecha, claves izq./der., tipo de join, prefijo derecho, modo difuso opcional + umbral de similitud, diagnostico de claves duplicadas |

Ademas:

- **`TransformStep.enabled` aun no esta en la UI:** En Rust (`etl-transform/src/ir.rs:210`), `TransformStep` incluye `pub enabled: bool`, y los pasos deshabilitados se omiten limpiamente durante la inferencia de esquema y el query folding (`StepFoldingStatus::Disabled`). Sin embargo, `DataPrepSheet.swift` todavia no muestra un control para desactivar o reactivar pasos individuales sin eliminarlos.
- **IR completo de 37 operadores via CLI / JSON:** Las 37 variantes de `TransformOp` estan soportadas en `transforms.json` y pueden definirse mediante `prisma-cli transform` o llamadas programaticas a `AppSession` / `TransformGraph`.

---

## 2. Las 37 Variantes de `TransformOp` en `bi-transform` / `etl-transform`

| Categoria | Variantes `TransformOp` (`etl-transform/src/ir.rs`) |
|---|---|
| **Proyeccion y Metadatos** | `SelectColumns`, `DropColumns`, `RenameColumn`, `ReorderColumns`, `DuplicateColumn`, `RemoveEmptyColumns` |
| **Conversion de Tipos** | `CastColumn`, `CastColumnWithCulture` (etiqueta de cultura BCP-47, p. ej. `"de-DE"`, con politica `Fail`/`Null`) |
| **Filtrado y Ordenacion** | `FilterRows`, `SortRows` (desempate determinista por `__etl_row_seq`), `Distinct`, `LimitRows`, `SkipRows`, `KeepLastRows`, `SampleRows` (semilla opcional), `RemoveEmptyRows` |
| **Valores y Nulos** | `ReplaceValue`, `DropNulls`, `FillNulls` (`Literal`, `Down`, `Up`) |
| **Operaciones de Texto** | `SplitColumn` (`FromLeft`, `FirstOccurrence`), `CombineColumns`, `TextTransform` (`Trim`, `Upper`, `Lower`, `Length`, `Extract`, `ReplaceText`) |
| **Operaciones Temporales** | `DateExtract` (`Year`, `Quarter`, `Month`, `Day`, `Hour`), `DateAdd`, `ConvertTimezone` |
| **Columnas Derivadas y Estructura** | `AddDerivedColumn` (`DerivedExpr`: operaciones binarias aritmeticas/comparacion, `Coalesce`, `CaseWhen`, `Param`), `AddIndexColumn`, `PromoteHeaders`, `ExpandRecordColumn`, `ExpandListColumn`, `Transpose` |
| **Agregacion y Pivote** | `GroupAggregate` (`Sum`, `Count`, `CountDistinct`, `Min`, `Max`, `Avg`), `Pivot` (`pivot_values` estatico explicito), `Unpivot` |
| **Combinacion Multi-Consulta** | `Join` (`Inner`, `Left`, `Right`, `Full`, `LeftSemi`, `RightSemi`, `LeftAnti`, `RightAnti`), `FuzzyJoin` (Jaro-Winkler / Levenshtein normalizado, tope estricto de `1,000,000` pares candidatos y `256 MiB` de memoria de trabajo), `Append` (`ByName`, `StrictSchema`) |

---

## 3. Pasos Aplicados, Vista Previa Acotada y Aplicacion

### Gestion de Pasos Aplicados

En `DataPrepSheet`, al seleccionar una consulta se muestran sus pasos ordenados en la lista **Pasos aplicados**:

- **Anadir / Editar:** Configure un paso en el constructor y pulse **Anadir paso** (o seleccione un paso existente y pulse **Editar paso**).
- **Reordenar:** Use **Subir** y **Bajar** (`prisma_v2_transform_move_step`).
- **Eliminar:** Pulse **Eliminar paso** para quitar un paso.
- **Deshacer / Rehacer:** `DataPrepSheet` dispone de botones **Deshacer** y **Rehacer** enrutados a traves del historial de `AppSession`.
- **Cargar en el modelo:** La casilla **Cargar en el modelo** alterna `QueryPipeline.load_to_model`, permitiendo que consultas intermedias participen en joins sin contaminar el modelo semantico.

### Vista Previa Acotada (`preview_step`)

Al pulsar **Vista previa**, se compila y ejecuta el pipeline hasta el paso seleccionado con `TRANSFORM_BATCH_ROWS = 65,536` y se muestran como maximo `previewLimit = 200` filas en la rejilla. `PreviewResultDTO` informa:

- `columns` (nombre, `TransformType` inferido, `nullable`)
- `rows` y indicador `truncated`
- `has_blocking_operator` (si el prefijo incluye algun operador bloqueante o de ordenacion/agregacion global)
- `compile_ms`, `exec_ms`, `rows_out` y `cache_hit`

### Aplicacion Transaccional

Al pulsar **Aplicar**, se ejecuta `AppSession::apply_transforms`, materializando cada consulta con `load_to_model` en conjuntos Arrow, actualizando el modelo semantico atomicamente y publicando un nuevo epoch. Si algun paso falla, el documento, el epoch y la pila de deshacer permanecen intactos.

---

## 4. Perfilado de Columnas (`ColumnProfilePane`)

`DataPrepSheet` integra `ColumnProfilePane`, que llama a `profileColumn(tableId:column:)` con cancelacion cooperativa (`cancelColumnProfile()`):

- Calcula recuentos de nulos y no nulos, distribucion de valores, frecuencias principales, intervalos de histograma numerico y estimaciones de cardinalidad distinta mediante HyperLogLog (HLL, memoria fija de `32 KiB` de registros).
- Distingue perfiles con error o epoch obsoleto de tablas vacias en lugar de mostrar ceros silenciosos.

---

## 5. Inferencia Estatica de Esquema y Linaje de Columnas

Antes de procesar filas, `bi-transform` ejecuta `infer_graph_schemas` y `topological_order` sobre el DAG:

- **Propagacion estatica de esquema:** Cada paso calcula un `StepSchema` (`ColumnMeta`) de salida y valida la existencia de columnas, compatibilidad de tipos y tipos de claves de join.
- **Rechazo de ciclos:** Las referencias ciclicas entre consultas (`PipelineInput` / `Join` / `Append`) se rechazan antes de ejecutar.
- **Linaje de columnas (`LineageEdge`, `SchemaTrace`):** Rastrea como cada columna de salida deriva de columnas origen o expresiones derivadas, accesible desde el boton **Linaje y Folding** en `DataPrepSheet`.

---

## 6. Query Folding y Limites de Streaming

`etl-transform` clasifica cada operador e inspecciona los pasos iniciales frente a las capacidades de `FoldableSource` (`inspect_query_folding`, `FoldingDiagnostics`):

- **Estado de plegado por paso (`StepFoldingStatus`):**
  - `Folded`: Delegado al origen (cuando el origen soporta pushdown de proyeccion, filtro, limite, ordenacion o agregacion).
  - `Disabled`: El paso tiene `enabled = false` y se omitio.
  - `LocalOnly { reason }`: Se ejecuta localmente en DataFusion/Arrow (por ejemplo, si un operador anterior no es plegable o el origen es un archivo local sin pushdown).
- **Clasificacion de streaming por operador (`OperatorStreamingClass`):**
  - `Streaming`: `SelectColumns`, `DropColumns`, `RenameColumn`, `ReorderColumns`, `DuplicateColumn`, `CastColumn`, `CastColumnWithCulture`, `SplitColumn`, `CombineColumns`, `AddDerivedColumn`, `FilterRows`, `ReplaceValue`, `DropNulls`, `TextTransform`, `DateExtract`, `DateAdd`, `ConvertTimezone`, `ExpandRecordColumn`, `ExpandListColumn`, `RemoveEmptyRows`.
  - `PartiallyBlocking`: Prefijo o ventana acotada (`LimitRows`, `SkipRows`, `SampleRows`).
  - `Blocking`: Requiere materializacion completa o tabla hash (`Join`, `FuzzyJoin`, `Distinct`, `Transpose`, `KeepLastRows`, `FillNulls`, `RemoveEmptyColumns`, `PromoteHeaders`, `AddIndexColumn`, `Append`, `Unpivot`).
  - `SortDependent`: Ordenacion global (`SortRows`).
  - `GlobalAggregate`: Agrupacion global (`GroupAggregate`, `Pivot`).

> **Nota V1.0:** Los archivos locales CSV/XLSX/JSON no soportan pushdown SQL remoto (`LocalOnly`). El pushdown remoto (`QueryFolding` / `ExtendedQueryFolding`) solo aplica cuando se lee desde conectores SQL compatibles (`postgres`, `mysql`, `mariadb`, `sqlserver`).
