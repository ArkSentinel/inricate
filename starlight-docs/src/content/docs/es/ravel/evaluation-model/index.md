---
title: Modelo de evaluación
description: Contexto de fila, contexto de filtro, transición de contexto, propagación de relaciones, linaje de tablas virtuales, pila de sombra ALLSELECTED, grupos de cálculo y RLS en Ravel.
sidebar:
  label: Modelo de evaluación
---

Ravel evalúa las fórmulas DAX dentro de un `EvalScope` inmutable que contiene cinco componentes aislados (`Engines/Ravel/src/model/binder.rs`, `filter_context.rs`, `calculate/`):

1. **Máscaras de bits de filas seleccionadas (`selected`):** Selección booleana de filas por tabla resultante de la propagación de filtros activos.
2. **Filtros activos (`filters`):** Segmentadores del informe, predicados de `CALCULATE`, modificadores `CROSSFILTER`/`USERELATIONSHIP` y filtros de fila provenientes de la transición de contexto.
3. **Pila de contexto de sombra (`shadow`):** La pila de 3 niveles que respalda a `ALLSELECTED` (`ADR 0027`).
4. **Pila de contexto de fila (`row_context`):** Pila ordenada de entradas `RowFrame` insertadas por iteradores, columnas calculadas o `DEFINE COLUMN`.
5. **Máscaras de seguridad (`SecuredModel`):** Máscaras independientes de seguridad de nivel de fila (`ADR 0034`) que sobreviven a todos los modificadores de filtro DAX.

```mermaid
flowchart LR
    HostFilters["Filtros del host / Segmentadores"] --> Select["Model::select (Propagación y comprobación de ambigüedad)"]
    CalcMods["Modificadores CALCULATE / CALCULATETABLE"] --> Select
    RowCtx["Contexto de fila (Iteradores)"] -- "Transición de contexto ([Measure] / CALCULATE)" --> CalcMods
    Shadow["Pila de sombra (L1 / L2 / L3)"] -. "Restauración ALLSELECTED" .-> CalcMods
    RLS["Máscaras de seguridad RLS (SecuredModel)"] ==> FinalMask["Selección efectiva de filas físicas"]
    Select --> FinalMask
```

## Contexto de fila

Un **contexto de fila** representa una fila actual de una tabla o de una expresión de tabla proyectada. Ravel crea contextos de fila en:

- **Iteradores de fila:** `SUMX`, `AVERAGEX`, `MINX`, `MAXX`, `COUNTX`, `COUNTAX`, `PRODUCTX`, `MEDIANX`, `VARX.P`, `VARX.S`, `STDEVX.P`, `STDEVX.S`, `GEOMEANX`, `HARMEANX`, `CONCATENATEX`, `RANKX`, `XNPV`, `XIRR`, `NPV`, `IRR`.
- **Iteradores y proyectores de tabla:** `FILTER`, `ADDCOLUMNS`, `SELECTCOLUMNS`, `GENERATE`, `GENERATEALL`, `TOPN`, `GROUPBY` (`CURRENTGROUP`) y funciones de ventana (`ROWNUMBER`, `RANK`, `INDEX`, `OFFSET`, `WINDOW`).
- **Columnas calculadas:** `Model::add_calculated_column`, `Model::add_calculated_columns` y `DEFINE COLUMN` de alcance de consulta.

### Acceso a valores en contexto de fila

- **`Table[Column]` / `[Column]`:** Lee la columna desde el `RowFrame` activo más interno que expone esa tabla o linaje proyectado. Si la misma tabla se itera dos veces en iteradores anidados, el marco interno oculta al marco externo.
- **`EARLIER(column[, level])` / `EARLIEST(column)`:** Recorre hacia afuera los marcos `row_context` que realmente exponen `column` (los marcos sobre tablas no relacionadas no incrementan `level`). Los niveles enteros no positivos lanzan `Domain`; los niveles inalcanzables lanzan `RowContext`.
- **`RELATED(Lookup[Column])`:** Recorre una relación regular activa (`ManyToOne` o `OneToOne`) desde el contexto de fila actual, omitiendo el contexto de filtro sobre la tabla de búsqueda. Las claves ausentes o `BLANK` devuelven `BLANK`. Falla con `RowContext` si no existe un contexto de fila coincidente o si la relación es `ManyToMany`.
- **`RELATEDTABLE(ManyTable)`:** Evalúa las filas coincidentes del lado muchos (o del lado opuesto en `1:1`) para el contexto de fila de búsqueda actual.

## Contexto de filtro y modificadores

Un **contexto de filtro** es un conjunto de predicados activos y anulaciones de relación evaluados mediante `Model::select` para determinar qué filas físicas de cada tabla son visibles.

### `CALCULATE` y `CALCULATETABLE`

`CALCULATE(expression, filter1, filter2, ...)` y `CALCULATETABLE(table_expr, filter1, filter2, ...)` evalúan todos los argumentos de filtro en el contexto del **llamador**, realizan transición de contexto si hay un contexto de fila activo, aplican modificadores de filtro y finalmente evalúan el primer argumento.

Formas aceptadas de argumento de filtro (`DAX_COMPATIBILITY.md`):

- **Predicados booleanos de una sola tabla:** Comparaciones columna-escalar (`Sales[Qty] > 2`), comparaciones columna-columna de la misma tabla (`Sales[Actual] > Sales[Target]`), `Table[Column] IN {...}` / `IN <table>`, pertenencia de tuplas `(T[A], T[B]) IN {(...)}` y predicados booleanos fila por fila de múltiples columnas (`T[A] = 1 && T[B] = 2`, `NOT (...)`) sobre una única tabla. Los predicados booleanos entre tablas distintas se rechazan según la regla de una sola tabla de DAX; utilice `FILTER(base_table, ... RELATED(...) ...)` en su lugar.
- **Filtros de tabla:** `FILTER(Table, condition)`, `FILTER(VALUES(Table), condition)`, `FILTER(VALUES(Table[Column]), condition)`, `FILTER(DISTINCT(Table), condition)`, `FILTER(DISTINCT(Table[Column]), condition)`, `FILTER(ALL(Table | Table[Column]), condition)`, `FILTER(ALLNOBLANKROW(Table | Table[Column]), condition)`, `VALUES(Table[Column])` / `DISTINCT(Table[Column])` de una columna, `TREATAS(source_table, target_col...)` y filtros de tabla `INDEX` / `OFFSET` / `WINDOW`.
- **Modificadores de eliminación de filtros:**
  - `REMOVEFILTERS()` / `REMOVEFILTERS(Table | Table[Column]...)`
  - `ALL(Table | Table[Column]...)` / `ALLNOBLANKROW(Table | Table[Column]...)` (la eliminación por tabla limpia el alcance expandido incluyendo las tablas de búsqueda alcanzables)
  - `ALLEXCEPT(Table, Col1, ...)` (conserva los filtros sobre las columnas base listadas y limpia los demás en el alcance expandido de `Table`)
  - `ALLCROSSFILTERED(Table)` (limpia cada tabla alcanzable desde `Table` mediante relaciones activas en cualquier dirección)
  - `ALLSELECTED(...)` (restaura desde la pila de sombra; véase más abajo)
- **Intersección de filtros y modificadores de relación:**
  - `KEEPFILTERS(filter)` interseca el nuevo filtro con los filtros entrantes en lugar de sobrescribirlos.
  - `CROSSFILTER(Col1, Col2, NONE | BOTH | ONEWAY | ONEWAY_LEFTFILTERSRIGHT | ONEWAY_RIGHTFILTERSLEFT)` anula la dirección de filtrado cruzado para el alcance de la llamada.
  - `USERELATIONSHIP(Col1, Col2)` activa una relación inactiva (desplazando cualquier relación paralela activa y elevando el peso de su ruta).

### Semántica de reemplazo de conjunto de filas

Un argumento `FILTER(Table, condition)` reemplaza todos los filtros entrantes sobre `Table` (salvo que esté envuelto en `KEEPFILTERS`). Por el contrario, un filtro booleano fila por fila (como `T[A] = 1 && T[B] = 2`) registra únicamente las columnas que lee su predicado (`T[A]`, `T[B]`) y reemplaza los filtros entrantes solo sobre esas columnas, dejando intactos los filtros no relacionados sobre `T[C]` (`ADR 0025`, `DAX_COMPATIBILITY.md` caso `U3`).

## Transición de contexto

Cuando una **referencia a medida** (`[Total]`, `Sales[Total]`) o un `CALCULATE` / `CALCULATETABLE` explícito se ejecuta dentro de un contexto de fila activo:

1. Cada `RowFrame` activo en `row_context` con linaje físico de columna convierte los valores de sus columnas en filtros de igualdad (`Table[Column] == value`, incluyendo `BLANK`).
2. **Regla de sobrescritura:** Los filtros de fila transicionados sobrescriben los filtros entrantes sobre esas mismas columnas (salvo que se utilice `KEEPFILTERS` dentro de `CALCULATE`).
3. **Iteradores anidados:** La transición de contexto se realiza columna por columna entre marcos anidados; un iterador interno sobre `Table` oculta las columnas de la fila externa de `Table`, preservando columnas distintas de iteradores externos sobre otras tablas (`C4`).
4. **Columnas calculadas sin linaje:** Las columnas proyectadas creadas por `ADDCOLUMNS`, `SELECTCOLUMNS`, extensiones de `SUMMARIZE`, `{...}`, `ROW` o `DATATABLE` no tienen linaje físico (`None`) y **no** generan filtros durante la transición de contexto.

## Relaciones y propagación de filtros

Ravel impone un grafo de propagación de filtros activo acíclico (`ModelErrorKind::RelationshipCycle`) y soporta tres cardinalidades:

| Cardinalidad | APIs de construcción | Dirección | Unión y expansión | Miembro en blanco desconocido | `RELATED` / `RELATEDTABLE` |
|---|---|---|---|---|---|
| **Varios a uno (`* : 1`)** | `add_relationship`, `add_bidirectional_relationship`, `add_inactive_relationship` | `Single` (uno a varios) o `Both` | Expansión regular `LEFT OUTER` | Sí, sintetizado para claves de hechos huérfanas | Soportado (`RELATED` en el lado varios, `RELATEDTABLE` en el lado uno) |
| **Varios a varios (`* : *`)** | `add_many_to_many_relationship`, `add_bidirectional_many_to_many_relationship`, `add_inactive_many_to_many_relationship` | `Single` (izquierda a derecha) o `Both` | Limitada (pertenencia de clave `INNER JOIN`, sin expansión) | Nunca sintetizado | Rechazado (error `RowContext`, `ADR 0020`) |
| **Uno a uno (`1 : 1`)** | `add_one_to_one_relationship`, `add_inactive_one_to_one_relationship` | Siempre `Both` (`Single` rechazado) | Expansión regular `FULL OUTER JOIN` | Sí, fila virtual en blanco en ambos lados | Soportado desde ambos lados (`ADR 0023`) |

### Resolución de ambigüedad de múltiples rutas (`ADR 0013`, `ADR 0020`)

Cuando dos rutas dirigidas simples distintas conectan una tabla origen con una tabla destino:

1. Ravel aplica los seis niveles de prioridad de Power BI (las rutas `ManyToOne` de dirección única tienen mayor prioridad que `Both` o `ManyToMany`; `OneToOne` se clasifica en el último nivel).
2. Los empates dentro del mismo nivel se resuelven por peso de ruta (`USERELATIONSHIP` incrementa el peso; cuando dos llamadas `USERELATIONSHIP` compiten, prevalece la activación anidada más interna).
3. Cualquier empate restante falla antes de explorar filas con `ModelErrorKind::RelationshipAmbiguity { first, second }`, nombrando ambas relaciones divergentes en lugar de elegir arbitrariamente por orden de declaración.

## Tablas virtuales y linaje de columnas

Las expresiones de tabla devuelven `Vec<RowFrame>` junto con los metadatos de esquema `(names, lineage)`:

- **Linaje preservado:** `Table`, `FILTER`, `VALUES`, `DISTINCT(Table[Col])`, `ALL`, `ALLNOBLANKROW`, `ALLSELECTED`, `CALCULATETABLE`, `RELATEDTABLE`, `TOPN`, `NATURALINNERJOIN`/`NATURALLEFTOUTERJOIN` (linaje coincidente), `INTERSECT`/`EXCEPT` (primer argumento), `UNION` (solo cuando todas las entradas comparten idéntico linaje de columna en esa posición), `SELECTCOLUMNS`/`ADDCOLUMNS` (solo para proyecciones directas de columna física) y columnas de agrupación de `SUMMARIZE`/`SUMMARIZECOLUMNS`.
- **Sin linaje físico (`None`):** Expresiones calculadas en `SELECTCOLUMNS`/`ADDCOLUMNS`, columnas de extensión de `SUMMARIZE`/`SUMMARIZECOLUMNS`, `GENERATESERIES`, constructores `{...}`, `ROW` y `DATATABLE`.

## Evaluación de medidas, dependencias y grupos de cálculo

- **Dependencias y ciclos:** `Model::validate` verifica todas las medidas (incluyendo referencias adelantadas) hasta el límite de anidamiento de 32 niveles y rechaza dependencias circulares con `ModelErrorKind::MeasureCycle`.
- **Grupos de cálculo (`ADR 0030`):** Se registran mediante `Model::add_calculation_group(name, precedence, items)`. Los valores de precedencia deben ser únicos en el modelo (una precedencia mayor envuelve a una menor). Un único elemento seleccionado reescribe la evaluación explícita de medidas mediante `SELECTEDMEASURE()`, `SELECTEDMEASURENAME()` e `ISSELECTEDMEASURE(...)`. Los grupos sin filtro o con selección múltiple siguen `SelectionExpressionBehavior` (`Automatic`, `Nonvisual` o `Visual`) o las fórmulas configuradas `noSelectionExpression` / `multipleOrEmptySelectionExpression`.
- **Cadenas de formato dinámico (`ADR 0031`):** Las medidas y los elementos de cálculo pueden declarar expresiones de formato dinámico que devuelvan texto o `BLANK` (con `SELECTEDMEASUREFORMATSTRING()` disponible dentro de expresiones de formato de elementos de cálculo). Ravel emite cadenas de formato resueltas por columna o por celda en `QueryTable` sin alterar el `Value` tipado subyacente.

## `ALLSELECTED` y la pila de sombra de 3 niveles (`ADR 0027`, `ADR 0028`)

Para modelar con precisión el contexto de filtro de sombra de DAX, `EvalScope.shadow` mantiene una pila de entradas `ShadowFrame` ordenada desde lo más externo a lo más interno:

1. **Nivel 1 (L1 — Raíz de consulta y restauración por columna):** El índice `0` contiene los filtros externos de la consulta (`FrameSource::Query`). `ALLSELECTED()` recorre la pila de lo más interno a lo más externo por cada columna y devuelve un `ShadowAnswer` de tres estados: `Absent` (filtro propio de la consulta, eliminado), `Unfiltered` (limpiado por el `ALL` de un iterador, permanece sin filtrar) o `Restore(filters)` (reaplicado). Los filtros hermanos explícitos establecidos dentro del `CALCULATE` actual se apartan y nunca son eliminados por `ALLSELECTED`.
2. **Nivel 2 (L2 — Marcos de iterador):** Los iteradores insertan un marco `FrameSource::Row` en la pila de sombra. Los agregados iteradores por fila (`SUMX`, `AVERAGEX`, `MINX`, `MAXX`, `PRODUCTX`, `MEDIANX`, `VARX.*`, `STDEVX.*`, `GEOMEANX`, `HARMEANX`, `COUNTX`, `COUNTAX`) y `CONCATENATEX` también registran entradas `Clear` para cualquier `ALL` / `ALLNOBLANKROW` / `REMOVEFILTERS` / `ALLEXCEPT` en su argumento de tabla (por lo que `SUMX(ALL(Products[Category]), CALCULATE([Total], ALLSELECTED(Products[Category])))` deja `Category` sin filtrar). `FILTER`, `ADDCOLUMNS`, `SELECTCOLUMNS`, `GENERATE`/`GENERATEALL`, `TOPN`, `RANKX` y las funciones de ventana insertan su marco de fila sin limpiezas.
3. **Nivel 3 (L3 — Promoción en `SUMMARIZECOLUMNS` y `SelfValue`):**
   - Bajo `SelfValue` (`ADR 0028`), los filtros de tablas relacionadas externas no estrechan los dominios de filas de agrupación de `SUMMARIZECOLUMNS`, pero sí alcanzan a las extensiones y medidas.
   - Las tablas de filtro visibles pasadas a `SUMMARIZECOLUMNS` se promueven a la raíz de sombra de las extensiones para que `ALLSELECTED()` dentro de las extensiones las restaure, mientras que los filtros envueltos en `NONVISUAL(...)` restringen solo las filas de agrupación y quedan excluidos de la raíz de sombra (caso `E` visible frente a `NONVISUAL` en `ADR 0027`).

> **Límite declarado (`ADR 0027` M15):** Cuando una fila de iterador y un filtro explícito apuntan a la misma columna, Ravel conserva el filtro explícito (`60` donde la auditoría M15 de SQLBI informa `40`).

## Seguridad de nivel de fila (`SecuredModel`, `ADR 0034`)

Cuando se agregan roles mediante `Model::add_security_role(role, table, filter_expr)`:

- **Rutas heredadas cerradas por defecto (*fail-closed*):** Los métodos sin seguridad (`Model::evaluate_measure`, `Model::execute_query`, etc.) devuelven `ModelErrorKind::SecurityContextRequired`.
- **Fachada con alcance de llamada:** `Model::secure(SecurityContext::new(roles, username, userprincipalname))` valida una lista no vacía de roles y devuelve una fachada opaca `SecuredModel`.
- **Roles aditivos y grafo de seguridad independiente:** Las máscaras de fila de roles seleccionados sobre una misma tabla se unen; las reglas entre tablas se intersecan a través de un grafo de propagación de seguridad activo independiente (de búsqueda a hechos por defecto, o bidireccional mediante `set_relationship_security_both_directions`).
- **Inmunidad ante manipulación:** Las máscaras de seguridad se aplican fuera del contexto de filtro DAX; `CALCULATE`, `ALL`, `ALLNOBLANKROW`, `REMOVEFILTERS`, `CROSSFILTER` y `USERELATIONSHIP` no pueden eliminar ni ampliar los filtros RLS. `USERNAME()` y `USERPRINCIPALNAME()` leen únicamente el `SecurityContext` de la llamada.
