---
title: "CLI: 01. Primer proyecto: muestra financiera"
description: Tutorial para principiantes que crea un proyecto Prisma desde financial_sample.csv, añade medidas DAX, consulta por segmento y exporta CSV y PDF.
sidebar:
  label: "CLI: 01. Primer proyecto (Finanzas)"
---

> **Tutorial para desarrolladores (automatización CLI).** Esta guía usa `prisma-cli`, `ravel` y `etl-cli` desde la terminal. Para tutoriales guiados con la app macOS de Decode BI, consulta los [tutoriales de usuario](../../../tutorials/).

## Objetivo

Crear tu primer proyecto de Prisma desde la línea de comandos usando `prisma-cli`, importar un conjunto de datos CSV, definir medidas DAX financieras fundamentales (`Total Sales`, `Total Profit`, `Profit Margin`), evaluar dichas medidas de forma global y por segmento de negocio, y exportar los resultados a CSV y PDF.

## Prerrequisitos

- Directorio de trabajo situado en la raíz del espacio de trabajo (`inricate/`).
- Binario `prisma-cli` compilado en `./Applications/Prisma/target/debug/prisma-cli` (o disponible en `PATH`).
- Permiso de escritura en un directorio temporal como `/tmp/tutorial-01`.

## Datos utilizados

Este tutorial utiliza [`../../datasets/financial_sample.csv`](/docs/bi/datasets/financial_sample.csv) (12 filas, 8 columnas que cubren de enero a junio de 2025 entre cuatro segmentos y cuatro países):

| Columna | Tipo | Valor de ejemplo |
|---|---|---|
| `Segment` | Texto | `Government` |
| `Country` | Texto | `Canada` |
| `Product` | Texto | `Velo` |
| `Date` | Fecha | `2025-01-01` |
| `UnitsSold` | Numérico | `100` |
| `GrossSales` | Numérico | `2000.00` |
| `COGS` | Numérico | `1000.00` |
| `Profit` | Numérico | `1000.00` |

## Instrucciones paso a paso

### Paso 1: Inicializar el proyecto

Crea un espacio de trabajo limpio e inicializa un nuevo paquete de proyecto Prisma:

```sh
rm -rf /tmp/tutorial-01 && mkdir -p /tmp/tutorial-01
./Applications/Prisma/target/debug/prisma-cli project init /tmp/tutorial-01/fin_proj --name "Financial Analysis"
```

Salida esperada:

```text
initialized /tmp/tutorial-01/fin_proj
```

### Paso 2: Importar el conjunto de datos CSV

Importa `financial_sample.csv` en una tabla llamada `Financials`:

```sh
./Applications/Prisma/target/debug/prisma-cli import /tmp/tutorial-01/fin_proj csv Documentation/datasets/financial_sample.csv --table Financials
```

Salida esperada:

```text
imported Financials (12 rows)
```

### Paso 3: Definir y evaluar las medidas principales

`prisma-cli query` acepta `--formula` junto con `--measure`. Cuando la medida nombrada aún no existe en el modelo semántico, `prisma-cli` la registra, guarda el proyecto y la evalúa de inmediato.

```sh
./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-01/fin_proj \
  --formula "SUM(Financials[GrossSales])" \
  --measure "Total Sales" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-01/fin_proj \
  --formula "SUM(Financials[Profit])" \
  --measure "Total Profit" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-01/fin_proj \
  --formula "DIVIDE([Total Profit], [Total Sales])" \
  --measure "Profit Margin" \
  --json
```

### Paso 4: Segmentar las medidas por `Segment`

Una vez guardadas las medidas en el modelo, evalúalas por `Financials[Segment]` mediante `--dimension`:

```sh
./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-01/fin_proj \
  --measure "Total Sales" \
  --dimension "Financials[Segment]" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-01/fin_proj \
  --measure "Profit Margin" \
  --dimension "Financials[Segment]" \
  --json
```

### Paso 5: Exportar datos de tabla (CSV) y página del informe (PDF)

Exporta la tabla `Financials` a CSV y renderiza la página predeterminada del informe (`page-1`) a PDF:

```sh
./Applications/Prisma/target/debug/prisma-cli export /tmp/tutorial-01/fin_proj \
  --format csv \
  --table Financials \
  --out /tmp/tutorial-01/financials_out.csv

./Applications/Prisma/target/debug/prisma-cli export /tmp/tutorial-01/fin_proj \
  --format pdf \
  --out /tmp/tutorial-01/report.pdf
```

También puedes inspeccionar los metadatos resultantes del proyecto en cualquier momento:

```sh
./Applications/Prisma/target/debug/prisma-cli project info /tmp/tutorial-01/fin_proj --json
```

Para ejecutar una versión automatizada en un solo script de estos pasos, ejecuta [`examples/cli/prisma_financial_workflow.sh`](/docs/bi/examples/cli/prisma_financial_workflow.sh).

## Expresiones DAX

```dax
Total Sales = SUM(Financials[GrossSales])

Total Profit = SUM(Financials[Profit])

Profit Margin = DIVIDE([Total Profit], [Total Sales])
```

## Resultados esperados

### Totales globales

| Medida | Valor JSON | Con formato |
|---|---|---|
| `Total Sales` | `45000` | `45,000.00` |
| `Total Profit` | `13600` | `13,600.00` |
| `Profit Margin` | `0.3022222222222222` | `30.22%` |

### Desglose por `Financials[Segment]`

| Segment | `Total Sales` | `Total Profit` | `Profit Margin` |
|---|---:|---:|---:|
| `Enterprise` | `22500` | `4500` | `0.2` (20.00%) |
| `Government` | `9600` | `4500` | `0.46875` (46.88%) |
| `Midmarket` | `7200` | `2700` | `0.375` (37.50%) |
| `Small Business` | `5700` | `1900` | `0.3333333333333333` (33.33%) |

### Archivos exportados

- `/tmp/tutorial-01/financials_out.csv` contiene las 12 filas de `Financials`.
- `/tmp/tutorial-01/report.pdf` se genera para la página predeterminada `page-1` del proyecto.

## Explicación de los resultados

- `SUM(Financials[GrossSales])` agrega las 12 filas (`2000 + 3000 + 3000 + 6250 + 2400 + 1800 + 1800 + 7500 + 3300 + 2800 + 2400 + 8750 = 45000`).
- `SUM(Financials[Profit])` agrega el beneficio de esas mismas 12 filas (`13600`).
- `DIVIDE([Total Profit], [Total Sales])` divide de forma segura el beneficio entre las ventas (`13600 / 45000 = 0.302222...`) y devuelve `BLANK()` en lugar de un error si el denominador llegara a ser cero.
- Cuando se pasa `--dimension "Financials[Segment]"`, Ravel crea un contexto de filtro para cada valor distinto del segmento antes de evaluar `[Total Sales]` y `[Profit Margin]`. Observa que `Enterprise` genera la mitad de los ingresos totales (`22500` de `45000`), mientras que `Government` ofrece el mayor margen de beneficio (`46.875%`).

## Errores comunes

1. **Sobrescribir una exportación existente sin `--overwrite`**: Ejecutar `prisma-cli export` hacia una ruta que ya existe falla con `output file ... already exists; pass --overwrite to replace it`. Añade `--overwrite` al repetir exportaciones.
2. **Omitir `--table` al exportar CSV**: Ejecutar `prisma-cli export ... --format csv --out file.csv` sin `--table <name>` o `--visual <id>` falla con `csv export requires --table <name> or --visual <id>`.
3. **Referenciar una medida antes de crearla**: Usar `--measure "Profit Margin"` sin haberla creado previamente con `--formula` falla con `unknown measure`.
4. **Sintaxis de dimensión mal formada**: `--dimension` exige el formato `Table[Column]` (por ejemplo `Financials[Segment]`). Pasar únicamente `Segment` falla con `dimension must be Table[Column]`.

## Ejercicios adicionales

1. Segmenta `Total Sales` y `Total Profit` por `Financials[Country]` usando `--dimension "Financials[Country]"`. Verifica que `Canada` suma `15750` en ventas y `4750` en beneficio.
2. Añade la medida `Total COGS = SUM(Financials[COGS])` y verifica que `[Total Sales] - [Total COGS]` equivale a `[Total Profit]` (`31400` de COGS).
3. Crea una instantánea (snapshot) CAS del proyecto con `prisma-cli snapshot /tmp/tutorial-01/fin_proj --message "Baseline financial model" --json`.

Siguiente tutorial: [02. Esquema en estrella de ventas y productos](../02-sales-star-schema-cli/).
