---
title: Tutoriales progresivos
description: Tutoriales guiados y reproducibles de nivel principiante a avanzado usando Prisma, Ravel y ETL con conjuntos de datos deterministas.
sidebar:
  label: Resumen
---

Esta ruta de aprendizaje te lleva desde tu primer proyecto de una sola tabla con `prisma-cli` hasta modelos en esquema de estrella multitabla, tuberías de transformación ETL, analítica operativa y consultas analíticas DAX con `DEFINE` / `EVALUATE` en Ravel.

Cada comando, fórmula y resultado esperado de estos tutoriales ha sido ejecutado contra los conjuntos de datos sintéticos en `datasets/README/` y los binarios de este espacio de trabajo.

## Ruta de aprendizaje

```mermaid
flowchart LR
    T1["01. Primer proyecto<br/>(Principiante)"] --> T2["02. Esquema en estrella<br/>(Intermedio)"]
    T2 --> T3["03. Preparación ETL<br/>(Intermedio)"]
    T3 --> T4["04. Inventario y RR. HH.<br/>(Intermedio/Avanzado)"]
    T4 --> T5["05. Series temporales y DAX<br/>(Avanzado)"]
    T5 --> T6["06. Control Operacional<br/>(Dashboard SLA)"]
```

| Tutorial | Nivel | Herramientas principales | Conceptos clave |
|---|---|---|---|
| [01. Primer proyecto: muestra financiera](01-first-project-financial/) | Principiante | `prisma-cli` | Inicialización de proyecto, importación CSV, medidas escalares (`SUM`, `DIVIDE`), consultas por dimensión, exportación CSV/PDF |
| [02. Esquema en estrella de ventas y productos](02-sales-star-schema/) | Intermedio | `ravel` | Relaciones `1:N`, `RELATED`, `SUMX`, `CALCULATE`, `DIVIDE`, evaluación agrupada |
| [03. Preparación de datos con ETL](03-etl-data-preparation/) | Intermedio | `etl-cli`, `prisma-cli`, `etl-transform` | Tuberías CLI hacia Parquet, Power Query M (`let/in`, `Table.SelectRows`, `Table.AddColumn`, `Table.Group`), JSON `TransformOp` |
| [04. Analítica de inventario y recursos humanos](04-inventory-and-hr-analytics/) | Intermedio / Avanzado | `prisma-cli` | Alertas condicionales (`IF`, `COUNTROWS`, `FILTER`), coerción de `BLANK`, `CALCULATE`, `AVERAGEX`, `DATEDIFF` |
| [05. Series temporales y consultas DAX](05-time-series-and-dax-queries/) | Avanzado | `etl-cli`, `ravel --query` | Fechas tipadas en Parquet, `DEFINE`, `MEASURE`, `VAR`, `EVALUATE`, `SUMMARIZECOLUMNS`, `DATE`, `EOMONTH`, `ORDER BY` |
| [06. Dashboard de Control Operacional (Call Center y SLA)](06-operational-reporting-dashboard/) | Intermedio / Operacional | `Decode BI` (GUI) | Esquema en estrella de 3 tablas (`FactCalls`, `DimAgent`, `DimQueue`), KPIs, cumplimiento SLA por hora, rendimiento por agente, dona CSAT con Total |
| [07. Informes Tabulares y Matriz Financiera](07-tabular-reporting/) | Intermedio / Financiero | `Decode BI` (GUI) | Matriz por centro de costo, tabla contable detallada, configuración de página A4/Carta, exportación PDF vectorial y Excel |
| [08. Dashboard Ejecutivo de Finanzas y Varianza](08-executive-finance-bi/) | Intermedio / Ejecutivo | `Decode BI` (GUI) | KPIs con delta vs presupuesto (`↑`), columnas Real vs Presupuesto, tendencia mensual y puente P&L Waterfall |
| [09. Analítica Comercial: Embudo y Territorio](09-sales-funnel-territory/) | Intermedio / Comercial | `Decode BI` (GUI) | Esquema estrella de 4 tablas, gráfico Funnel de conversión, Treemap por línea de producto y barras por territorio |

## Resumen de conjuntos de datos

Todos los tutoriales emplean los archivos CSV sintéticos, pequeños y deterministas ubicados en `datasets/README/`:

| Conjunto de datos | Dominio | Filas | Columnas | Usado en |
|---|---|---|---|---|
| `datasets/financial_sample.csv` | Finanzas | 12 | `Segment`, `Country`, `Product`, `Date`, `UnitsSold`, `GrossSales`, `COGS`, `Profit` | Tutoriales 01, 05 |
| `datasets/products.csv` | Ventas / Catálogo | 6 | `ProductID`, `ProductName`, `Category`, `UnitPrice` | Tutorial 02 |
| `datasets/sales.csv` | Ventas / Hechos | 10 | `SaleID`, `OrderDate`, `ProductID`, `Quantity`, `Discount`, `Amount` | Tutoriales 02, 03 |
| `datasets/inventory.csv` | Operaciones | 8 | `Warehouse`, `SKU`, `OnHand`, `ReorderPoint`, `UnitCost` | Tutorial 04 |
| `datasets/hr_employees.csv` | Recursos humanos | 8 | `EmpID`, `Department`, `HireDate`, `Salary`, `Active` | Tutorial 04 |

## Ejemplos ejecutables complementarios

Los scripts y archivos de fórmulas listos para ejecutar que acompañan a estos tutoriales se encuentran en [`../../examples/`](../../examples/README/):

- [`basic_math.dax`](../../examples/dax/basic_math.dax): Expresión escalar DAX independiente para `ravel`.
- [`financial_measures.dax`](../../examples/dax/financial_measures.dax): Consulta `DEFINE / EVALUATE` multimedida para `ravel --query`.
- [`sales_cleanup.pq`](../../examples/m/sales_cleanup.pq): Script de Power Query M para el evaluador M de `etl-transform`.
- [`prisma_financial_workflow.sh`](../../examples/cli/prisma_financial_workflow.sh): Flujo de shell completo para el Tutorial 01.

## Prerrequisitos generales

1. Ejecuta los comandos desde la raíz del espacio de trabajo (`inricate/`).
2. Asegúrate de que los binarios CLI estén compilados o disponibles en tu `PATH`:
   - `prisma-cli` (`Applications/Prisma/target/debug/prisma-cli`)
   - `ravel` (`Engines/Ravel/target/debug/ravel`)
   - `etl-cli` (`Engines/ETL/target/debug/etl-cli`)
3. Usa un directorio temporal de trabajo (por ejemplo `/tmp/prisma-tutorials`) para proyectos generados, contenedores `.rvpm`, archivos Parquet y exportaciones con el fin de mantener limpio el repositorio.
