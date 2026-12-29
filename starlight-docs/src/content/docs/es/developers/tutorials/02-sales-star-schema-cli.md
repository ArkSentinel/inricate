---
title: "CLI: 02. Esquema en estrella de ventas y productos"
description: Tutorial intermedio que construye un esquema en estrella 1:N con products.csv y sales.csv en Ravel usando RELATED, SUMX, CALCULATE, DIVIDE y consultas agrupadas.
sidebar:
  label: "CLI: 02. Esquema en estrella"
---

> **Tutorial para desarrolladores (automatización CLI).** Esta guía usa `prisma-cli`, `ravel` y `etl-cli` desde la terminal. Para tutoriales guiados con la app macOS de Decode BI, consulta los [tutoriales de usuario](../../../tutorials/).

## Objetivo

Construir un esquema en estrella de dos tablas conectando una tabla de hechos de ventas (`sales.csv`) con una tabla de dimensión de productos (`products.csv`) mediante una relación `1:N`, escribir y verificar medidas DAX con `RELATED`, `SUMX`, `CALCULATE` y `DIVIDE`, y agrupar los resultados por categoría de producto.

## Prerrequisitos

- Haber completado [01. Primer proyecto: muestra financiera](../01-first-project-cli/).
- Binario `ravel` compilado en `./Engines/Ravel/target/debug/ravel`.
- Directorio temporal de trabajo como `/tmp/tutorial-02`.

## Datos utilizados

Este tutorial emplea dos archivos CSV de [`../../datasets/`](/docs/bi/datasets/):

1. [`../../datasets/products.csv`](/docs/bi/datasets/products.csv) (6 filas — tabla de dimensión en el lado `1`):
   - Columnas: `ProductID`, `ProductName`, `Category`, `UnitPrice`
   - Categorías: `Electronics` (Laptop Pro `1200.00`, 4K Monitor `450.00`), `Accessories` (Wireless Mouse `25.00`, Mechanical Keyboard `120.00`, USB-C Hub `45.00`), `Furniture` (Standing Desk `600.00`).
2. [`../../datasets/sales.csv`](/docs/bi/datasets/sales.csv) (10 filas — tabla de hechos en el lado `N`):
   - Columnas: `SaleID`, `OrderDate`, `ProductID`, `Quantity`, `Discount`, `Amount`

```mermaid
erDiagram
    PRODUCTS ||--o{ SALES : "1:N sobre ProductID"
    PRODUCTS {
        int ProductID
        string ProductName
        string Category
        number UnitPrice
    }
    SALES {
        int SaleID
        date OrderDate
        int ProductID
        int Quantity
        number Discount
        number Amount
    }
```

> **Nota sobre los nombres de tabla en CLI:** `ravel --create-project <facts.csv> <lookup.csv> ...` asigna internamente el nombre `Fact` al primer CSV (`sales.csv`) y `Lookup` al segundo CSV (`products.csv`). Al construir un modelo en Prisma Studio o mediante la API de Rust (`Table::from_csv_path("Sales", ...)` y `Table::from_csv_path("Products", ...)`), puedes asignar directamente los nombres de dominio explícitos. Los comandos CLI mostrados a continuación usan `Fact` y `Lookup` para que puedan ejecutarse tal cual.

## Instrucciones paso a paso

### Paso 1: Crear el proyecto en esquema en estrella

Crea `/tmp/tutorial-02` e inicializa un proyecto `.rvpm` enlazando `sales.csv` (`Fact`) con `products.csv` (`Lookup`) a través de `ProductID`:

```sh
rm -rf /tmp/tutorial-02 && mkdir -p /tmp/tutorial-02
./Engines/Ravel/target/debug/ravel --create-project \
  Documentation/datasets/sales.csv \
  Documentation/datasets/products.csv \
  ProductID ProductID \
  "Total Revenue" "SUM(Fact[Amount])" \
  /tmp/tutorial-02/v1.rvpm
```

Verifica la medida base:

```sh
./Engines/Ravel/target/debug/ravel --query-project /tmp/tutorial-02/v1.rvpm "Total Revenue"
```

### Paso 2: Añadir medidas con `RELATED`, `SUMX`, `DIVIDE` y `CALCULATE`

`ravel --add-measure` escribe un nuevo archivo `.rvpm` de salida y rechaza sobrescribir un archivo existente. Incrementa el nombre de versión (`v2.rvpm` hasta `v5.rvpm`) en cada paso:

```sh
./Engines/Ravel/target/debug/ravel --add-measure \
  /tmp/tutorial-02/v1.rvpm \
  "Gross List Value" \
  "SUMX(Fact, Fact[Quantity] * RELATED(Lookup[UnitPrice]))" \
  /tmp/tutorial-02/v2.rvpm

./Engines/Ravel/target/debug/ravel --add-measure \
  /tmp/tutorial-02/v2.rvpm \
  "Discount Savings" \
  "[Gross List Value] - [Total Revenue]" \
  /tmp/tutorial-02/v3.rvpm

./Engines/Ravel/target/debug/ravel --add-measure \
  /tmp/tutorial-02/v3.rvpm \
  "Discount Rate" \
  "DIVIDE([Discount Savings], [Gross List Value])" \
  /tmp/tutorial-02/v4.rvpm

./Engines/Ravel/target/debug/ravel --add-measure \
  /tmp/tutorial-02/v4.rvpm \
  "Electronics Revenue" \
  'CALCULATE([Total Revenue], Lookup[Category] = "Electronics")' \
  /tmp/tutorial-02/v5.rvpm
```

### Paso 3: Evaluar las medidas escalares

```sh
./Engines/Ravel/target/debug/ravel --query-project /tmp/tutorial-02/v5.rvpm "Total Revenue"
./Engines/Ravel/target/debug/ravel --query-project /tmp/tutorial-02/v5.rvpm "Gross List Value"
./Engines/Ravel/target/debug/ravel --query-project /tmp/tutorial-02/v5.rvpm "Discount Savings"
./Engines/Ravel/target/debug/ravel --query-project /tmp/tutorial-02/v5.rvpm "Discount Rate"
./Engines/Ravel/target/debug/ravel --query-project /tmp/tutorial-02/v5.rvpm "Electronics Revenue"
```

### Paso 4: Agrupar medidas por `Lookup[Category]`

Usa `--group-project` para evaluar varias medidas agrupadas por `Lookup[Category]`:

```sh
./Engines/Ravel/target/debug/ravel --group-project \
  /tmp/tutorial-02/v5.rvpm \
  Lookup Category \
  "Total Revenue,Gross List Value,Discount Savings,Discount Rate"
```

## Expresiones DAX

```dax
Total Revenue = SUM(Fact[Amount])

Gross List Value = SUMX(Fact, Fact[Quantity] * RELATED(Lookup[UnitPrice]))

Discount Savings = [Gross List Value] - [Total Revenue]

Discount Rate = DIVIDE([Discount Savings], [Gross List Value])

Electronics Revenue = CALCULATE([Total Revenue], Lookup[Category] = "Electronics")
```

## Resultados esperados

### Evaluaciones escalares

| Medida | Salida |
|---|---|
| `Total Revenue` | `7067.5` |
| `Gross List Value` | `7305` |
| `Discount Savings` | `237.5` |
| `Discount Rate` | `0.0325119780971937` |
| `Electronics Revenue` | `4845` |

### Agrupado por `Lookup[Category]`

Salida directa del CLI:

```text
String("Electronics")	Number(4845.0)	Number(4950.0)	Number(105.0)	Number(0.021212121212121213)
String("Accessories")	Number(1142.5)	Number(1155.0)	Number(12.5)	Number(0.010822510822510822)
String("Furniture")	Number(1080.0)	Number(1200.0)	Number(120.0)	Number(0.1)
```

Resumen con formato:

| Categoría | `Total Revenue` | `Gross List Value` | `Discount Savings` | `Discount Rate` |
|---|---:|---:|---:|---:|
| `Electronics` | `4845.0` | `4950.0` | `105.0` | `2.12%` |
| `Accessories` | `1142.5` | `1155.0` | `12.5` | `1.08%` |
| `Furniture` | `1080.0` | `1200.0` | `120.0` | `10.00%` |

## Explicación de los resultados

- **Recorrido del contexto de fila con `SUMX` + `RELATED`**: `SUMX` itera fila a fila sobre `Fact` (`sales.csv`). Dentro de ese contexto de fila, `RELATED(Lookup[UnitPrice])` sigue la dirección `N:1` de la relación desde `Fact[ProductID]` hacia `Lookup[ProductID]` para obtener el precio de lista del producto. Por ejemplo, `SaleID = 102` tiene `Quantity = 5` y `ProductID = 2` (`UnitPrice = 25.00`), lo que da `125.00` de valor de lista frente a `112.50` de `Amount` facturado (`12.50` de descuento).
- **Propagación de filtros de `Lookup` a `Fact`**: Al agrupar por `Lookup[Category]`, la relación `1:N` propaga el filtro de categoría desde `Lookup` hacia `Fact`.
- **Sobrescritura de filtro con `CALCULATE`**: `Electronics Revenue` aplica `Lookup[Category] = "Electronics"` dentro del contexto de filtro, devolviendo `4845`.

## Errores comunes

1. **Pasar la misma ruta como entrada y salida a `ravel --add-measure`**: Ravel rechaza sobrescribir archivos `.rvpm` existentes (`File exists (os error 17)`). Especifica siempre una ruta de salida nueva (`v2.rvpm`, `v3.rvpm`, etc.).
2. **Invertir el orden de `facts` y `lookup` en `--create-project`**: Pasar `products.csv` primero y `sales.csv` después coloca el lado `1` como `Fact` y el lado `N` como `Lookup`, impidiendo que `RELATED` funcione (ya que solo navega del lado `N` al lado `1`) y provocando errores de cardinalidad si existen claves repetidas en el lado erróneo.
3. **Incompatibilidad de tipos en las claves de relación**: Ambas columnas de enlace deben compartir un tipo compatible (`ProductID` entero en ambos lados).

## Ejercicios adicionales

1. Añade la medida `Total Units = SUM(Fact[Quantity])` y ejecuta `--group-project` por `Lookup[Category]` para confirmar `Electronics = 6`, `Accessories = 22` y `Furniture = 2`.
2. Filtra `--query-project` directamente desde el CLI usando los argumentos opcionales de filtro:
   ```sh
   ./Engines/Ravel/target/debug/ravel --query-project /tmp/tutorial-02/v5.rvpm "Total Revenue" Lookup Category '"Furniture"'
   ```
   Verifica que la salida es `1080`.
3. Añade la medida `Avg Order Value = DIVIDE([Total Revenue], COUNTROWS(Fact))` y compárala entre categorías.

Siguiente tutorial: [03. Preparación de datos con ETL](../03-etl-data-preparation-cli/).
