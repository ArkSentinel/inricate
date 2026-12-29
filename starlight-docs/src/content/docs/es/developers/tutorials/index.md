---
title: Tutoriales de automatización CLI
description: Tutoriales prácticos de línea de comandos para automatizar proyectos Prisma con prisma-cli, ravel y etl-cli.
sidebar:
  label: Tutoriales CLI
---

Estos tutoriales son para **automatización de desarrolladores** con las herramientas de línea de comandos del espacio de trabajo (`prisma-cli`, `ravel` y `etl-cli`). Complementan la documentación de referencia y son útiles para scripts, tuberías por lotes y comprobaciones continuas.

Si quieres construir informes en la **app macOS de Decode BI** (sin usar la terminal), empieza por los [tutoriales de usuario](../../tutorials/).

> **Nota de alcance:** estas guías suponen un checkout del código con los binarios del espacio de trabajo compilados en `Applications/Prisma/target/debug/` y `Engines/*/target/debug/`. Cada comando y fórmula se ha ejecutado contra los conjuntos de datos sintéticos de [`../../../datasets/`](/docs/bi/datasets/).

## Ruta de tutoriales CLI

| Tutorial | Nivel | Herramientas principales | Conceptos clave |
|---|---|---|---|
| [01. Primer proyecto con la CLI](01-first-project-cli/) | Principiante | `prisma-cli` | Inicialización de proyecto, importación CSV, medidas escalares (`SUM`, `DIVIDE`), consultas por dimensión, exportación CSV/PDF |
| [02. Esquema en estrella de ventas y productos con la CLI](02-sales-star-schema-cli/) | Intermedio | `ravel` | Relaciones 1:N, `RELATED`, `SUMX`, `CALCULATE`, `DIVIDE`, evaluación agrupada |
| [03. Preparación de datos ETL con la CLI](03-etl-data-preparation-cli/) | Intermedio | `etl-cli`, `prisma-cli`, `etl-transform` | Tuberías Parquet, Power Query M (`let`/`in`, `Table.SelectRows`, `Table.AddColumn`, `Table.Group`), JSON `TransformOp` |
| [04. Analítica de inventario y RR. HH. con la CLI](04-inventory-and-hr-analytics-cli/) | Intermedio / Avanzado | `prisma-cli` | Alertas condicionales (`IF`, `COUNTROWS`, `FILTER`), coerción de `BLANK`, `CALCULATE`, `AVERAGEX`, `DATEDIFF` |
| [05. Series temporales y consultas DAX con la CLI](05-time-series-and-dax-cli/) | Avanzado | `etl-cli`, `ravel --query` | Fechas tipadas en Parquet, `DEFINE`, `MEASURE`, `VAR`, `EVALUATE`, `SUMMARIZECOLUMNS`, `DATE`, `EOMONTH`, `ORDER BY` |

```mermaid
flowchart LR
    C1["01. CLI Primer proyecto"] --> C2["02. CLI Esquema estrella"]
    C2 --> C3["03. CLI ETL"]
    C3 --> C4["04. CLI Inventario y RR. HH."]
    C4 --> C5["05. CLI Series y DAX"]
```

## Conjuntos de datos

Todos los tutoriales CLI usan los conjuntos sintéticos de [`../../../datasets/`](/docs/bi/datasets/):

| Conjunto | Dominio | Filas | Usado en |
|---|---|---|---|
| [`financial_sample.csv`](/docs/bi/datasets/financial_sample.csv) | Finanzas | 12 | CLI 01, CLI 05 |
| [`products.csv`](/docs/bi/datasets/products.csv) | Ventas | 6 | CLI 02 |
| [`sales.csv`](/docs/bi/datasets/sales.csv) | Ventas | 10 | CLI 02, CLI 03 |
| [`inventory.csv`](/docs/bi/datasets/inventory.csv) | Operaciones | 8 | CLI 04 |
| [`hr_employees.csv`](/docs/bi/datasets/hr_employees.csv) | Recursos humanos | 8 | CLI 04 |

## Archivos complementarios

- [`examples/dax/basic_math.dax`](/docs/bi/examples/dax/basic_math.dax): expresión DAX escalar independiente para `ravel`.
- [`examples/dax/financial_measures.dax`](/docs/bi/examples/dax/financial_measures.dax): consulta `DEFINE / EVALUATE` multimedida para `ravel --query`.
- [`examples/m/sales_cleanup.pq`](/docs/bi/examples/m/sales_cleanup.pq): script de Power Query M para el evaluador M de `etl-transform`.
- [`examples/cli/prisma_financial_workflow.sh`](/docs/bi/examples/cli/prisma_financial_workflow.sh): flujo de shell completo para el tutorial CLI 01.

## Referencia relacionada

- [Referencia para Desarrolladores](../)
- [Resumen de CLI](../cli/)
- [Referencia de prisma-cli](../cli/prisma-cli/)
- [Registro de Comandos](../command-registry/)
- [Resumen de MCP](../mcp/)
