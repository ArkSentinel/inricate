---
title: Compatibilidad y divergencias
description: Matriz de compatibilidad DAX de Ravel, conjunto umbral de Prisma V1.0, divergencias intencionales por ADR, extensiones propias de Ravel y construcciones no implementadas.
sidebar:
  label: Compatibilidad y divergencias
---

Ravel realiza un seguimiento riguroso de la compatibilidad DAX por área y nivel de evidencia en `Engines/Ravel/docs/DAX_COMPATIBILITY.md` y `Documentation/catalogs/ravel-compatibility.json`.

> **Frontera de certificación (`C-TST-02`):** **Ravel cuenta con cero certificación diferencial en vivo frente a Power BI Desktop o SSAS Tabular.** La verificación diferencial externa sobre XMLA (`tooling/powerbi-differential.ps1`) está bloqueada externamente en macOS. Todos los veredictos `SUPPORTED_VERIFIED` en la documentación y catálogos de Ravel representan verificación al **nivel documentado** frente a expectativas publicadas en Microsoft Learn / DAX Guide (`tests/fixtures/dax_differential.tsv`, `tests/fixtures/dax_model/*.json`) y suites locales de regresión.

## Taxonomía de estados

| Estado | Significado |
|---|---|
| `SUPPORTED_VERIFIED` | Implementado y verificado localmente al nivel documentado frente a fixtures respaldados por páginas de referencia y pruebas de regresión (sin certificación de motor Microsoft en vivo). |
| `SUPPORTED_LOCAL_ONLY` | Implementado y verificado únicamente con pruebas de autoría propia de Ravel; no existe ningún fixture reproducible respaldado por página. |
| `PARTIAL` | Implementado para un subconjunto documentado; permanecen límites declarados o casos límite diferidos. |
| `KNOWN_DIVERGENCE` | Difiere intencional o explícitamente del comportamiento de Microsoft DAX / Excel conforme a un ADR aceptado o restricción de perfil documentada. |
| `UNSUPPORTED` | No implementado o excluido explícitamente del alcance de Ravel V1.0. |
| `RAVEL_EXTENSION` | Función o capacidad del host específica de Ravel que no existe en Microsoft DAX (cero reclamo de compatibilidad DAX). |

## Conjunto umbral de 17 áreas para Prisma V1.0

Para el flujo principal de BI de Prisma V1.0 (importación de tablas, definición de relaciones, creación de medidas, agrupación/filtrado de visuales, inteligencia de tiempo y formato de valores), Ravel define un **conjunto umbral de 17 áreas** (`T1`–`T17`). Las 17 áreas alcanzaron el estado `Complete` al **nivel documentado** el `2026-11-24` (manteniéndose `certified_tier` como `OPEN`):

| ID | Área | Estado | ADRs principales |
|---|---|---|---|
| `T1` | Referencias a objetos | `SUPPORTED_VERIFIED` | ADR 0015, ADR 0022 |
| `T2` | Valores y coerción | `SUPPORTED_VERIFIED` | ADR 0011, ADR 0021, ADR 0024, ADR 0026 |
| `T3` | Literales y operadores | `SUPPORTED_VERIFIED` | ADR 0005, ADR 0011, ADR 0015, ADR 0022, ADR 0024 |
| `T4` | Variables y alcance de evaluación | `SUPPORTED_LOCAL_ONLY` | ADR 0029 |
| `T5` | Valores de fecha | `SUPPORTED_VERIFIED` | ADR 0011, ADR 0024 |
| `T6` | Relaciones | `SUPPORTED_VERIFIED` | ADR 0013, ADR 0020, ADR 0022, ADR 0023 |
| `T7` | Medidas y contexto de fila/filtro | `SUPPORTED_VERIFIED` | ADR 0022, ADR 0027 |
| `T8` | `CALCULATE` y filtros | `SUPPORTED_VERIFIED` | ADR 0025, ADR 0027 |
| `T9` | Expresiones de tabla | `SUPPORTED_VERIFIED` | ADR 0028, ADR 0029 |
| `T10` | Biblioteca de funciones estándar | `SUPPORTED_VERIFIED` | ADR 0015, ADR 0022, ADR 0024 |
| `T11` | `DIVIDE` | `SUPPORTED_VERIFIED` | ADR 0005 |
| `T12` | Agregados de mediana | `SUPPORTED_VERIFIED` | ADR 0021 |
| `T13` | Agregados de varianza | `SUPPORTED_VERIFIED` | — |
| `T14` | Percentil (inclusivo) | `SUPPORTED_VERIFIED` | ADR 0012 |
| `T15` | Percentil (exclusivo) | `SUPPORTED_VERIFIED` | ADR 0012 |
| `T16` | Inteligencia de tiempo / configuración regional | `SUPPORTED_VERIFIED` | ADR 0004, ADR 0011, ADR 0014, ADR 0015, ADR 0018 |
| `T17` | `FORMAT` | `SUPPORTED_VERIFIED` | ADR 0011, ADR 0021 |

## Áreas adicionales fuera del conjunto umbral

| Área | Estado | Notas |
|---|---|---|
| Construcción de fechas, reloj y días laborables (`DATE`, `DATEVALUE`, `TIME`, `TIMEVALUE`, `NETWORKDAYS*`, `WORKDAY*`, `YEARFRAC`, `NOW`/`TODAY`/`UTCNOW`/`UTCTODAY`) | `SUPPORTED_VERIFIED` | Análisis exclusivo ISO; funciones de reloj requieren `Model::set_evaluation_timestamp` (`ADR 0011`). |
| `CONVERT` y `VALUE` | `SUPPORTED_VERIFIED` | Análisis invariante a configuración regional; `VARIANT` rechazado como destino (`ADR 0021`, `ADR 0026`). |
| Matemática extendida, combinatoria, bits y aleatorios (`CEILING`, `FLOOR`, `ISO.CEILING`, `MROUND`, `ODD`/`EVEN`, `FACT`, `COMBIN*`, `PERMUT`, `BIT*`, `RAND*`) | `SUPPORTED_VERIFIED` | Dominios enteros acotados `+/-(2^53 - 1)` para operaciones bit a bit/paridad/aleatorias. |
| Agregados especializados (`PRODUCT*`, `AVERAGEA`, `MINA`/`MAXA`, `GEOMEAN*`, `HARMEAN*`) | `SUPPORTED_VERIFIED` | `GEOMEAN`/`HARMEAN` rechazan números no positivos. |
| Funciones financieras DAX (`PMT`, `PV`, `FV`, `RATE`, `NPER`, `XNPV`, `XIRR`, bonos, depreciación) | `SUPPORTED_VERIFIED` | Regresiones locales frente a ejemplos publicados de Learn; cotas deterministas del solucionador en `RATE`/`YIELD`/`XIRR`. |
| Jerarquías padre-hijo (`PATH`, `PATHITEM*`, `PATHLENGTH`, `PATHCONTAINS`) | `SUPPORTED_LOCAL_ONLY` | Detección de ciclos y validación del separador `\|` cubiertas localmente. |
| Vistas de metadatos `INFO.*` (`INFO.TABLES`, `INFO.COLUMNS`, `INFO.MEASURES`, `INFO.RELATIONSHIPS`, `INFO.CALCULATIONGROUPS`, `INFO.CALCULATIONITEMS`, `INFO.ROLES`) | `SUPPORTED_LOCAL_ONLY` | Pruebas locales de conformidad (`tests/suite/info_metadata.rs`). |
| Columnas calculadas, `EARLIER`, `EARLIEST` | `PARTIAL` | Materializadas al declararse; las fórmulas no se persisten en `.rvpm`; límite de lote de 1,024. |
| `SUMMARIZECOLUMNS` | `PARTIAL` | `SelfValue`, cadenas multitabla, hecho compartido, `1:1`, pares no relacionados, `NONVISUAL`, `ROLLUP*`; `ROLLUP` restringido en `1:1` y cadenas profundas. |
| Funciones de ventana (`ROWNUMBER`, `RANK`, `INDEX`, `OFFSET`, `WINDOW`) | `PARTIAL` | Soporta `ORDERBY`, `PARTITIONBY`, `MATCHBY` y modo filtro de `CALCULATE`; la relación inferida usa el contexto entrante; `OFFSET`/`WINDOW` relativo requieren contexto de fila. |
| Lenguaje de consultas DAX (`DEFINE` / `EVALUATE` / `ORDER BY` / `START AT`), `DEFINE FUNCTION`, `DEFINE COLUMN` | `PARTIAL` | `readonly_query_v1`; `START AT` solo constantes; sin `@parameters` XMLA. |
| Grupos de cálculo y cadenas de formato dinámico | `PARTIAL` | Precedencia única obligatoria; Ravel emite metadatos de formato sin renderizar (`ADR 0030`, `ADR 0031`). |
| Seguridad de nivel de fila (`SecuredModel`) | `PARTIAL` | Roles aditivos, grafo de seguridad independiente, `USERNAME()`/`USERPRINCIPALNAME()`; tablas/columnas ocultas OLS no implementadas (`ADR 0034`). |
| Backend físico Arrow / DataFusion | `PARTIAL` | Acelera agregados simples/agrupados directos soportados; retrocede al evaluador de filas para `1:1`, intercalaciones no predeterminadas y expresiones complejas (`ADR 0003`, `ADR 0016`). |

## Divergencias intencionales y documentadas

| ID | Característica / Expresión | Microsoft DAX | Comportamiento de Ravel | ADR / Referencia |
|---|---|---|---|---|
| `DIV-001` | `1 / 0`, `-1 / 0`, `0 / 0`, `4 / BLANK()`, `BLANK() / BLANK()` | Devuelve `+Inf`, `-Inf`, `NaN`, `+Inf`, `BLANK` | Lanza `DivisionByZero` / `NonFinite` (`DIVIDE` es la razón protegida) | `ADR 0005` (intencional) |
| `DIV-002` | `DATESWTD`, `TOTALWTD`, `STARTOFWEEK`, `ENDOFWEEK`, `NEXTWEEK`, `PREVIOUSWEEK` | Requiere un objeto Calendar con categoría `Week` | Usa la columna de fecha marcada y el inicio de semana declarado (lunes ISO por defecto; diverge en `dateswtd-2008-08-14`) | `ADR 0004`, `ADR 0014`, `ADR 0018` (intencional) |
| `DIV-003` | `CLOSINGBALANCE*` / `OPENINGBALANCE*` | Evalúa en la última fecha del calendario del período | Busca hacia atrás la última fecha en la columna marcada donde la expresión no sea `BLANK` | `ADR 0004` (intencional) |
| `DIV-004` | Precisión y rango de `DECIMAL` | Escala decimal variable/mayor | Tanto `CURRENCY` como `DECIMAL` mapean a `Value::Decimal(i64)` a escala fija 4 | `ADR 0021` (intencional) |
| `DIV-005` | Configuración regional y texto en `FORMAT` | Respeta cultura del modelo y LCIDs de Windows | Perfil fijo `en-US`; rechaza cualquier configuración regional distinta de `en-US`; devuelve texto sin cambios | `ADR 0011` (intencional) |
| `DIV-006` | Conflicto `ALLSELECTED` `M15` | Gana la fila del iterador interno (`40`) | El filtro explícito prevalece sobre la fila del iterador (`60`) | `ADR 0027` (límite declarado abierto) |
| `DIV-007` | Relación inferida de ventana y contexto en `OFFSET`/`WINDOW` | La relación inferida usa `ALLSELECTED()`; funciona sobre contexto de filtro | La relación inferida usa el contexto de filtro entrante; `OFFSET` y `WINDOW` relativo/particionado exigen contexto de fila | `DAX_COMPATIBILITY.md` |
| `DIV-008` | `FACT(no entero)` y desbordamiento 64 bits en `BIT*` | `FACT` menciona truncado; `BITLSHIFT`/`BITRSHIFT` envuelven a 64 bits | `FACT` rechaza entradas fraccionarias; `BIT*` acota entradas/resultados a `+/-(2^53 - 1)` y desplazamientos `<= 62` | `RAVEL_SPEC.md` |
| `DIV-009` | Filas restauradas de `ADDMISSINGITEMS` | Reevalúa las medidas de extensión sobre las filas restauradas | Deja todas las columnas que no son de agrupación (incluidas medidas) en `BLANK` en filas restauradas | `DAX_COMPATIBILITY.md` |
| `DIV-010` | Ciclos de columnas calculadas y ocultamiento de tabla por `VAR` escalar | Dos columnas con transición de contexto compartiendo una medida pueden formar ciclo; `VAR` no puede reutilizar nombres de tabla | La materialización secuencial descarta el grafo de fórmulas; los autociclos fallan (`MeasureCycle`); `VAR` escalar permite ocultar nombres de tabla mientras que `VAR` de tabla lo rechaza | `DAX_COMPATIBILITY.md` |
| `DIV-011` | Precedencia duplicada en grupos de cálculo | Desempate dependiente de implementación | Rechaza valores de precedencia duplicados de forma determinista | `ADR 0030` (intencional) |

## Extensiones propias de Ravel fuera de DAX (`RAVEL_EXTENSION`)

Estas capacidades son específicas de Ravel y no conllevan **ningún** reclamo de compatibilidad con Microsoft DAX:

- **`CORREL(Table[X], Table[Y])`:** Coeficiente de correlación de Pearson sobre dos columnas de la misma tabla (`ADR 0012`). No es una función DAX de Microsoft (404 en la referencia DAX de Microsoft Learn; adaptada de `CORREL` de Excel con escalado seguro contra desbordamiento y diferenciación exacta en `Decimal` de escala 4).
- **`NPV(table, values, rate)` e `IRR(table, values[, guess])`:** Funciones de flujo de caja descontado periódico adaptadas de las definiciones de Excel al modelo de iterador de tabla de Ravel (`RAVEL_SPEC.md`). Microsoft DAX define únicamente `XNPV` y `XIRR` de fechas irregulares.
- **`Model::week_of_year(date)`:** Método de la API en Rust que devuelve `(week_year, week)` bajo el calendario declarado (`ADR 0018`).
- **Extensiones IA exclusivas del host (`ADR 0009`):** `Extensions::resolve` / `resolve_job` invocadas exclusivamente por la aplicación host con `Job` obligatorio, `Consent` por llamada y grabaciones `.rvxr`. No existe sintaxis `AI(...)` visible en fórmulas.

## Construcciones explícitamente no soportadas (`UNSUPPORTED`)

- **`DETAILROWS` y `SAMPLE`:** `DETAILROWS` está reservado en `BUILTIN_FUNCTION_NAMES` (impidiendo su ocultamiento por UDFs) y `SAMPLE` figura en listas auxiliares, pero ninguna posee soporte de validación ni evaluación.
- **Nombres estadísticos exclusivos de Excel:** `QUARTILE.INC`, `QUARTILE.EXC` y `COVARIANCE.S` (`ADR 0012`; utilice `PERCENTILE.INC`/`PERCENTILE.EXC` con `k = q / 4`).
- **Inteligencia de tiempo multicalendario y no gregoriana:** Múltiples calendarios por modelo, columnas de categoría de calendario (etiquetadas como `Year`/`Quarter`/`Month`/`Week`), calendarios minoristas `4-4-5`, `Extension`/`Truncation` en `DATEADD` y `EndBehavior` en `DATESINPERIOD` (`ADR 0014`, `ADR 0018`).
- **Exclusiones de formato y tipos:** Columnas `DATETIME` en `DATATABLE`, configuraciones regionales distintas de `en-US` y secciones de color `[Red]` en `FORMAT`, columnas `Variant` (`ADR 0026`) y análisis de fechas/números dependiente de configuración regional (`ADR 0011`, `ADR 0015`).
- **Cálculos visuales y OLS:** Los ejes de cálculo visual (`ROWS`, `COLUMNS`, `Reset`) pertenecen a la capa de presentación del host; la seguridad a nivel de objeto (`hidden_tables`/`hidden_columns`) no está implementada en Ravel.
