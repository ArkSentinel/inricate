---
title: Referencia para Desarrolladores
description: Superficies de automatización, CLIs, servidores MCP, catálogo compartido de comandos y límites de crates Rust/C ABI en el ecosistema Prisma V1.0.
sidebar:
  label: Resumen
---

El ecosistema Prisma V1.0 expone herramientas de línea de comandos sin interfaz gráfica, servidores locales Model Context Protocol (MCP) por `stdio`, un catálogo tipado y unificado de comandos, y límites explícitos de integración en Rust y C ABI. Cada superficie de automatización delega la validación del dominio y la ejecución de consultas a las bibliotecas centrales en lugar de reimplementar reglas de negocio.

```mermaid
flowchart TB
    CLI["prisma-cli (17 comandos)"] --> REG["prisma_command_registry() (22 comandos)"]
    MCP["prisma-mcp (11 herramientas, stdio JSON-RPC 2.0)"] --> REG
    GUI["Shells de escritorio (Iced / macOS Swift vía bi-ui-ffi)"] --> APP["bi-application (AppSession + 63 variantes Command)"]
    REG --> APP
    APP --> DOM["bi-domain (publish = true)"]
    APP --> RAV["bi-ravel-adapter -> ravel-engine"]
    APP --> ETL["bi-transform / bi-connectors"]
```

## Superficies de Automatización e Integración

| Superficie | Punto de Entrada | Alcance | Referencia |
|---|---|---|---|
| Interfaces de Línea de Comandos | `prisma-cli`, `etl-cli`, `ravel`, `obid` (borrador) | Flujos headless de proyectos, pipelines ETL independientes, evaluación DAX/modelos y herramientas de contenedores OBID | [Resumen de CLI](cli/) |
| Model Context Protocol | `prisma-mcp`, `obid-mcp` (borrador) | Servidores locales `stdio` JSON-RPC 2.0 (`2024-11-05`) con activación explícita y registro de auditoría | [Resumen de MCP](mcp/) |
| Catálogo Compartido de Comandos | `CommandRegistry<S>`, `prisma_command_registry()` | Esquema único, validador de parámetros y política de acceso de 3 compuertas compartida entre superficies | [Registro de Comandos](command-registry/) |
| Crates Públicos y C ABI | `bi-domain`, `bi-visuals`, `graphics-scene`, `bi-ui-ffi` | Crates Rust versionados públicamente (`publish = true`) frente a crates internos del workspace (`publish = false`) y C ABI | [APIs y SDK](apis-and-sdk/) |

## Tutoriales prácticos de CLI

Los tutoriales paso a paso de línea de comandos para `prisma-cli`, `ravel` y `etl-cli` están en [Tutoriales de automatización CLI](tutorials/). Cubren inicialización de proyectos, importación CSV, esquemas en estrella, tuberías ETL, analítica de inventario y RR. HH., y consultas DAX de inteligencia de tiempo.

> Para guías de usuario final con la app macOS de Decode BI, consulta los [tutoriales de usuario](../tutorials/).

## Catálogos Legibles por Máquina

Todos los metadatos de CLI y MCP documentados en esta sección se reflejan en catálogos JSON bajo `Documentation/catalogs/`:

- `Documentation/catalogs/cli-commands.json`: Inventario estructurado para `prisma-cli`, `etl-cli`, `ravel` y `obid` (borrador).
- `Documentation/catalogs/mcp-tools.json`: Inventario estructurado para `prisma-mcp` y `obid-mcp` (borrador).

## Garantías de Seguridad y Ejecución Local

- **Activación explícita de MCP**: `prisma-mcp` rechaza iniciar si no se pasa `--enable`, opera por defecto en `McpPolicy::ReadOnly` y nunca abre puertos TCP de escucha.
- **Confinamiento al directorio raíz**: Tanto `prisma-cli` como `prisma-mcp` aceptan `--root <dir>` para canonicalizar y confinar rutas de archivos, rechazando recorridos `..` y rutas que escapen del directorio raíz del espacio de trabajo.
- **Trazas de auditoría redactadas**: `prisma-mcp` escribe entradas JSONL en `journal/mcp-audit.jsonl` (o `--audit-log <path>`) con las rutas del directorio personal redactadas mediante `bi_observability::redact`.
- **Aviso de borrador OBID**: `obid` y `obid-mcp` pertenecen a la especificación borrador local `0.1.0-draft` de OBID; consulte CLI y Servidor MCP de OBID.
