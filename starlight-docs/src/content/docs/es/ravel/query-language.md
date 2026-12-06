---
title: Lenguaje de consultas DAX
description: Ejecución de consultas DAX de solo lectura en Ravel (DEFINE MEASURE/VAR/TABLE/COLUMN/FUNCTION, EVALUATE, ORDER BY, START AT), aislamiento por consulta, paginación, cancelación y JobLimits.
sidebar:
  label: Lenguaje de consultas
---

Ravel expone un frontend de consultas DAX de solo lectura sin mutación (`readonly_query_v1`, `ADR 0029`) mediante `ravel::parse_query` (`Engines/Ravel/src/query.rs`) y `Model::execute_query`, `Model::execute_query_job` y `Model::execute_query_pages` (`Engines/Ravel/src/model/query_eval.rs`).

Todos los métodos de ejecución de consultas toman `&self` prestado, lo que permite la ejecución concurrente sobre un `Arc<Model>` compartido sin modificar tablas, medidas ni metadatos del modelo.

## Estructura de consulta

```dax
DEFINE
    VAR TaxRate = 0.10
    MEASURE Sales[NetWithTax] = SUM(Sales[Amount]) * (1 + TaxRate)
    COLUMN Sales[LineTax] = Sales[Amount] * TaxRate
    TABLE HighValue = FILTER(Sales, Sales[Amount] > 100)
    FUNCTION ApplyDiscount = (amount: DOUBLE VAL, pct: DOUBLE VAL = 0.1) => amount * (1 - pct)

EVALUATE
    SUMMARIZECOLUMNS(
        Products[Category],
        "Total", [NetWithTax],
        "Discounted", SUMX(HighValue, ApplyDiscount(HighValue[Amount]))
    )
ORDER BY
    [Total] DESC,
    Products[Category] ASC
START AT
    1000
```

## `EVALUATE` y múltiples tablas de resultados

Una consulta debe contener al menos una sentencia `EVALUATE <table_expression>`. Múltiples sentencias `EVALUATE` en una misma consulta comparten el bloque `DEFINE` de la consulta y se ejecutan secuencialmente, devolviendo `QueryOutput { results: Vec<QueryResultSet> }`.

Cada `QueryResultSet` incluye su `index` de sentencia basado en cero y una `QueryTable` tipada:

- `columns: Vec<QueryColumn>` (`name`, `DataType` inferido y `format_string: Option<String>` uniforme).
- `rows: Vec<Vec<Value>>`.
- `cell_format_strings: Vec<Vec<Option<String>>>` (alineado por filas con `rows` para formatos dinámicos variables por fila según `ADR 0031`).
- `QueryTable::to_arrow_record_batch()` convierte el resultado directamente en un `RecordBatch` de Apache Arrow (preservando `Decimal128(19, 4)`, `Date32` / `Timestamp(Millisecond, None)` y metadatos de campo `"ravel.format_string"`).

## Declaraciones `DEFINE`

Las definiciones en `DEFINE` tienen alcance estrictamente limitado a la ejecución de la consulta actual y desaparecen al finalizar:

### `DEFINE MEASURE`

- Sintaxis: `DEFINE MEASURE Table[Name] = <expr>`, `'Table'[Name] = <expr>` o `[Name] = <expr>`.
- Se vincula mediante `measure_binding::enter_parsed` en el `EvalCtx` aislado de la consulta.
- Oculta medidas registradas del modelo con el mismo nombre (insensible a mayúsculas/minúsculas) durante esa consulta.
- `[Name]` sin calificar se resuelve de forma única; `Table[Name]` calificado se resuelve por tabla y nombre.

### `DEFINE VAR`

- Sintaxis: `DEFINE VAR <name> = <expr>`.
- Se evalúa una vez en el alcance de definición. Soporta tanto valores escalares como expresiones de tabla materializadas (preservando esquema y linaje).
- Un `DEFINE VAR` de valor tabla no puede reutilizar el nombre de una tabla existente del modelo (`InvalidName`).

### `DEFINE TABLE`

- Sintaxis: `DEFINE TABLE <name> = <table_expr>`.
- Materializa una tabla calculada local a la consulta una sola vez bajo el alcance de definición (cargada a `JobLimits::max_memory_bytes` cuando se ejecuta dentro de un `Job`).
- Rechaza colisiones con nombres de tablas del modelo o nombres duplicados de `DEFINE VAR`/`TABLE`.

### `DEFINE COLUMN` (`ADR 0032`)

- Sintaxis: `DEFINE COLUMN Table[Column] = <expr>`.
- Crea una superposición de columna virtual de solo lectura sobre una tabla física existente del modelo sin mutar `Model`.
- Soporta dependencias adelantadas y atrasadas entre definiciones `DEFINE COLUMN` de la misma tabla o tablas relacionadas, detecta ciclos directos y mutuos (`MeasureCycle`) y soporta `RELATED(...)`, `DEFINE VAR`, `MEASURE`, `TOPN`, `FILTER`, `SELECTCOLUMNS`, `ADDCOLUMNS`, `SUM` y `DISTINCT`.
- No puede colisionar (insensible a mayúsculas/minúsculas) con una columna física existente en la tabla destino.
- Bajo un `Job`, las entradas de caché de columna virtual reservan memoria y la liberan al completarse la consulta. Las entradas dependientes del contexto se limpian entre distintas sentencias `EVALUATE`.

### `DEFINE FUNCTION` (UDFs con alcance de consulta)

- Sintaxis: `DEFINE FUNCTION Name = ([param[: Type [VAL|EXPR]] [= default], ...]) => <body>`.
- Soporta hasta `256` parámetros, expresiones por defecto opcionales (evaluadas en el alcance léxico de definición), llamadas posicionales, ranuras de argumento omitidas (por ejemplo, `Add(1, , 5)`), llamadas anidadas y adelantadas, y nombres con espacio de nombres (`Math.Clamp`).
- **Tipos de parámetro y modos (`query.rs`, `call_dispatch.rs`, `tests/suite/query_conformance.rs`):**
  - `AnyVal` (por defecto), `Variant` / `SCALAR` / `SCALAR Variant` (preserva subtipos escalares), `Int64`, `Double`, `Boolean`, `String`, `DateTime`, `Decimal` / `Currency`, `Numeric`, `Table`, `AnyRef` (solo modo `EXPR`) y `EXPR`.
  - Se soportan tanto el modo `VAL` (evaluación temprana en el sitio de llamada) como `EXPR` (evaluación diferida en el contexto del cuerpo).
- **Restricciones:** No puede ocultar funciones DAX integradas (`BUILTIN_FUNCTION_NAMES`) ni palabras clave reservadas de consulta; no puede leer vinculaciones `VAR` locales del llamador; los grafos recursivos de llamadas UDF se rechazan como `MeasureCycle`.

## `ORDER BY` y `START AT`

- **`ORDER BY <expr> [ASC | DESC], ...`:** Evalúa expresiones de ordenación en el contexto de cada fila de salida (por defecto `ASC`), infiriendo un único `OrderDomain` comparable por clave (`ADR 0024` / intercalación ICU del modelo para texto) y preservando el orden relativo en empates.
- **`START AT <const>, ...`:**
  - Requiere una cláusula `ORDER BY` y no puede especificar más expresiones que `ORDER BY` (`query.rs:917-937`).
  - Acepta únicamente expresiones **constantes**: literales numéricos (incluyendo `+`/`-` unario), literales de cadena, `TRUE`/`FALSE`, `BLANK`/`BLANK()` y literales de fecha `dt"..."`. Variables, referencias a columnas, expresiones aritméticas, llamadas a funciones y marcadores `@parameter` de XMLA son rechazados.
  - Distingue `BLANK` de `0` y `""` (`START AT 0` omite `BLANK`; `START AT BLANK()` incluye `BLANK`).

## Aislamiento por consulta y concurrencia

Cada llamada `execute_query*` crea un `EvalCtx`, `EvalScope`, caché de columnas virtuales y tabla de visibilidad de funciones de consulta independientes. Múltiples hilos pueden invocar `execute_query`, `execute_query_job` o `execute_query_pages` concurrentemente sobre un único `Arc<Model>` sin contención de bloqueos sobre los metadatos del modelo ni fugas entre consultas.

## Ejecución paginada de consultas (`execute_query_pages`, `ADR 0033`)

Para conjuntos de resultados grandes o consumidores por flujo, `Model::execute_query_pages` (y `SecuredModel::execute_query_pages`) entrega filas en bloques acotados:

```rust
pub struct QueryPageOptions {
    pub page_size: usize,            // Debe ser > 0 (error Arity si es 0)
    pub max_result_rows: Option<usize>, // Tope acumulado de filas entre todos los EVALUATE
}

pub struct QueryResultPage {
    pub result_index: usize,         // Índice basado en cero de la sentencia EVALUATE
    pub row_offset: usize,           // Desplazamiento basado en cero tras ORDER BY y START AT
    pub is_final: bool,              // True en la página final de este resultado
    pub table: QueryTable,           // Esquema + filas del bloque + cell_format_strings alineados
}
```

- **Ordenación y `START AT`:** La semántica completa de `ORDER BY` y `START AT` se aplica antes de dividir en páginas; `row_offset` refleja el flujo posterior al ordenamiento y a `START AT`.
- **Resultados vacíos:** Un resultado `EVALUATE` vacío emite una única `QueryResultPage` de cero filas con `is_final: true` para que el consumidor observe el esquema de salida y los formatos estáticos de columna.
- **Tope acumulado de filas (`max_result_rows`):** Evaluado a través de todas las sentencias `EVALUATE` de la consulta. Superar el límite lanza `ModelErrorKind::ResourceLimit { limit: "query result rows" }` en lugar de truncar silenciosamente.
- **Flujo frente a materialización:** Los escaneos directos de tabla física sin `ORDER BY` transmiten páginas sin materializar toda la tabla de salida primero; un `ORDER BY` global y las expresiones de tabla complejas materializan marcos intermedios cargados contra `JobLimits::max_memory_bytes`.

## Cancelación cooperativa y `JobLimits` (`ADR 0008`, `ADR 0033`)

`execute_query_job` y `execute_query_pages` aceptan un `Job`:

- **Cancelación cooperativa (`Cancel`):** Comprobada antes de cada página, en límites de consulta/evaluación y dentro de cada `1,024` filas visitadas en escaneos, iteradores, `FILTER`, `TOPN`, `RANKX`, `CONCATENATEX` y agregados agrupados (o por página de `131,072` filas de DataFusion). La cancelación devuelve `Ok(JobOutcome::Cancelled(Cancellation { job, stage, rows }))` en lugar de `Err`.
- **`JobLimits`:**
  - `max_rows: Option<u64>`: Acota las filas de trabajo visitadas entre selección, iteradores y agregados (`ResourceLimit { limit: "job row budget" }`).
  - `max_duration: Option<Duration>`: Límite de tiempo de reloj (`ResourceLimit { limit: "job time budget" }`).
  - `max_memory_bytes: Option<u64>`: Contabilidad declarada de bytes retenidos por la consulta (`ResourceLimit { limit: "job memory budget" }`). Las reservas previas a la asignación protegen claves de `ORDER BY`, buffers de filas/claves de `TOPN`, claves de ordenación de `SUBSTITUTEWITHINDEX`, `FILTER`, cachés de `DEFINE COLUMN`, materializaciones de `DEFINE TABLE`/`VAR`, buffers de ventana y buffers de `QueryResultPage` entregadas antes de que se realicen las asignaciones.

## Construcciones de consulta parciales y no soportadas

| Construcción | Estado | Comportamiento / Restricción |
|---|---|---|
| `@parameter` XMLA en `EVALUATE` / `START AT` | No soportado | Rechazado en análisis sintáctico (`START AT values must be constants`) |
| `DEFINE COLUMN` sobre un destino `DEFINE TABLE` | No soportado | Solo las tablas físicas del modelo son destinos válidos de `DEFINE COLUMN` |
| `DEFINE COLUMN` como clave de relación | No soportado | Las columnas virtuales no establecen relaciones del modelo |
| `DETAILROWS(...)` | No soportado | Reservado en `BUILTIN_FUNCTION_NAMES`; falla validación/evaluación |
| `SAMPLE(...)` | No soportado | Listado solo en tabla interna de despacho; no implementado |
| Ejes de cálculo visual (`ROWS`, `COLUMNS`, `Reset`) | No soportado | Responsabilidad visual del host; rechazados como tabla o nombre desconocido |
