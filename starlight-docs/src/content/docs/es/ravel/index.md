---
title: Motor DAX Ravel
description: Descripción general del motor de fórmulas y semántica DAX de implementación limpia Ravel, su arquitectura híbrida Arrow y DataFusion, y sus límites de compatibilidad.
sidebar:
  label: Descripción general
---

Ravel (`Engines/Ravel`) es una implementación independiente en Rust de sala limpia (*clean-room*) del lenguaje de fórmulas DAX, del modelo semántico tabular y del motor de ejecución de consultas. Se desarrolla a partir de especificaciones públicas del lenguaje y suites de pruebas de autoría independiente, con cero código fuente propietario, binarios ni dependencias en tiempo de ejecución de Microsoft.

> **Aviso de compatibilidad:** Ravel es una implementación de sala limpia. **Ravel no cuenta con certificación diferencial en vivo frente a Power BI Desktop ni SQL Server Analysis Services (SSAS) Tabular.** Las pruebas diferenciales externas sobre XMLA (`C-TST-02`) se encuentran bloqueadas externamente en macOS. Las áreas marcadas como verificadas en esta documentación reflejan verificación al **nivel documentado** frente a resultados publicados en Microsoft Learn / DAX Guide y suites locales de regresión, no certificación contra un motor Microsoft en ejecución.

## Frontera arquitectónica

Ravel separa la semántica del lenguaje de la aceleración física (`ADR 0001`, `ADR 0006`, `ADR 0016`):

```mermaid
flowchart TD
    Input["Fórmula / Consulta DAX (UTF-8)"] --> LexParse["Analizador léxico y sintáctico (invariante a la configuración regional)"]
    LexParse --> Validate["Enlazador semántico y validador (Model)"]
    Validate --> Reference["Evaluador de referencia por filas canónico (Table::rows)"]
    Validate --> VectorGuard{"¿Forma elegible para aceleración?"}
    VectorGuard -- "Sí (agregaciones simples/agrupadas soportadas)" --> ArrowCache["Apache Arrow 59 RecordBatch derivado"]
    ArrowCache --> DataFusion["Ejecución física Apache DataFusion 55"]
    DataFusion --> ParityResult["Salida con paridad exacta de Value"]
    VectorGuard -- "No (1:1, intercalación no predeterminada, medidas complejas)" --> Reference
    Reference --> ParityResult
```

### Almacenamiento canónico por filas frente a caché Arrow derivada

- **Almacenamiento canónico (`Table::rows`):** Ravel almacena las tablas en memoria Rust orientada a filas tipadas (celdas `Value` con un `DataType` inferido por columna). Conforme a `ADR 0016`, se evaluó Apache Arrow como almacenamiento canónico y se descartó para V1.0 con el fin de preservar la semántica determinista por fila, los límites de mutabilidad y la estabilidad de la API.
- **Aceleración con Arrow 59 y DataFusion 55 (`ADR 0003`):** Los buffers `RecordBatch` tipados de Arrow se derivan de forma perezosa desde el almacenamiento canónico por filas y se almacenan en caché por tabla (usando `Decimal128(38, 4)` para decimales de punto fijo). Los puntos de entrada explícitos de DataFusion (`sum_datafusion`, `average_datafusion`, `median_datafusion`, `varp_datafusion`, `vars_datafusion`, `stdevp_datafusion`, `stdevs_datafusion`, `percentile_inc_datafusion`, `percentile_exc_datafusion`, `evaluate_grouped_datafusion` y `evaluate_grouped_datafusion_job`) aceleran agregaciones directas soportadas sobre una tabla de hechos y búsquedas de un salto.
- **Respaldo determinista:** Cuando una consulta involucra relaciones uno a uno (`1:1`), intercalaciones de texto ICU distintas de la predeterminada en claves de agrupación, agrupaciones de tabla de hechos con miembro desconocido, percentiles `k` no literales o expresiones de medida complejas, la ejecución retrocede de forma determinista al evaluador canónico por filas (`tests/suite/datafusion_parity.rs`, `tests/suite/datafusion_grouped_routes.rs`).

## Capacidades principales

| Subsistema | Capacidades clave | ADRs principales |
|---|---|---|
| **Lenguaje de expresiones** | Analizador léxico/sintáctico con comentarios `//`, `--`, `/* */`, `VAR...RETURN`, `IN` (escalar/tupla/tabla), constructores `{...}`/`ROW`/`DATATABLE`, literales de fecha `dt"..."` | ADR 0011, ADR 0015, ADR 0024 |
| **Sistema de tipos** | `Number(f64)`, `String(String)`, `Boolean(bool)`, `DateTime(f64)`, `Decimal(i64)` (escala 4), `Blank`; sin tipo de columna variante | ADR 0011, ADR 0021, ADR 0026 |
| **Contexto de evaluación** | Contexto de fila, contexto de filtro, transición de contexto, `ManyToOne` (`Single`/`Both`), `ManyToMany`, `OneToOne`, pila de sombra de 3 niveles para `ALLSELECTED`, `SelfValue` en `SUMMARIZECOLUMNS` | ADR 0013, ADR 0020, ADR 0023, ADR 0027, ADR 0028 |
| **Lenguaje de consultas** | `DEFINE` de solo lectura (`MEASURE`, `VAR`, `TABLE`, `COLUMN`, `FUNCTION`), múltiples conjuntos `EVALUATE`, `ORDER BY`, `START AT`, `QueryTable::to_arrow_record_batch()`, `execute_query_pages` | ADR 0029, ADR 0032, ADR 0033 |
| **Modelado empresarial** | Grupos de cálculo (`SELECTEDMEASURE*`), cadenas de formato dinámico, seguridad de nivel de fila por llamada (`SecuredModel`), vistas de metadatos `INFO.*` | ADR 0030, ADR 0031, ADR 0034 |
| **Gobernanza de ejecución** | `Job` / `JobLimits` opcionales (`max_rows`, `max_duration`, `max_memory_bytes`), `Cancel` cooperativo, extensiones IA exclusivas del host (`Extensions`) | ADR 0008, ADR 0009 |
| **Persistencia e intercambio** | Proyectos `.rvpm` versionados (v1..v21), conjuntos de datos `.rvds` (v1..v4), publicación atómica (`fsync` + hard link), CSV, Parquet (límites de 256 MiB / 1M filas) | ADR 0006, ADR 0010, ADR 0017 |

## API pública y contrato previo a 1.0

La superficie de la crate en Rust está documentada en `Engines/Ravel/docs/API.md` (260 elementos públicos alcanzables). Los métodos de evaluación toman `&self`, permitiendo que una única instancia `Arc<Model>` atienda consultas concurrentes entre hilos con estado `EvalCtx` aislado por consulta.

## Mapa de documentación

- [Gramática y sintaxis](./fundamentals/grammar-and-syntax/): Gramática formal, reglas léxicas, comentarios, identificadores, literales, operadores, precedencia y alcance de `VAR...RETURN`.
- [Tipos de datos y BLANK](./fundamentals/data-types-and-blank/): Tipos de valor de Ravel, decimales de escala 4, números serie de fecha, semántica de `BLANK`, conversiones de tipos, `=` frente a `==` y clases de error.
- [Modelo de evaluación](./evaluation-model/): Contexto de fila, contexto de filtro, transición de contexto, relaciones, linaje de tablas virtuales, pila de sombra `ALLSELECTED`, grupos de cálculo y RLS.
- [Lenguaje de consultas](./query-language/): `EVALUATE`, sentencias `DEFINE`, `ORDER BY`, `START AT`, ejecución paginada, cancelación y `JobLimits`.
- [Compatibilidad y divergencias](./compatibility/): Conjunto umbral de Prisma V1.0, matriz de estado de compatibilidad, divergencias intencionales por ADR, extensiones de Ravel y construcciones no implementadas.
