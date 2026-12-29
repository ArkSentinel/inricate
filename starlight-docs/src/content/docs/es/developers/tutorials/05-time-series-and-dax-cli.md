---
title: "CLI: 05. Series temporales y consultas DAX"
description: Tutorial avanzado que ejecuta consultas DEFINE, MEASURE, VAR, EVALUATE, SUMMARIZECOLUMNS, ORDER BY, DATE y EOMONTH en Ravel sobre fechas tipadas en Parquet.
sidebar:
  label: "CLI: 05. Series temporales y DAX"
---

> **Tutorial para desarrolladores (automatización CLI).** Esta guía usa `prisma-cli`, `ravel` y `etl-cli` desde la terminal. Para tutoriales guiados con la app macOS de Decode BI, consulta los [tutoriales de usuario](../../../tutorials/).

## Objetivo

Escribir y ejecutar consultas analíticas DAX de múltiples cláusulas usando `DEFINE`, `MEASURE`, `VAR`, `EVALUATE`, `SUMMARIZECOLUMNS`, `ORDER BY`, `DATE` y `EOMONTH` mediante `ravel --query`, preservando el tipo `Date32` de las columnas de fecha a través de la ingesta Parquet.

## Prerrequisitos

- Haber completado [04. Analítica de inventario y recursos humanos](../04-inventory-and-hr-analytics-cli/).
- Binarios compilados `etl-cli` (`./Engines/ETL/target/debug/etl-cli`) y `ravel` (`./Engines/Ravel/target/debug/ravel`).
- Directorio temporal de trabajo como `/tmp/tutorial-05`.

## Datos utilizados

Este tutorial utiliza [`../../datasets/financial_sample.csv`](/docs/bi/datasets/financial_sample.csv) (12 filas mensuales desde `2025-01-01` hasta `2025-06-01`), convertido a Parquet para que `Date` se almacene como `Date32` de Arrow y Ravel lo cargue como `DataType::Date`.

> **¿Por qué convertir primero a Parquet?** `ravel --add-table` (el cargador CSV simple) infiere fechas ISO sin formato explícito como `2025-01-01` en forma de `Text`, mientras que `etl-cli` infiere las fechas ISO como `Date32` de Arrow y escribe Parquet tipado. Al cargar ese archivo Parquet con `ravel --add-parquet-table`, `Date` queda vinculado al tipo nativo `Date` de Ravel, habilitando `DATE(...)`, `EOMONTH(...)` y predicados de rango (`>=`, `<=`).

## Instrucciones paso a paso

### Paso 1: Convertir `financial_sample.csv` a Parquet tipado y crear el proyecto

```sh
rm -rf /tmp/tutorial-05 && mkdir -p /tmp/tutorial-05

./Engines/ETL/target/debug/etl-cli \
  Documentation/datasets/financial_sample.csv \
  /tmp/tutorial-05/financials.parquet

./Engines/Ravel/target/debug/ravel --create-project \
  Documentation/datasets/sales.csv \
  Documentation/datasets/products.csv \
  ProductID ProductID \
  "Total Revenue" "SUM(Fact[Amount])" \
  /tmp/tutorial-05/base.rvpm

./Engines/Ravel/target/debug/ravel --add-parquet-table \
  /tmp/tutorial-05/base.rvpm \
  /tmp/tutorial-05/financials.parquet \
  FinPQ \
  /tmp/tutorial-05/ts.rvpm
```

### Paso 2: Consultar límites trimestrales con `DEFINE VAR`, `DATE` y `EOMONTH`

Ejecuta una consulta `DEFINE ... EVALUATE ROW(...)` que calcula las ventas del primer trimestre (`2025-01-01` a `2025-03-31`) frente al segundo trimestre (`2025-04-01` a `2025-06-30`) y el crecimiento intertrimestral:

```sh
./Engines/Ravel/target/debug/ravel --query /tmp/tutorial-05/ts.rvpm '
DEFINE
    MEASURE FinPQ[Total Sales] = SUM(FinPQ[GrossSales])
    MEASURE FinPQ[Total Profit] = SUM(FinPQ[Profit])
    MEASURE FinPQ[Q1 Sales] =
        CALCULATE(
            [Total Sales],
            FinPQ[Date] >= DATE(2025, 1, 1),
            FinPQ[Date] <= EOMONTH(DATE(2025, 3, 1), 0)
        )
    MEASURE FinPQ[Q2 Sales] =
        CALCULATE(
            [Total Sales],
            FinPQ[Date] >= DATE(2025, 4, 1),
            FinPQ[Date] <= EOMONTH(DATE(2025, 6, 1), 0)
        )
    VAR BaselineDate = DATE(2025, 1, 1)
    VAR Q1End = EOMONTH(BaselineDate, 2)
EVALUATE
    ROW(
        "Q1End", Q1End,
        "Q1Sales", [Q1 Sales],
        "Q2Sales", [Q2 Sales],
        "Growth", DIVIDE([Q2 Sales] - [Q1 Sales], [Q1 Sales])
    )
'
```

### Paso 3: Agregación mensual con `SUMMARIZECOLUMNS` y `ORDER BY`

Agrega ventas, beneficio y margen mensuales ordenados cronológicamente:

```sh
./Engines/Ravel/target/debug/ravel --query /tmp/tutorial-05/ts.rvpm '
DEFINE
    MEASURE FinPQ[Total Sales] = SUM(FinPQ[GrossSales])
    MEASURE FinPQ[Total Profit] = SUM(FinPQ[Profit])
    MEASURE FinPQ[Margin] = DIVIDE([Total Profit], [Total Sales])
EVALUATE
    SUMMARIZECOLUMNS(
        FinPQ[Date],
        "Sales", [Total Sales],
        "Profit", [Total Profit],
        "Margin", [Margin]
    )
ORDER BY FinPQ[Date] ASC
'
```

### Paso 4: Comparación trimestral por segmento ordenada descendentemente

Ejecuta la consulta complementaria [`examples/dax/financial_measures.dax`](/docs/bi/examples/dax/financial_measures.dax), que resume Q1, Q2 y el crecimiento QoQ por `FinPQ[Segment]` ordenando de forma descendente por `[TotalSales]`:

```sh
./Engines/Ravel/target/debug/ravel --query \
  /tmp/tutorial-05/ts.rvpm \
  "$(cat Documentation/examples/dax/financial_measures.dax)"
```

## Expresiones DAX

```dax
DEFINE
    MEASURE FinPQ[Total Sales] = SUM(FinPQ[GrossSales])
    MEASURE FinPQ[Total Profit] = SUM(FinPQ[Profit])
    MEASURE FinPQ[Profit Margin] = DIVIDE([Total Profit], [Total Sales])
    MEASURE FinPQ[Q1 Sales] =
        CALCULATE(
            [Total Sales],
            FinPQ[Date] >= DATE(2025, 1, 1),
            FinPQ[Date] <= EOMONTH(DATE(2025, 3, 1), 0)
        )
    MEASURE FinPQ[Q2 Sales] =
        CALCULATE(
            [Total Sales],
            FinPQ[Date] >= DATE(2025, 4, 1),
            FinPQ[Date] <= EOMONTH(DATE(2025, 6, 1), 0)
        )
    MEASURE FinPQ[QoQ Growth] = DIVIDE([Q2 Sales] - [Q1 Sales], [Q1 Sales])
EVALUATE
    SUMMARIZECOLUMNS(
        FinPQ[Segment],
        "TotalSales", [Total Sales],
        "TotalProfit", [Total Profit],
        "ProfitMargin", [Profit Margin],
        "Q1Sales", [Q1 Sales],
        "Q2Sales", [Q2 Sales],
        "QoQGrowth", [QoQ Growth]
    )
ORDER BY [TotalSales] DESC
```

## Resultados esperados

### Consulta 1: Resumen `ROW` con `Q1End`, `Q1Sales`, `Q2Sales` y `Growth`

```text
Q1End	Q1Sales	Q2Sales	Growth
2025-03-31	18450	26550	0.43902439024390244
```

### Consulta 2: `SUMMARIZECOLUMNS` mensual ordenado por `FinPQ[Date] ASC`

```text
Date	Sales	Profit	Margin
2025-01-01	5000	2500	0.5
2025-02-01	9250	2250	0.24324324324324326
2025-03-01	4200	1400	0.3333333333333333
2025-04-01	9300	2400	0.25806451612903225
2025-05-01	6100	2500	0.4098360655737705
2025-06-01	11150	2550	0.22869955156950672
```

### Consulta 3: `financial_measures.dax` ordenado por `[TotalSales] DESC`

```text
Segment	TotalSales	TotalProfit	ProfitMargin	Q1Sales	Q2Sales	QoQGrowth
Enterprise	22500	4500	0.2	6250	16250	1.6
Government	9600	4500	0.46875	6800	2800	-0.5882352941176471
Midmarket	7200	2700	0.375	3000	4200	0.4
Small Business	5700	1900	0.3333333333333333	2400	3300	0.375
```

## Explicación de los resultados

- **`EOMONTH(start_date, months)`**: Con `BaselineDate = DATE(2025, 1, 1)` y desplazamiento `2`, `EOMONTH` avanza dos meses hasta marzo y devuelve el último día natural `2025-03-31`. Con desplazamiento `0`, `EOMONTH(DATE(2025, 6, 1), 0)` devuelve `2025-06-30`.
- **Aislamiento de definiciones en `DEFINE`**: Las medidas y variables declaradas en `DEFINE` existen únicamente durante la ejecución de esa consulta y no modifican el modelo guardado en `.rvpm`.
- **`SUMMARIZECOLUMNS` + `ORDER BY`**: `SUMMARIZECOLUMNS` construye el dominio de agrupación sobre `FinPQ[Date]` o `FinPQ[Segment]`, evalúa cada columna extendida en el contexto de fila resultante y `ORDER BY` ordena la tabla materializada antes de imprimirla. Observa que `Enterprise` creció `+160%` (`6250` -> `16250`), mientras que `Government` se contrajo `-58.82%` (`6800` -> `2800`).

## Errores comunes

1. **Incompatibilidad de tipos en filtros de fecha sobre CSV simples**: Ejecutar `FinPQ[Date] >= DATE(2025, 1, 1)` sobre una tabla importada con `ravel --add-table` (CSV simple) falla con `filter type does not match ...` porque el CSV simple carga las fechas como `Text`. Convierte a Parquet con `etl-cli` e importa mediante `--add-parquet-table` (o usa `Table::from_csv_typed` en Rust).
2. **Usar `DATESBETWEEN`, `TOTALYTD` o `SAMEPERIODLASTYEAR` sin tabla de fechas marcada**: Ravel exige metadatos explícitos de tabla de fechas (`Model::mark_date_table`) para las funciones integradas de inteligencia temporal; invocarlas sobre una tabla sin marcar falla con `time-intelligence functions require a date table marked with Model::mark_date_table`. Usa límites explícitos `DATE` / `EOMONTH` en `CALCULATE` para consultas ad hoc, o marca la tabla de fechas mediante la API Rust o los ajustes del modelo en Prisma.
3. **Ordenar por alias de expresión frente a nombre de columna**: En `ORDER BY`, referencia una columna de agrupación existente (`FinPQ[Date]`) o un alias de columna de salida entre corchetes (`[TotalSales]`).

## Ejercicios adicionales

1. Modifica la Consulta 2 para agrupar por `FinPQ[Country]` en lugar de `FinPQ[Date]` y ordena por `[Margin] DESC`. Verifica que `Germany` suma `13550` en ventas y `4150` en beneficio (`0.306273...` de margen).
2. Añade `DEFINE TABLE Dates = CALENDAR(DATE(2025, 1, 1), DATE(2025, 6, 30))` y evalúa `ROW("CalendarDays", COUNTROWS(Dates))` para comprobar los `181` días del primer semestre de 2025.
3. Combina `DEFINE VAR` con un filtro por umbral: declara `VAR MinSale = 5000` y evalúa `FILTER(FinPQ, FinPQ[GrossSales] >= MinSale) ORDER BY FinPQ[GrossSales] DESC` (3 filas: `8750`, `7500`, `6250`).

Volver al [Resumen de tutoriales](../).
