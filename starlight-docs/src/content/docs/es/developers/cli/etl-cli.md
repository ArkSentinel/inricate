---
title: Referencia de etl-cli
description: Referencia del binario independiente etl-cli que importa datos CSV, NDJSON o SQLite, ejecuta un pipeline de transformación y exporta a Parquet.
sidebar:
  label: etl-cli
---

`etl-cli` (`Engines/ETL/crates/etl-cli/src/main.rs`, paquete `etl-cli` `0.1.0`) es una herramienta de línea de comandos independiente que depende únicamente de `etl-connectors` y `etl-transform`. Importa una tabla CSV, NDJSON/JSON o SQLite a Arrow, ejecuta un pipeline opcional `Filter -> Project -> GroupAggregate` mediante `TransformEngine` y escribe el resultado en un archivo Parquet.

## Sintaxis

```bash
etl-cli <INPUT> <OUTPUT.parquet> [--format csv|json|sqlite] [--table NAME] \
  [--filter COLUMN OP VALUE] [--project A,B] [--group-by COLUMN --agg FUNC COLUMN OUTPUT]

etl-cli --demo
```

## Argumentos Posicionales

| Argumento | Requerido | Descripción |
|---|---|---|
| `<INPUT>` | Sí (salvo `--demo`) | Ruta al archivo de entrada CSV, NDJSON/JSON o SQLite. |
| `<OUTPUT.parquet>` | Sí (salvo `--demo`) | Ruta de destino para el archivo Parquet de salida. |

## Opciones y Valores por Defecto

| Opción | Valores | Por Defecto | Descripción |
|---|---|---|---|
| `--format` | `csv`, `json`, `ndjson`, `sqlite` | `csv` | Formato del lector de entrada. `ndjson` se procesa igual que `json`. |
| `--table` | `<NAME>` | `None` | Nombre de tabla SQLite. Requerido cuando `--format sqlite`. |
| `--filter` | `<COLUMN> <OP> <VALUE>` | `None` | Predicado numérico `f64` insertado como `TransformOp::FilterRows`. Operadores válidos: `eq`, `ne`, `lt`, `le`, `gt`, `ge`. |
| `--project` | `<A,B,...>` | `[]` | Nombres de columna separados por coma insertados como `TransformOp::SelectColumns` (recorta espacios alrededor de comas y omite elementos vacíos). |
| `--group-by` | `<COLUMN[,...]>` | `[]` | Columnas clave de agrupación separadas por coma usadas junto con `--agg`. |
| `--agg` | `<FUNC> <COLUMN> <OUTPUT>` | `None` | Agregación insertada como `TransformOp::GroupAggregate`. Valores válidos para `FUNC`: `sum`, `count`, `count_distinct`, `min`, `max`, `avg`. |
| `--demo` | Flag | `false` | Crea un directorio temporal `etl-cli-demo-<pid>`, escribe un `sales.csv` de 5 filas y ejecuta `--filter amount gt 6`, `--project region,product,amount`, `--group-by region` y `--agg sum amount total` hacia `result.parquet`. |

## Orden de Ejecución del Pipeline y Límites de Recursos

Al combinar opciones, `build_graph` añade nodos `TransformStep` al `QueryPipeline` `etl_output` en orden fijo:

1. `filter_rows` (`TransformOp::FilterRows`) si `--filter` está presente.
2. `project` (`TransformOp::SelectColumns`) si `--project` no está vacío.
3. `aggregate` (`TransformOp::GroupAggregate`) si `--agg` está presente.

La ejecución utiliza `EtlMemoryBudget::default()` en la ingesta de origen e instancia `TransformEngine::new(128 * 1024 * 1024, 32 * 1024 * 1024, None, None)` (128 MiB de presupuesto de memoria y 32 MiB de umbral de spill). Tras escribir Parquet mediante `write_arrow_parquet`, `etl-cli` imprime el conteo de filas exportadas y hasta 10 filas de vista previa (`preview_rows(0, 10)`) en `stdout`.

## Códigos de Salida

| Código | Significado |
|---|---|
| `0` | Pipeline completado y archivo Parquet escrito correctamente. |
| `1` | Devuelto por `main() -> CliResult<()>` ante argumentos inválidos, falta de `--table` para SQLite, operador/agregación no soportada, error de lectura, error de transformación o fallo de escritura. |

## Restricciones y Casos de Error

- **Sin flags `--help` ni `--version`**: Cualquier flag `--*` no reconocido falla con `unknown option <flag>` y sale con código `1`. Pasar menos o más de 2 argumentos posicionales (sin `--demo`) imprime la línea de uso y sale con código `1`.
- **Solo literales numéricos en `--filter`**: `--filter` analiza `<VALUE>` con `value.parse::<f64>()` hacia `ScalarValue::Float64`. `etl-cli` no soporta filtrar columnas de texto.
- **Una sola especificación `--agg`**: Repetir `--agg` sobrescribe la especificación anterior en lugar de agregar múltiples agregaciones.
- **`--group-by` requiere `--agg`**: Pasar `--group-by` sin `--agg` no tiene efecto porque `GroupAggregate` solo se añade cuando `--agg` está presente.
- **SQLite requiere `--table`**: Omitir `--table` con `--format sqlite` falla con `sqlite input needs --table NAME`.

## Ejemplos Ejecutables

```bash
# Ejecutar la demostración integrada
./Engines/ETL/target/debug/etl-cli --demo

# Filtrar filas CSV donde amount > 100, proyectar columnas y escribir Parquet
./Engines/ETL/target/debug/etl-cli ./sales.csv ./filtered_sales.parquet \
  --format csv \
  --filter amount gt 100 \
  --project region,amount

# Agregar una tabla SQLite por región
./Engines/ETL/target/debug/etl-cli ./warehouse.db ./regional_totals.parquet \
  --format sqlite \
  --table orders \
  --group-by region \
  --agg sum revenue total_revenue
```

## Páginas Relacionadas

- [Resumen de CLI](../)
- [Referencia de prisma-cli](../prisma-cli/)
