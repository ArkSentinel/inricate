---
title: "CLI: 04. Analítica de inventario y recursos humanos"
description: Tutorial intermedio/avanzado que analiza alertas de reposición de inventario (IF, COUNTROWS, FILTER) y plantilla, salario y antigüedad en RR. HH. (CALCULATE, AVERAGEX, DATEDIFF).
sidebar:
  label: "CLI: 04. Inventario y RR. HH."
---

> **Tutorial para desarrolladores (automatización CLI).** Esta guía usa `prisma-cli`, `ravel` y `etl-cli` desde la terminal. Para tutoriales guiados con la app macOS de Decode BI, consulta los [tutoriales de usuario](../../../tutorials/).

## Objetivo

Aplicar lógica condicional DAX, agregaciones iteradoras, predicados de filtro con `CALCULATE` y cálculos de diferencia de fechas en dos dominios operativos dentro de un único proyecto Prisma:

1. **Inventario de almacenes**: calcular la valoración del stock, contar los SKU por debajo del punto de reposición, gestionar valores `BLANK` limpiamente y generar estados de alerta usando `IF`, `SUMX`, `COUNTROWS` y `FILTER`.
2. **Recursos humanos**: calcular la plantilla activa, el salario medio activo y la antigüedad en años y días usando `CALCULATE`, `AVERAGE`, `AVERAGEX`, `DATEDIFF` y `DATE`.

## Prerrequisitos

- Haber completado [03. Preparación de datos con ETL](../03-etl-data-preparation-cli/).
- Binario `prisma-cli` compilado en `./Applications/Prisma/target/debug/prisma-cli`.
- Directorio temporal de trabajo como `/tmp/tutorial-04`.

## Datos utilizados

Este tutorial importa dos conjuntos de datos desde [`../../datasets/`](/docs/bi/datasets/) en un mismo proyecto Prisma:

1. [`../../datasets/inventory.csv`](/docs/bi/datasets/inventory.csv) (8 filas): `Warehouse`, `SKU`, `OnHand`, `ReorderPoint`, `UnitCost`.
2. [`../../datasets/hr_employees.csv`](/docs/bi/datasets/hr_employees.csv) (8 filas): `EmpID`, `Department`, `HireDate`, `Salary`, `Active`.

## Instrucciones paso a paso

### Paso 1: Inicializar el proyecto e importar ambos conjuntos de datos

```sh
rm -rf /tmp/tutorial-04 && mkdir -p /tmp/tutorial-04
./Applications/Prisma/target/debug/prisma-cli project init /tmp/tutorial-04/ops_proj --name "Operations and HR"
./Applications/Prisma/target/debug/prisma-cli import /tmp/tutorial-04/ops_proj csv Documentation/datasets/inventory.csv --table Inventory
./Applications/Prisma/target/debug/prisma-cli import /tmp/tutorial-04/ops_proj csv Documentation/datasets/hr_employees.csv --table Employees
```

### Paso 2: Crear medidas de reposición de inventario

```sh
./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula "SUM(Inventory[OnHand])" \
  --measure "Total Units On Hand" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula "SUMX(Inventory, Inventory[OnHand] * Inventory[UnitCost])" \
  --measure "Inventory Value" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula "COUNTROWS(FILTER(Inventory, Inventory[OnHand] < Inventory[ReorderPoint]))" \
  --measure "SKUs Below Reorder" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula 'IF([SKUs Below Reorder] > 0, "REORDER REQUIRED", "OK")' \
  --measure "Reorder Status" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula "SUMX(FILTER(Inventory, Inventory[OnHand] < Inventory[ReorderPoint]), (Inventory[ReorderPoint] - Inventory[OnHand]) * Inventory[UnitCost])" \
  --measure "Reorder Replenishment Cost" \
  --json
```

Segmenta las alertas de inventario por `Inventory[Warehouse]`:

```sh
./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --measure "SKUs Below Reorder" \
  --dimension "Inventory[Warehouse]" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --measure "Reorder Status" \
  --dimension "Inventory[Warehouse]" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --measure "Reorder Replenishment Cost" \
  --dimension "Inventory[Warehouse]" \
  --json
```

### Paso 3: Crear medidas de plantilla, salario y antigüedad en RR. HH.

Evalúa las métricas de empleados activos con fecha de corte `2025-12-31`:

```sh
./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula "CALCULATE(COUNTROWS(Employees), Employees[Active] = TRUE())" \
  --measure "Active Headcount" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula "CALCULATE(AVERAGE(Employees[Salary]), Employees[Active] = TRUE())" \
  --measure "Avg Active Salary" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula "AVERAGEX(FILTER(Employees, Employees[Active] = TRUE()), DATEDIFF(Employees[HireDate], DATE(2025, 12, 31), YEAR))" \
  --measure "Avg Tenure Years" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --formula "AVERAGEX(FILTER(Employees, Employees[Active] = TRUE()), DATEDIFF(Employees[HireDate], DATE(2025, 12, 31), DAY))" \
  --measure "Avg Tenure Days" \
  --json
```

Segmenta las métricas de RR. HH. por `Employees[Department]`:

```sh
./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --measure "Active Headcount" \
  --dimension "Employees[Department]" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --measure "Avg Active Salary" \
  --dimension "Employees[Department]" \
  --json

./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-04/ops_proj \
  --measure "Avg Tenure Years" \
  --dimension "Employees[Department]" \
  --json
```

## Expresiones DAX

```dax
// Medidas de inventario
Total Units On Hand = SUM(Inventory[OnHand])

Inventory Value = SUMX(Inventory, Inventory[OnHand] * Inventory[UnitCost])

SKUs Below Reorder =
COUNTROWS(FILTER(Inventory, Inventory[OnHand] < Inventory[ReorderPoint]))

Reorder Status = IF([SKUs Below Reorder] > 0, "REORDER REQUIRED", "OK")

Reorder Replenishment Cost =
SUMX(
    FILTER(Inventory, Inventory[OnHand] < Inventory[ReorderPoint]),
    (Inventory[ReorderPoint] - Inventory[OnHand]) * Inventory[UnitCost]
)

// Medidas de recursos humanos
Active Headcount = CALCULATE(COUNTROWS(Employees), Employees[Active] = TRUE())

Avg Active Salary = CALCULATE(AVERAGE(Employees[Salary]), Employees[Active] = TRUE())

Avg Tenure Years =
AVERAGEX(
    FILTER(Employees, Employees[Active] = TRUE()),
    DATEDIFF(Employees[HireDate], DATE(2025, 12, 31), YEAR)
)

Avg Tenure Days =
AVERAGEX(
    FILTER(Employees, Employees[Active] = TRUE()),
    DATEDIFF(Employees[HireDate], DATE(2025, 12, 31), DAY)
)
```

## Resultados esperados

### Inventario global y por `Inventory[Warehouse]`

Totales globales:
- `Total Units On Hand`: `195`
- `Inventory Value`: `4467.5`
- `SKUs Below Reorder`: `3`
- `Reorder Status`: `"REORDER REQUIRED"`
- `Reorder Replenishment Cost`: `1130`

Por almacén:

| Almacén | `SKUs Below Reorder` | `Reorder Status` | `Reorder Replenishment Cost` |
|---|---:|---|---:|
| `North` | `2` | `REORDER REQUIRED` | `970` |
| `South` | `BLANK` | `OK` | `BLANK` |
| `West` | `1` | `REORDER REQUIRED` | `160` |

### RR. HH. global y por `Employees[Department]`

Totales activos globales (7 de 8 empleados; `E04` en `Sales` tiene `Active = false`):
- `Active Headcount`: `7`
- `Avg Active Salary`: `81142.85714285714`
- `Avg Tenure Years`: `3.2857142857142856`
- `Avg Tenure Days`: `1415.2857142857142`

Por departamento:

| Departamento | `Active Headcount` | `Avg Active Salary` | `Avg Tenure Years` | `Avg Tenure Days` |
|---|---:|---:|---:|---:|
| `Engineering` | `3` | `91333.33333333333` | `2.3333333333333335` | `1129.3333333333333` |
| `Finance` | `2` | `79000` | `3.5` | `1544.5` |
| `Operations` | `1` | `64000` | `4` | `1553` |
| `Sales` | `1` | `72000` | `5` | `1877` |

## Explicación de los resultados

- **Por qué `South` devuelve `BLANK` en lugar de `0` en `SKUs Below Reorder`**: Los tres SKU en `South` (`SKU-100`: `30 >= 20`, `SKU-200`: `25 >= 15`, `SKU-400`: `60 >= 25`) están por encima del umbral, por lo que `FILTER(...)` devuelve una tabla vacía. En DAX, `COUNTROWS` sobre una tabla vacía devuelve `BLANK`. Dentro de `IF([SKUs Below Reorder] > 0, ...)`, `BLANK > 0` se evalúa como `FALSE`, devolviendo `"OK"`. Si necesitas un `0` explícito en lugar de `BLANK`, suma `+ 0` (`COUNTROWS(...) + 0`).
- **Desglose del coste de reposición**: `North` requiere `(15 - 12) * 40 = 120` para `SKU-200` más `(10 - 0) * 85 = 850` para `SKU-300` (`970` en total). `West` requiere `(25 - 5) * 8 = 160` para `SKU-400`.
- **Semántica de límites de año en `DATEDIFF(..., YEAR)`**: `DATEDIFF(start, end, YEAR)` cuenta los cambios de año calendario cruzados y no años fraccionarios de 365 días. Por ejemplo, `E08` contratado el `2025-01-08` tiene `DATEDIFF(2025-01-08, 2025-12-31, YEAR) = 0`, mientras que `DATEDIFF(..., DAY) = 357`. Por ello `Engineering` promedia `(4 + 3 + 0) / 3 = 2.333...` años calendario (`1129.33` días).

## Errores comunes

1. **Pasar un literal de texto `"DAY"` o `"YEAR"` a `DATEDIFF`**: En DAX, el tercer argumento de `DATEDIFF` es una palabra clave de intervalo sin comillas (`DAY`, `MONTH`, `QUARTER`, `YEAR`), no una cadena de texto. Pasar `"YEAR"` falla con `DATEDIFF interval must be the literal DAY, MONTH, QUARTER, or YEAR`.
2. **Esperar que `COUNTROWS(FILTER(...))` devuelva `0` cuando no hay coincidencias**: Como se observa en `South`, `COUNTROWS` sobre una tabla filtrada vacía devuelve `BLANK`. Añade `+ 0` cuando necesites un cero numérico en la salida o en cálculos posteriores.
3. **Olvidar `TRUE()` en predicados booleanos**: `Employees[Active]` se importa como columna booleana (`true`/`false`), por lo que debe compararse con `TRUE()` y no con `"true"`.

## Ejercicios adicionales

1. Añade `+ 0` a `SKUs Below Reorder` (`COUNTROWS(FILTER(Inventory, Inventory[OnHand] < Inventory[ReorderPoint])) + 0`) y confirma que `South` devuelve `"0"`.
2. Calcula `Total Active Payroll = CALCULATE(SUM(Employees[Salary]), Employees[Active] = TRUE())` y verifica que el total global es `568000`.
3. Calcula `Inactive Headcount = CALCULATE(COUNTROWS(Employees), Employees[Active] = FALSE())` y verifica que devuelve `1` (`Sales`).

Siguiente tutorial: [05. Series temporales y consultas DAX](../05-time-series-and-dax-cli/).
