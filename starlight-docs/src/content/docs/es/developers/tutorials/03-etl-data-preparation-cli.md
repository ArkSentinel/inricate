---
title: "CLI: 03. Preparación de datos con ETL"
description: Tutorial intermedio sobre tuberías ETL con etl-cli, lenguaje M (let/in, Table.SelectRows, Table.AddColumn, Table.Group) y JSON TransformOp en prisma-cli.
sidebar:
  label: "CLI: 03. Preparación ETL"
---

> **Tutorial para desarrolladores (automatización CLI).** Esta guía usa `prisma-cli`, `ravel` y `etl-cli` desde la terminal. Para tutoriales guiados con la app macOS de Decode BI, consulta los [tutoriales de usuario](../../../tutorials/).

## Objetivo

Limpiar, filtrar, enriquecer y agregar datos CSV crudos antes del modelado analítico mediante tres herramientas complementarias del ecosistema:

1. Transformación por lotes independiente hacia Parquet con `etl-cli`.
2. Scripts declarativos en lenguaje M de Power Query (`let ... in ...`, `Table.SelectRows`, `Table.AddColumn`, `Table.Group`) soportados por `etl-transform`.
3. Tuberías tipadas `TransformOp` en JSON aplicadas dentro de un proyecto Prisma con `prisma-cli transform`.

## Prerrequisitos

- Haber completado [02. Esquema en estrella de ventas y productos](../02-sales-star-schema-cli/).
- Binarios compilados `etl-cli` (`./Engines/ETL/target/debug/etl-cli`) y `prisma-cli` (`./Applications/Prisma/target/debug/prisma-cli`).
- Directorio temporal de trabajo como `/tmp/tutorial-03`.

## Datos utilizados

Este tutorial utiliza [`../../datasets/sales.csv`](/docs/bi/datasets/sales.csv) (10 filas, 6 columnas: `SaleID`, `OrderDate`, `ProductID`, `Quantity`, `Discount`, `Amount`).

```mermaid
flowchart LR
    CSV["sales.csv<br/>(10 filas)"] --> F["Filter<br/>Amount >= 300<br/>(6 filas)"]
    F --> P["Proyección y derivación<br/>NetPerUnit = Amount / Quantity"]
    P --> G["GroupAggregate<br/>SUM(Amount) por ProductID<br/>(4 filas)"]
    G --> PQ["Parquet / Tabla del modelo"]
```

## Instrucciones paso a paso

### Parte A: Tubería ETL independiente con `etl-cli`

Crea `/tmp/tutorial-03` y ejecuta `etl-cli` para filtrar pedidos con `Amount >= 300`, proyectar cuatro columnas, agrupar por `ProductID`, sumar `Amount` en `TotalAmount` y escribir el resultado en Parquet:

```sh
rm -rf /tmp/tutorial-03 && mkdir -p /tmp/tutorial-03
./Engines/ETL/target/debug/etl-cli \
  Documentation/datasets/sales.csv \
  /tmp/tutorial-03/sales_agg.parquet \
  --filter Amount ge 300 \
  --project SaleID,ProductID,Quantity,Amount \
  --group-by ProductID \
  --agg sum Amount TotalAmount
```

### Parte B: Equivalente en lenguaje M de Power Query

El script complementario [`examples/m/sales_cleanup.pq`](/docs/bi/examples/m/sales_cleanup.pq) expresa la misma lógica de filtrado, columna derivada y agrupación en el subconjunto de lenguaje M evaluado por `etl-transform` (`MContext::eval_script`). Observa que M utiliza enlaces perezosos `let ... in ...` y tipos de columna explícitos (`Int64.Type`, `Decimal.Type`) en `Table.Group`.

### Parte C: JSON `TransformOp` tipado con `prisma-cli transform`

Dentro de un proyecto Prisma, las tuberías de transformación se guardan como pasos tipados de la representación intermedia `TransformOp` (`etl_transform::ir::TransformOp`). Inicializa un proyecto, importa `sales.csv` y aplica tres consultas de transformación independientes:

```sh
./Applications/Prisma/target/debug/prisma-cli project init /tmp/tutorial-03/proj --name "ETL Demo"
./Applications/Prisma/target/debug/prisma-cli import /tmp/tutorial-03/proj csv Documentation/datasets/sales.csv --table sales

# 1. FilterRows: conservar pedidos con Amount >= 300.0
./Applications/Prisma/target/debug/prisma-cli transform \
  /tmp/tutorial-03/proj high_sales sales \
  '{"FilterRows":{"Ge":["Amount",{"Literal":{"Float64":300.0}}]}}' \
  --json

# 2. AddDerivedColumn: calcular NetPerUnit = Amount / Quantity
./Applications/Prisma/target/debug/prisma-cli transform \
  /tmp/tutorial-03/proj sales_with_net sales \
  '{"AddDerivedColumn":{"output":{"id":"NetPerUnit","name":"NetPerUnit"},"expr":{"Binary":{"op":"Div","left":{"Column":"Amount"},"right":{"Column":"Quantity"}}}}}' \
  --json

# 3. GroupAggregate: total de Amount por ProductID
./Applications/Prisma/target/debug/prisma-cli transform \
  /tmp/tutorial-03/proj sales_by_prod sales \
  '{"GroupAggregate":{"keys":["ProductID"],"aggs":[{"col":"Amount","func":"Sum","output":{"id":"TotalAmount","name":"TotalAmount"}}]}}' \
  --json
```

Verifica la tabla transformada `high_sales` con una consulta DAX y exporta las tablas derivadas y agrupadas a CSV:

```sh
./Applications/Prisma/target/debug/prisma-cli query /tmp/tutorial-03/proj \
  --formula "SUM(high_sales[Amount])" \
  --measure "High Sales Total" \
  --json

./Applications/Prisma/target/debug/prisma-cli export /tmp/tutorial-03/proj \
  --format csv --table sales_with_net --out /tmp/tutorial-03/sales_with_net.csv --overwrite

./Applications/Prisma/target/debug/prisma-cli export /tmp/tutorial-03/proj \
  --format csv --table sales_by_prod --out /tmp/tutorial-03/sales_by_prod.csv --overwrite
```

## Expresión en lenguaje M

```powerquery
let
    Sales = #table(
        {"SaleID", "OrderDate", "ProductID", "Quantity", "Discount", "Amount"},
        {
            {101, #date(2025, 1, 5), 1, 2, 0.00, 2400.00},
            {102, #date(2025, 1, 12), 2, 5, 0.10, 112.50},
            {103, #date(2025, 1, 20), 3, 3, 0.00, 360.00},
            {104, #date(2025, 2, 3), 4, 1, 0.00, 450.00},
            {105, #date(2025, 2, 14), 1, 1, 0.05, 1140.00},
            {106, #date(2025, 2, 22), 5, 4, 0.00, 180.00},
            {107, #date(2025, 3, 8), 6, 2, 0.10, 1080.00},
            {108, #date(2025, 3, 15), 2, 10, 0.00, 250.00},
            {109, #date(2025, 3, 27), 4, 2, 0.05, 855.00},
            {110, #date(2025, 4, 2), 3, 2, 0.00, 240.00}
        }
    ),
    HighValueSales = Table.SelectRows(Sales, each [Amount] >= 300),
    WithNetPerUnit = Table.AddColumn(
        HighValueSales,
        "NetPerUnit",
        each [Amount] / [Quantity]
    ),
    GroupedByProduct = Table.Group(
        WithNetPerUnit,
        {"ProductID"},
        {
            {"OrderCount", each List.Count([SaleID]), Int64.Type},
            {"TotalAmount", each List.Sum([Amount]), Decimal.Type}
        }
    ),
    Sorted = Table.Sort(GroupedByProduct, {{"ProductID", Order.Ascending}})
in
    Sorted
```

## Resultados esperados

### Salida Parquet de `etl-cli` (`sales_agg.parquet`)

```text
imported 10 rows, 6 columns from Documentation/datasets/sales.csv
exported 4 rows to /tmp/tutorial-03/sales_agg.parquet
[Number(1.0), Number(3540.0)]
[Number(3.0), Number(360.0)]
[Number(4.0), Number(1305.0)]
[Number(6.0), Number(1080.0)]
```

### Resultados de `prisma-cli transform`

- `high_sales`: `6` filas (`SaleID` 101, 103, 104, 105, 107, 109), `High Sales Total` = `6285`.
- `sales_with_net`: `10` filas con la columna derivada `NetPerUnit`:

| `SaleID` | `ProductID` | `Quantity` | `Amount` | `NetPerUnit` |
|---:|---:|---:|---:|---:|
| `101` | `1` | `2` | `2400.0` | `1200.0` |
| `102` | `2` | `5` | `112.5` | `22.5` |
| `103` | `3` | `3` | `360.0` | `120.0` |
| `104` | `4` | `1` | `450.0` | `450.0` |
| `105` | `1` | `1` | `1140.0` | `1140.0` |
| `106` | `5` | `4` | `180.0` | `45.0` |
| `107` | `6` | `2` | `1080.0` | `540.0` |
| `108` | `2` | `10` | `250.0` | `25.0` |
| `109` | `4` | `2` | `855.0` | `427.5` |
| `110` | `3` | `2` | `240.0` | `120.0` |

- `sales_by_prod`: `6` filas sobre las 10 ventas (`ProductID` `1`=`3540.0`, `2`=`362.5`, `3`=`600.0`, `4`=`1305.0`, `5`=`180.0`, `6`=`1080.0`).

## Explicación de los resultados

- **Por qué `etl-cli` devuelve 4 filas mientras `sales_by_prod` devuelve 6 filas**: En `etl-cli`, `--filter Amount ge 300` se ejecuta antes de `--group-by ProductID`, eliminando los productos `2` y `5` cuyos pedidos individuales son todos inferiores a `300` (`112.5`, `250.0` y `180.0`). En `prisma-cli transform`, `sales_by_prod` lee directamente la tabla `sales` sin filtrar, por lo que aparecen los 6 productos.
- **Ordenamiento determinista en `GroupAggregate`**: `etl-transform` ordena las claves de salida de `GroupAggregate` de forma determinista (`ProductID` `1` a `6`) con independencia del orden de entrada.
- **Aritmética decimal exacta en M frente a `Float64` de Arrow en CLI**: En `sales_cleanup.pq`, `Decimal.Type` conserva la precisión decimal de punto fijo, mientras que `etl-cli` analiza columnas decimales CSV con tipos numéricos Arrow/DataFusion y `FilterPredicate` compara literales `Float64` (`{"Literal":{"Float64":300.0}}`).

## Errores comunes

1. **Pasar `--help` a `etl-cli`**: `etl-cli` espera `<INPUT> <OUTPUT.parquet>` directamente; pasar `--help` imprime `unknown option --help` y termina mostrando la sintaxis de uso.
2. **Mayúsculas/minúsculas incorrectas en enumeraciones JSON de `TransformOp`**: `TransformOp`, `FilterPredicate`, `DerivedExpr`, `AggFunc` y `ScalarValue` se serializan con los nombres de variantes de `serde` en Rust (`FilterRows`, `Ge`, `Float64`, `AddDerivedColumn`, `Binary`, `Div`, `GroupAggregate`, `Sum`). Usar minúsculas (`filter_rows` o `sum`) falla al deserializar el JSON.
3. **Uso de minúsculas en el identificador de tabla de `prisma-cli transform`**: `prisma-cli import ... --table Sales` guarda el `TableId` en minúsculas (`sales`), por lo que `prisma-cli transform <dir> <qid> sales ...` espera el `table_id` en minúsculas.

## Ejercicios adicionales

1. Vuelve a ejecutar `etl-cli` con `--filter Amount lt 300` y confirma que quedan 4 filas (`SaleID` 102, 106, 108, 110) con un total de `782.5`.
2. Añade un paso `SortRows` sobre `sales_by_prod` mediante `prisma-cli transform` ordenando de forma descendente por `TotalAmount`:
   `'{"SortRows":[{"col":"TotalAmount","ascending":false,"nulls_first":false}]}'`
3. Convierte `Documentation/datasets/financial_sample.csv` a Parquet con `etl-cli` (sin `--filter` ni `--group-by`) e inspecciona el recuento de filas reportado en la salida estándar (`12 rows`).

Siguiente tutorial: [04. Analítica de inventario y recursos humanos](../04-inventory-and-hr-analytics-cli/).
