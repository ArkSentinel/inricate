---
title: Interfaces de Línea de Comandos (CLI)
description: Resumen de los cuatro binarios CLI independientes en Prisma, ETL, Ravel y OBID.
sidebar:
  label: Resumen de CLI
---

Cuatro binarios de línea de comandos cubren la automatización headless de proyectos, pipelines independientes Arrow/Parquet, evaluación DAX limpia y empaquetado de contenedores OBID.

## Matriz de Binarios

| Binario | Paquete Cargo | Código Fuente | Propósito | Flags Globales | Códigos de Salida |
|---|---|---|---|---|---|
| `prisma-cli` | `prisma-cli` | `Applications/Prisma/apps/cli/src/main.rs` | 17 comandos sobre `AppSession` (proyectos, importaciones, transformaciones, consultas DAX, exportaciones, snapshots CAS, validación de modelo, pruebas de medidas e interoperabilidad OBID/PBIP/PBIT) | `--json`, `--root <dir>` | `0`, `2`, `3` |
| `etl-cli` | `etl-cli` | `Engines/ETL/crates/etl-cli/src/main.rs` | Comando único de pipeline que convierte CSV, NDJSON/JSON o SQLite a Parquet con pasos opcionales de filtro, proyección y agrupación/agregación | Ninguno | `0`, `1` |
| `ravel` | `ravel-engine` | `Engines/Ravel/src/main.rs` | Evaluador independiente de expresiones DAX (por flag o stdin) y manipulación de proyectos semánticos `.rvpm` | Ninguno | `0`, `1`, `2` |
| `obid` (borrador) | `obid-cli` | `Libraries/obid/crates/obid-cli/src/main.rs` | CLI borrador local para `validate`, `inspect`, `pack` y `unpack` sobre archivos y directorios `.obid` | Ninguno (solo argumentos posicionales) | `0`, `1`, `2` |

## Cómo Elegir el Binario Adecuado

- Use [prisma-cli](./prisma-cli/) al automatizar paquetes completos de proyectos Prisma (`manifest.json`, sidecars Arrow/Parquet, grafos de transformación, revisiones CAS, exportación de informes o conversiones PBIP/PBIT/OBID) bajo validación de [CommandRegistry](../command-registry/) y confinamiento `--root`.
- Use [etl-cli](./etl-cli/) para ingesta y transformación ligera e independiente de tablas CSV, NDJSON o SQLite directamente a Parquet sin crear un proyecto Prisma.
- Use [ravel](./ravel-cli/) para evaluación directa de expresiones DAX, pruebas de agrupación con DataFusion o pruebas a nivel de motor sobre proyectos `.rvpm`.
- Use [obid](../../obid/cli-and-mcp/) al validar, inspeccionar, empaquetar o desempaquetar contenedores `.obid` independientes (borrador local).

## Binarios Precompilados en el Workspace

Para los commits anclados en `Documentation/SOURCE_VERSIONS.json`, los binarios de depuración se encuentran en:

- `./Applications/Prisma/target/debug/prisma-cli`
- `./Engines/ETL/target/debug/etl-cli`
- `./Engines/Ravel/target/debug/ravel`
