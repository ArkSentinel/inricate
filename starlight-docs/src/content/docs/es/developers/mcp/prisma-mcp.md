---
title: Referencia de Herramientas prisma-mcp
description: Referencia completa de las 11 herramientas de prisma-mcp, métodos JSON-RPC, esquemas de entrada y salida, compuertas de política y notas de implementación.
sidebar:
  label: prisma-mcp
---

`prisma-mcp` (`Applications/Prisma/apps/mcp/src/main.rs`) expone 11 herramientas mediante JSON-RPC 2.0 delimitado por saltos de línea sobre `stdin`/`stdout`. Todas las herramientas utilizan `prisma_command_registry()` para la validación de parámetros y la aplicación de compuertas de acceso.

## Invocación por CLI

```bash
./Applications/Prisma/target/debug/prisma-mcp --enable [--read-write] [--audit-log <path>] [--root <dir>]
```

| Flag | Por Defecto | Descripción |
|---|---|---|
| `--enable` | Desactivado (sale con `2` si falta) | Flag opt-in obligatorio para iniciar el bucle `stdio`. |
| `--read-write` | Desactivado (`McpPolicy::ReadOnly`) | Activa `McpPolicy::ReadWrite`. |
| `--audit-log <path>` | `journal/mcp-audit.jsonl` | Ruta del archivo JSONL de auditoría en modo append-only. |
| `--root <dir>` | Ninguno (sin confinar) | Directorio raíz canónico que confina `project_dir`, `path` y `out`. |

## Métodos JSON-RPC y Códigos de Error

| Método | Descripción |
|---|---|
| `initialize` | Devuelve `{ protocolVersion: "2024-11-05", serverInfo: { name: "prisma-mcp", version: "0.1.0" }, policy: "read_only" \| "read_write" }`. |
| `tools/list` | Devuelve `{ tools: [...] }` para las 11 herramientas expuestas, incluyendo `name`, `access`, `commandId`, `description`, `inputSchema`, `readOnlyHint` y `confirmation`. |
| `tools/call` | Despacha `{ name, arguments }` pasando por la política, `prisma_command_registry().validate()`, confinamiento de rutas, ejecución y registro de auditoría. |

| Código de Error | Constante | Condición |
|---|---|---|
| `-32001` | `ERR_POLICY_DENIED` | Mutación intentada bajo `McpPolicy::ReadOnly` (incluido `export_csv` con `out`), o permiso/confirmación insuficiente. |
| `-32601` | — | Método JSON-RPC desconocido. |
| `-32602` | `ERR_INVALID_PARAMS` | Herramienta desconocida, parámetro faltante/desconocido/inválido, escape de raíz de trabajo o `DomainError` en ejecución. |
| `-32700` | `ERR_PARSE` | JSON inválido, línea superior a `4 MiB` o UTF-8 inválido. |

## Matriz de Herramientas (11 Herramientas)

| Nombre | Alias Aceptado | Command ID | Acceso | `McpPolicy::ReadOnly` |
|---|---|---|---|---|
| `project_info` | `project.info` | `project.info` | Lectura | Permitida |
| `query_model` | `query.evaluate` | `query.evaluate` | Lectura | Permitida |
| `export_csv` | `export.csv` | `export.csv` | Lectura (inline) / Escritura (con `out`) | Inline permitida; `out` denegado (`-32001`) |
| `import_csv` | `table.import` | `table.import` | Escritura | Denegada (`-32001`) |
| `import_json` | `table.import` | `table.import` | Escritura | Denegada (`-32001`) |
| `add_measure` | `measure.add` | `measure.add` | Escritura | Denegada (`-32001`) |
| `snapshot` | `project.snapshot` | `project.snapshot` | Escritura | Denegada (`-32001`) |
| `restore_snapshot` | `project.restore_snapshot` | `project.restore_snapshot` | Escritura | Denegada (`-32001`) |
| `export_obid` | `interop.export_obid` | `interop.export_obid` | Escritura | Denegada (`-32001`) |
| `export_pbip` | `interop.export_pbip` | `interop.export_pbip` | Escritura | Denegada (`-32001`) |
| `export_pbit` | `interop.export_pbit` | `interop.export_pbit` | Escritura | Denegada (`-32001`) |

---

## Especificación de Herramientas

### 1. `project_info`

- **Acceso**: `read` (`readOnlyHint: true`)
- **Esquema de Entrada**:
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir"],
    "properties": {
      "project_dir": { "type": "string" }
    }
  }
  ```
- **Salida**: `{ "id", "name", "tables", "measures", "pages", "document_digest", "table_status": [{ "table", "source", "sidecar", "readable", "reason"? }] }`.
- **Comportamiento**: Abre el proyecto sin fallar ante datasets ilegibles e informa el diagnóstico por tabla en `table_status`.

### 2. `query_model`

- **Acceso**: `read` (`readOnlyHint: true`)
- **Esquema de Entrada** (publicado por `query.evaluate`):
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir"],
    "properties": {
      "project_dir": { "type": "string" },
      "measure": { "type": "string" },
      "formula": { "type": "string" },
      "dimension": { "type": "string" }
    }
  }
  ```
- **Salida**: `{ "rows": [{ "values": ["<string>", ...] }] }`.
- **Limitación Actual del Manejador (solo `measure`)**: Aunque `tools/list` expone el esquema compartido de `query.evaluate` (`measure?`, `formula?`, `dimension?`), el manejador `dispatch_tool` de `prisma-mcp` lee actualmente **únicamente `measure`** (devolviendo `-32602` `"missing \`measure\`"` si se omite) y evalúa una consulta escalar (`dimension: None`). Las evaluaciones con `formula` ad-hoc y `dimension` agrupada están disponibles en `prisma-cli query`, aún no en `prisma-mcp`.

### 3. `export_csv`

- **Acceso**: `read; write when \`out\` is supplied` (`readOnlyHint: true` en el registro; verificado explícitamente en `dispatch_tool`).
- **Esquema de Entrada**:
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir"],
    "properties": {
      "project_dir": { "type": "string" },
      "table": { "type": "string" },
      "visual": { "type": "string" },
      "page": { "type": "string" },
      "out": { "type": "string" },
      "overwrite": { "type": "boolean" }
    }
  }
  ```
- **Regla de Política**:
  - Cuando se **omite `out`**, `export_csv` se ejecuta bajo `McpPolicy::ReadOnly` y devuelve el CSV en línea: `{ "table" | "visual", "csv": "...", "rows": <int> }`.
  - Cuando se **proporciona `out`**, `McpPolicy::ReadOnly` rechaza la llamada con `-32001` (`ERR_POLICY_DENIED`). Bajo `McpPolicy::ReadWrite`, `out` se confina a `--root`, los archivos existentes se rechazan salvo `overwrite: true` y la herramienta devuelve `{ "table" | "visual", "out": "...", "rows": <int> }`.
- **Restricciones**: Debe proporcionarse `table` o `visual`. Si se usa `visual` sin `page`, se selecciona la primera página del informe.

### 4. `import_csv`

- **Acceso**: `write` (`readOnlyHint: false`, requiere `--read-write`)
- **Argumentos Efectivos**: `{ project_dir, path, table }` (requeridos).
- **Nota sobre el Esquema**: `tools/list` publica el esquema subyacente de `table.import` (que incluye `format`), pero `resolve_mcp_command` rechaza una clave `format` suministrada por el cliente en `import_csv` (`unknown parameter 'format' for command 'import_csv'`) e inyecta `"format": "csv"` internamente. Invocar directamente el alias `table.import` acepta `format: "csv" | "parquet" | "json"`.
- **Salida**: `{ "table": "<name>", "rows": <int> }`.

### 5. `import_json`

- **Acceso**: `write` (`readOnlyHint: false`, requiere `--read-write`)
- **Argumentos Efectivos**: `{ project_dir, path, table }` (requeridos).
- **Nota sobre el Esquema**: Mismo comportamiento que `import_csv`, inyectando `"format": "json"` y rechazando un argumento `format` explícito cuando se invoca como `import_json`.
- **Salida**: `{ "table": "<name>", "rows": <int> }`.

### 6. `add_measure`

- **Acceso**: `write` (`readOnlyHint: false`, requiere `--read-write`)
- **Esquema de Entrada**:
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir", "name", "formula"],
    "properties": {
      "project_dir": { "type": "string" },
      "name": { "type": "string" },
      "formula": { "type": "string" },
      "home_table": { "type": "string" },
      "format": { "type": "string" }
    }
  }
  ```
- **Comportamiento**: Abre el proyecto para edición de modelo (`open_app_for_authoring`, preservando tablas ilegibles sin reescribirlas), aplica `Command::AddMeasure` y guarda el paquete. Observe que `dispatch_tool` lee actualmente `name` y `formula` (`Measure::new(mid, name, formula)`).
- **Salida**: `{ "measure": "<name>" }`.

### 7. `snapshot`

- **Acceso**: `write` (`readOnlyHint: false`, requiere `--read-write`)
- **Esquema de Entrada**:
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir"],
    "properties": {
      "project_dir": { "type": "string" },
      "timestamp": { "type": "string" },
      "message": { "type": "string" }
    }
  }
  ```
- **Valores por Defecto**: `timestamp` usa `"2026-12-06T00:00:00Z"`; `message` usa `"mcp snapshot"`.
- **Salida**: Objeto JSON `CasRevision` serializado.

### 8. `restore_snapshot`

- **Acceso**: `write` (`readOnlyHint: false`, requiere `--read-write`)
- **Esquema de Entrada**:
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir", "revision_id"],
    "properties": {
      "project_dir": { "type": "string" },
      "revision_id": { "type": "string" },
      "timestamp": { "type": "string" }
    }
  }
  ```
- **Valores por Defecto**: `timestamp` usa `"2026-12-06T00:00:00Z"`.
- **Salida**: Objeto JSON `CasRevision` serializado de la nueva revisión de restauración.

### 9. `export_obid`

- **Acceso**: `write` (`readOnlyHint: false`, requiere `--read-write`)
- **Esquema de Entrada**:
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir", "out"],
    "properties": {
      "project_dir": { "type": "string" },
      "out": { "type": "string" },
      "timestamp": { "type": "string" }
    }
  }
  ```
- **Valores por Defecto**: `timestamp` usa `"2026-12-06T00:00:00Z"`.
- **Salida**: Objeto JSON del informe de exportación OBID de `bi_project`.

### 10. `export_pbip`

- **Acceso**: `write` (`readOnlyHint: false`, requiere `--read-write`)
- **Esquema de Entrada**:
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir", "out"],
    "properties": {
      "project_dir": { "type": "string" },
      "out": { "type": "string" }
    }
  }
  ```
- **Salida**: Objeto JSON del informe de exportación PBIP de `bi_project`.

### 11. `export_pbit`

- **Acceso**: `write` (`readOnlyHint: false`, requiere `--read-write`)
- **Esquema de Entrada**:
  ```json
  {
    "type": "object",
    "additionalProperties": false,
    "required": ["project_dir", "out"],
    "properties": {
      "project_dir": { "type": "string" },
      "out": { "type": "string" }
    }
  }
  ```
- **Salida**: Objeto JSON del informe de exportación PBIT de `bi_project`.

## Ejemplo de Sesión Ejecutable

```bash
printf '%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize"}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' \
  '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"project_info","arguments":{"project_dir":"./my_proj"}}}' \
  | ./Applications/Prisma/target/debug/prisma-mcp --enable --root .
```

## Páginas Relacionadas

- [Arquitectura de MCP](../)
- [Registro de Comandos](../../command-registry/)
- [Referencia de prisma-cli](../../cli/prisma-cli/)
