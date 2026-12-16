---
title: Modelado Semantico
description: Tablas, columnas, medidas, relaciones, cardinalidades, direcciones de filtrado cruzado, jerarquias, contextos de evaluacion, parametros What-If frente a parametros de campo, RLS/OLS y diagnosticos validate-model (V1.0 frente a Post-V1 MOD-02..05).
sidebar:
  label: Modelado Semantico
---

La capa semantica de Decode BI separa las declaraciones estructurales en `bi-domain` (`SemanticModel`) de la compilacion de expresiones DAX y la evaluacion analitica en **Ravel** (`bi-ravel-adapter`). Para mantener total precision entre lo disponible en V1.0 y los contratos planificados Post-V1 (`MOD-02..05` en `Governance/REQUIREMENTS.json`), esta pagina distingue explicitamente lo **implementado en V1.0** de las capacidades **Post-V1 o de solo lectura**.

---

## 1. Alcance Implementado en V1.0 vs. Post-V1 (`MOD-02..05`)

| Capacidad | Estado en V1.0 | Contrato / Estado Post-V1 |
|---|---|---|
| **Tablas y columnas base** (`Number`, `Text`, `Boolean`) | Implementado (`bi-domain/src/table.rs`, `EnterData`, conectores) | — |
| **Medidas DAX y Medidas rapidas** | Implementado (`Measure`, `MeasureSheet`, 7 plantillas, `validate_expression`) | `MOD-05`: editor DAX completo con spans de error semantico y refactoring |
| **Relaciones muchos-a-uno (`N:1` / `1:N`)** | Implementado (`bi-domain::Relationship`, una arista activa por par de tablas, deteccion de ciclos) | `MOD-02`: autoria `1:1`, `N:N` y `USERELATIONSHIP` |
| **Direccion de filtrado cruzado (`single`, `both`)** | `FilterDirection::{Single, Both}` en dominio; `Single` activo en Ravel (`Both` reporta limite en adaptador) | `MOD-02`: propagacion bidireccional completa y reglas de ambiguedad |
| **Tabla de fechas marcada** | Implementado (`mark_date_table`, menu contextual en macOS, calendario ISO unico disperso) | — |
| **Jerarquias de drill** | `DrillHierarchy` y `DrillHierarchySheet` para drill-down/up en informes | `MOD-03`: autoria completa de jerarquias de modelo |
| **Columnas calculadas y tablas calculadas** | Inspeccion de solo lectura en `ModelDefinitionView` desde Ravel (`TmdlMetadataSnapshot`) | `MOD-02`: comandos y UI de autoria en Decode BI |
| **Grupos de calculo y formatos dinamicos** | Inspeccion de solo lectura en `ModelDefinitionView` desde Ravel (`CalculationGroupMetadata`) | `MOD-03`: autoria `SELECTEDMEASURE` en Decode BI |
| **Parametros numericos What-If** | Implementado (`WhatIfParameter`, `Fixed4`, `MAX_WHATIF_MEMBERS = 10,000`, `WhatIfParameterSheet`) | — |
| **Parametros de campo (Field parameters)** | No implementado (`PB-35` `No implementada`) | `MOD-05`: tablas de parametros de campo Post-V1 |
| **RLS y OLS** | Aplicacion en exportacion via `ExportSecurityPolicy` (`DOC-05`); `SecurityRoleMetadata` solo lectura | `MOD-04`: autoria de roles y evaluacion en consultas RLS/OLS |
| **Diagnosticos de modelo** | Implementado (`validate_model`, `build_dependency_graph`, `prisma-cli validate-model`, `test-measures`) | `DIA-02`: UI completa de Memory Analyzer y Dependency Explorer |

---

## 2. Tablas y Columnas

Cada tabla en `SemanticModel` (`crates/bi-domain/src/model.rs`) contiene una lista ordenada de columnas con nombres unicos (`Column`).

- **Tipos base de dominio (`ColumnTypeKind`):** `Number`, `Text`, `Boolean` y `Unknown`. Ravel exige que toda columna tenga un tipo concreto (`Number`, `Text` o `Boolean`) antes de cargar el modelo (`bi-ravel-adapter/src/engine.rs:227`).
- **Precision en Introducir datos (`EnteredType`):** Las columnas creadas mediante Introducir datos conservan metadatos de almacenamiento mas ricos (`text`, `number`, `integer`, `date`, `boolean`) respaldados por Arrow `Int64`, `Decimal128`, `Date32` o `Date64`, mapeandose a los tipos base de dominio para Ravel.
- **Propiedades de columna, agrupacion y binning:** `bi-domain` soporta `ColumnProperties`, `DataCategory`, `Summarization`, `GroupDefinition` y `BinDefinition` (`GroupBinSheet.swift`, `ColumnPropertiesInspector.swift`).
- **Marcado de tabla de fechas (`mark_date_table`):** Puede marcar una pareja `tabla[columna]` como la tabla de fechas del modelo (desde el menu contextual de la columna en la barra lateral de macOS) para que las funciones DAX de inteligencia temporal (`TOTALYTD`, `SAMEPERIODLASTYEAR`, etc.) resuelvan sobre ella. Se aceptan fechas ISO dispersas; no se exige continuidad diaria sin huecos.

---

## 3. Medidas

Las medidas (`Measure`) almacenan un identificador, nombre visible, formula DAX, cadena de formato estatica opcional, `home_table` opcional e indicador `is_hidden`.

- **Plegado insensible a mayusculas y acentos:** `SemanticModel` normaliza caracteres latinos y diacriticos (`folded_identifier`) para rechazar nombres de medida duplicados que solo difieran en mayusculas o tildes.
- **Proteccion de renombrado seguro:** `rename_measure` inspecciona las formulas existentes buscando referencias `[NombreMedida]` (gestionando el escape `]]`) y rechaza renombrados que romperian formulas dependientes, listando explicitamente las medidas afectadas.
- **Validacion solo con esquema (`validate_schema_expression`):** Incluso cuando un proyecto no tiene filas cargadas (o fallo la lectura de una tabla), Decode BI construye un modelo de esquema sin filas para validar sintaxis DAX y referencias de tablas/columnas en `MeasureSheet` o `prisma-cli`.
- **Medidas rapidas (`QuickMeasure.swift`):** macOS ofrece 7 plantillas que generan DAX editable validado contra Ravel: Suma, Media, Recuento de filas, Recuento distinto, Ratio (`DIVIDE`), Ano hasta la fecha y Diferencia con el ano anterior (las dos ultimas requieren una tabla de fechas marcada).

---

## 4. Relaciones, Cardinalidades y Direcciones de Filtrado Cruzado

### Modelo Implementado en V1.0 (`bi-domain::Relationship`)

En V1.0, `bi-domain::Relationship` representa una arista dirigida **muchos-a-uno (`N:1` / `1:N`)** desde el lado de hechos `many[many_column]` hacia el lado de busqueda `one[one_column]`:

- **Sin auto-relaciones:** Ambos extremos deben pertenecer a tablas distintas.
- **Rechazo de ciclos:** `SemanticModel::add_relationship` y `validate_relationships` verifican el grafo dirigido `many -> one` y rechazan cualquier arista que cierre un ciclo, indicando el camino del ciclo de forma determinista.
- **Aristas paralelas activas frente a inactivas:** Un par de tablas puede tener varias relaciones declaradas (por ejemplo `OrderDate`, `ShipDate`, `DueDate` apuntando a `Date`), pero **exactamente una** relacion entre un par `(many, one)` puede estar activa simultaneamente (`validate_relationship_activity` en `bi-ravel-adapter`). Activar una relacion inactiva (`set_relationship_active`) desactiva atomicamente a su hermana activa; desactivar la unica relacion activa entre dos tablas se rechaza.
- **Direccion de filtrado cruzado (`FilterDirection`):** `bi-domain` define `FilterDirection::Single` (por defecto, los filtros fluyen de busqueda a hechos) y `FilterDirection::Both`. El adaptador actual de Ravel expone de forma nativa la propagacion unidireccional e informa limitaciones si se declara `Both` sin soporte de formula (`bi-domain/src/model.rs:17-20`).

### Cardinalidades: V1.0 vs. Post-V1 (`MOD-02`)

| Cardinalidad | Estado en V1.0 | Notas |
|---|---|---|
| `N:1` / `1:N` (Muchos-a-Uno / Uno-a-Muchos) | **Implementada** | Tipo de relacion principal en `bi-domain`, `RelationshipSheet` y `bi-ravel-adapter` |
| `1:1` (Uno-a-Uno) | **Post-V1 (`MOD-02`)** | Presente en esquemas OBID/spec; aun no editable en `bi-domain::Relationship` ni `RelationshipSheet` |
| `N:N` (Muchos-a-Muchos) | **Post-V1 (`MOD-02`)** | Presente en esquemas OBID/spec; aun no editable en `bi-domain::Relationship` ni `RelationshipSheet` |

---

## 5. Jerarquias

Decode BI soporta jerarquias de drill a nivel de informe (`DrillHierarchy`, `DrillState`) creadas mediante `DrillHierarchySheet.swift` y menus contextuales del visual (comandos `DrillDown` / `DrillUp` en `bi-application`). Las jerarquias reutilizables a nivel de modelo (`MOD-03`) estan planificadas para Post-V1; los esquemas OBID/TMDL mantienen marcadores de jerarquia para intercambio.

---

## 6. Contextos de Evaluacion (Semantica Ravel)

Ravel evalua las medidas DAX bajo las reglas estandar de contexto analitico:

1. **Contexto de filtro (Filter context):** Combina filtros de informe, pagina y visual, selecciones activas de segmentadores, seleccion cruzada en vivo, agrupaciones de dimension del visual y propagacion de relaciones activas (`many <- one`), ademas de modificadores explicitos dentro de `CALCULATE` / `CALCULATETABLE`.
2. **Contexto de fila (Row context):** Creado durante la iteracion fila a fila en columnas calculadas o funciones iteradoras (`SUMX`, `AVERAGEX`, `FILTER`, etc.).
3. **Transicion de contexto (Context transition):** Invocar una referencia a medida o `CALCULATE` dentro de un contexto de fila promueve los valores de columna de la fila actual a un contexto de filtro equivalente.
4. **Contexto sombra (`ALLSELECTED`):** Ravel implementa una pila de contexto sombra de tres niveles (ADR 0027 en Ravel) para restaurar columna por columna el contexto de filtro externo de visual/pagina.

---

## 7. Columnas/Tablas Calculadas, Grupos de Calculo y Parametros

### Columnas Calculadas y Tablas Calculadas (`MOD-02`)

- **V1.0 actual:** Ravel soporta columnas calculadas y tablas calculadas internamente (y reconstruye columnas calculadas en `refresh_table`). En Decode BI, `bi-ravel-adapter::TmdlMetadataSnapshot` lee metadatos de `calculated_columns` y `calculated_tables` para mostrarlos en solo lectura en `ModelDefinitionView`, pero Decode BI aun **no** expone comandos ni UI de autoria para crearlos directamente.
- **Post-V1 (`MOD-02`):** Anadira comandos de dominio y autoria completa en UI.

### Grupos de Calculo (`MOD-03`)

- **V1.0 actual:** `CalculationGroupMetadata` (`name`, `precedence`, items con expresiones `SELECTEDMEASURE()` y cadenas de formato dinamico) puede inspeccionarse en solo lectura en `ModelDefinitionView` cuando se carga desde Ravel. Su creacion y edicion en Decode BI son **Post-V1 (`MOD-03`)**.

### Parametros What-If (V1.0) vs. Parametros de Campo (`MOD-05`)

- **Parametros What-If (Implementado en V1.0):** `WhatIfParameter` (`bi-domain/src/whatif.rs`, `WhatIfParameterSheet.swift`) define un rango numerico discreto (`min`, `max`, `default`, `step`) usando ticks enteros exactos de 4 decimales (`Fixed4`, `TICKS_PER_UNIT = 10,000`, limitado a `MAX_WHATIF_MEMBERS = 10,000`). Decode BI genera una tabla de modelo y una medida companera `SELECTEDVALUE('Parameter'[Parameter], <default>)` sin guardar las filas generadas en disco.
- **Parametros de campo (Post-V1 `MOD-05`):** El cambio dinamico de medidas o dimensiones mediante tablas de parametros de campo **no esta implementado** en V1.0 (`PB-35`).

---

## 8. Seguridad Semantica (RLS y OLS)

- **Aplicacion en exportacion (`DOC-05`, implementado):** `bi_project::ExportSecurityPolicy` aplica Seguridad a Nivel de Objeto (`hidden_tables`, `hidden_columns`) y Seguridad a Nivel de Fila (`row_filters`) al exportar CSV tabulares o directorios PBIP/TMDL restringidos, registrando eventos de auditoria estructurados en `journal/export_audit.jsonl`. Consulte [Seguridad de Documentos](../security/).
- **Roles RLS/OLS de modelo (`MOD-04`, Post-V1):** `bi-ravel-adapter` expone `SecurityRoleMetadata` y `RelationshipSecurityMetadata` para inspeccion de metadatos en solo lectura, mientras que la autoria completa de roles y la evaluacion interactiva "Ver como rol" en consultas de Decode BI son **Post-V1 (`MOD-04`)**.

---

## 9. Diagnosticos del Modelo (`validate-model` y `test-measures`)

`bi_domain::validate_model` y `build_dependency_graph` (`crates/bi-domain/src/model_diagnostics.rs`) inspeccionan tablas, medidas, relaciones y visuales de un proyecto sin modificar su estado.

Ejecucion mediante CLI:

```bash
prisma-cli validate-model ./sales_demo --json
```

### Codigos de Reglas de Diagnostico (`DIA-02`)

| Codigo | Severidad | Significado |
|---|---|---|
| `DIA-EMPTY-MODEL` | `warning` | El modelo semantico no tiene tablas |
| `DIA-EMPTY-TABLE` | `error` | Una tabla declarada tiene cero columnas |
| `DIA-ISOLATED-TABLE` | `warning` | El modelo tiene >1 tabla y una tabla no participa en ninguna relacion |
| `DIA-UNKNOWN-TABLE-REF` | `error` | Una formula de medida referencia una tabla desconocida |
| `DIA-UNKNOWN-COLUMN-REF` | `error` | Una formula de medida referencia una columna `Tabla[Columna]` desconocida |
| `DIA-MISSING-VISUAL-MEASURE` | `error` | Un visual de informe referencia un ID de medida ausente del modelo |
| `DIA-UNUSED-MEASURE` | `warning` | Una medida definida no es referenciada por ningun visual del informe |

Tambien puede ejecutar aserciones automatizadas sobre valores escalares esperados con `prisma-cli test-measures`:

```bash
prisma-cli test-measures ./sales_demo --spec ./assertions.json --json
```
