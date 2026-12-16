---
title: Referencia de ravel CLI
description: Referencia del binario independiente ravel para evaluación de expresiones DAX, modo stdin, análisis con DataFusion y flujos sobre proyectos .rvpm.
sidebar:
  label: ravel
---

El binario `ravel` (`Engines/Ravel/src/main.rs`, paquete `ravel-engine` `0.4.0-alpha.1`) es la CLI independiente del motor semántico y de fórmulas DAX de sala limpia. Soporta evaluación inmediata de expresiones (mediante `-e`/`--expression` o `stdin`), así como la creación, mutación y consulta de archivos de proyecto Ravel `.rvpm`.

## Modos y Comandos

| Flag / Modo | Sintaxis Exacta | Descripción |
|---|---|---|
| `-e` / `--expression` | `ravel -e <expression>` o `ravel --expression <expression>` | Analiza y evalúa una expresión DAX única e imprime el `ravel::Value` resultante. |
| `stdin` (sin argumentos) | `echo '<expression>' \| ravel` | Lee hasta `ravel::MAX_EXPRESSION_BYTES` (`1 MiB`) desde `stdin`, analiza y evalúa la expresión. |
| `--demo` | `ravel --demo` | Construye en memoria un esquema estrella `Products`/`Sales` (`Revenue`, `AverageSale`) y evalúa ambas medidas sin filtro y filtradas por `Products[Category] = "A"`. |
| `--analyze` | `ravel --analyze <facts.csv> <lookup.csv> <fact_key> <lookup_key> <amount_column> <filter_column> <filter_expression>` | Carga dos CSV como `Fact` y `Lookup`, enlaza `Fact[fact_key] -> Lookup[lookup_key]`, define `SUM(Fact[amount_column])` y la evalúa bajo `Lookup[filter_column] = <filter_expression>`. |
| `--analyze-datafusion` | `ravel --analyze-datafusion <facts.csv> <lookup.csv> <fact_key> <lookup_key> <amount_column> <filter_column> <filter_expression>` | Mismas entradas que `--analyze`, ejecutadas mediante `model.sum_datafusion` en un runtime Tokio multihilo. |
| `--create-project` | `ravel --create-project <facts.csv> <lookup.csv> <fact_key> <lookup_key> <measure_name> <measure_expression> <output.rvpm>` | Crea un nuevo proyecto `.rvpm` con tablas CSV `Fact` y `Lookup`, una relación y una medida. |
| `--add-table` | `ravel --add-table <project.rvpm> <csv> <table_name> <output.rvpm>` | Carga `<project.rvpm>`, añade una tabla CSV mediante `Table::from_csv_path` y escribe `<output.rvpm>`. |
| `--add-parquet-table` | `ravel --add-parquet-table <project.rvpm> <parquet> <table_name> <output.rvpm>` | Carga `<project.rvpm>`, añade una tabla Parquet mediante `Table::from_parquet_path` y escribe `<output.rvpm>`. |
| `--add-relationship` | `ravel --add-relationship <project.rvpm> <many_table> <many_key> <one_table> <one_key> <output.rvpm>` | Añade una relación muchos-a-uno (`many_table[many_key] -> one_table[one_key]`) y escribe `<output.rvpm>`. |
| `--add-measure` | `ravel --add-measure <project.rvpm> <measure_name> <measure_expression> <output.rvpm>` | Añade una medida DAX a `<project.rvpm>` y escribe `<output.rvpm>`. |
| `--query-project` | `ravel --query-project <project.rvpm> <measure_name> [<filter_table> <filter_column> <filter_expression>]` | Evalúa una medida escalar en `<project.rvpm>`, fijando la marca temporal de evaluación del host (`NOW`/`TODAY`/`UTCNOW`/`UTCTODAY`), con un filtro de igualdad opcional. |
| `--group-project` | `ravel --group-project <project.rvpm> <table> <column> <measure[,measure...]> [<filter_table> <filter_column> <filter_expression>]` | Evalúa una o más medidas separadas por coma agrupadas por `table[column]` mediante `model.evaluate_grouped_datafusion`, imprimiendo claves y valores formateados en tabuladores. |
| `--query` | `ravel --query <project.rvpm> <dax_query>` | Ejecuta una consulta DAX completa (`EVALUATE ...`) mediante `model.execute_query` e imprime tablas de resultado separadas por tabuladores. |
| `--version` / `-V` | `ravel --version` o `ravel -V` | Imprime `ravel 0.4.0-alpha.1` y sale con `0`. |
| `--help` / `-h` | `ravel --help` o `ravel -h` | Imprime el resumen de uso y sale con `0`. |

## Códigos de Salida

| Código | Significado |
|---|---|
| `0` | Evaluación, mutación de proyecto, consulta, `--version` o `--help` completado con éxito. |
| `1` | Expresión superior a `1 MiB`, error de lectura de `stdin`, error de análisis sintáctico, error de evaluación o error de modelo/E/S (`ExitCode::FAILURE`). |
| `2` | Error de uso: falta expresión tras `-e`, conteo incorrecto de argumentos posicionales o flag desconocido (`ravel: unknown argument ...`). |

## Restricciones y Notas de Implementación

- **Despacho por un único flag principal**: `main()` inspecciona únicamente el primer argumento de CLI (`args.next().as_deref()`). Los flags no se pueden combinar.
- **Límite de bytes en `stdin`**: Las expresiones enviadas por `stdin` que superen `ravel::MAX_EXPRESSION_BYTES` (`1 MiB`) se rechazan con `ravel: expression exceeds 1 MiB` y código de salida `1`.
- **Inyección de marca temporal del host**: `--query-project` y `--group-project` invocan `set_host_timestamp` antes de evaluar para que `NOW`, `TODAY`, `UTCNOW` y `UTCTODAY` sean reproducibles respecto al inicio del proceso (días seriales desde `1899-12-30`).
- **Medidas separadas por coma en `--group-project`**: Un nombre vacío dentro de la lista separada por comas (como `"Revenue,,Cost"`) falla con `measure list contains an empty name`.
- **`--query` no aparece en `--help`**: `--query` está implementado en `main.rs` (`Some("--query") => return query_dax(args.collect())`), aunque `--help` lo omite en el texto impreso.

## Ejemplos Ejecutables

```bash
# Evaluar una expresión DAX directamente
./Engines/Ravel/target/debug/ravel -e 'ABS(-3) + 4'

# Evaluar mediante stdin
echo 'DIVIDE(10, 2)' | ./Engines/Ravel/target/debug/ravel

# Ejecutar la demostración integrada de esquema estrella
./Engines/Ravel/target/debug/ravel --demo

# Crear un proyecto .rvpm y consultar una medida
./Engines/Ravel/target/debug/ravel --create-project \
  ./sales.csv ./products.csv ProductId Id Revenue 'SUM(Sales[Amount])' ./demo.rvpm

./Engines/Ravel/target/debug/ravel --query-project ./demo.rvpm Revenue Products Category '"A"'

# Ejecutar una consulta DAX EVALUATE
./Engines/Ravel/target/debug/ravel --query ./demo.rvpm 'EVALUATE Products'
```

## Páginas Relacionadas

- [Resumen de CLI](../)
- [Referencia de prisma-cli](../prisma-cli/)
