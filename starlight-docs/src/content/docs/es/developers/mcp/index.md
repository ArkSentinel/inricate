---
title: Arquitectura de Model Context Protocol (MCP)
description: Arquitectura, transporte stdio JSON-RPC 2.0, activación explícita, política de solo lectura, confinamiento por --root y redacción de auditoría en prisma-mcp y obid-mcp.
sidebar:
  label: Resumen de MCP
---

El espacio de trabajo incluye dos servidores MCP independientes por `stdio` que implementan JSON-RPC 2.0 (`protocolVersion: "2024-11-05"`):

1. **`prisma-mcp`** (`Applications/Prisma/apps/mcp/src/main.rs`): Expone 11 herramientas sobre `bi_application::AppSession` y `prisma_command_registry()`.
2. **`obid-mcp`** (`Libraries/obid/crates/obid-mcp/src/main.rs`, borrador local): Expone `obid.validate` y `obid.inspect` sobre `obid-core` y `obid-validator`. Véase [CLI y Servidor MCP de OBID](../../obid/cli-and-mcp/).

## Transporte y Secuencia de Protocolo

`prisma-mcp` utiliza **JSON-RPC 2.0 delimitado por saltos de línea sobre `stdin`/`stdout`**. Nunca abre puertos TCP ni escuchadores HTTP.

```mermaid
sequenceDiagram
    participant Client as Cliente MCP
    participant Server as prisma-mcp (stdio)
    participant Reg as prisma_command_registry()
    participant Audit as journal/mcp-audit.jsonl

    Client->>Server: {"jsonrpc":"2.0","id":1,"method":"initialize"}
    Server-->>Client: {"jsonrpc":"2.0","id":1,"result":{"protocolVersion":"2024-11-05","policy":"read_only",...}}
    Client->>Server: {"jsonrpc":"2.0","id":2,"method":"tools/list"}
    Server-->>Client: {"jsonrpc":"2.0","id":2,"result":{"tools":[...]}}
    Client->>Server: {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"import_csv","arguments":{...}}}
    Server->>Reg: validate(cmd_id, args, access)
    Reg-->>Server: ReadOnlyDenied (si McpPolicy::ReadOnly)
    Server->>Audit: Registrar AuditEntry redactado
    Server-->>Client: {"jsonrpc":"2.0","id":3,"error":{"code":-32001,"message":"..."}}
```

### Encuadre de Líneas y Límites

- `read_bounded_line` aplica `MAX_STDIN_LINE_BYTES = 4 * 1024 * 1024` (4 MiB). Las líneas demasiado largas o con UTF-8 inválido devuelven JSON-RPC `-32700` (`ERR_PARSE`) sin abortar ni reservar memoria sin límite.
- Las líneas en blanco se omiten.

## Modelo de Seguridad

### 1. Activación Explícita (`--enable`)

`prisma-mcp` está deshabilitado por defecto. Invocar `prisma-mcp` sin `--enable` imprime inmediatamente un mensaje en `stderr` y sale con código `2`:

```text
prisma-mcp is disabled by default; pass --enable to start stdio server
```

### 2. Aplicación de Políticas (`McpPolicy::ReadOnly` vs `McpPolicy::ReadWrite`)

| Flag CLI | Política | Contexto `Access` | Comportamiento |
|---|---|---|---|
| *(por defecto)* | `McpPolicy::ReadOnly` (`"read_only"`) | `Access::read_only()` | Solo permite herramientas de lectura. Las herramientas de escritura y `export_csv` con `out` se rechazan con `-32001` (`ERR_POLICY_DENIED`). |
| `--read-write` | `McpPolicy::ReadWrite` (`"read_write"`) | `Access::read_write()` | Permite herramientas de lectura y escritura hasta `Permission::Write` y `Confirmation::None`. **No** concede `Permission::Admin` ni `Confirmation::Required`. |

### 3. Confinamiento al Directorio Raíz (`--root <dir>`)

Cuando se especifica `--root <dir>`, `confine_to_root` canonicaliza `<dir>` y resuelve cada `project_dir`, `path` (origen de importación) y `out` (destino de exportación):

- Las rutas relativas se unen sobre la raíz canonicalizada.
- Las rutas de destino inexistentes se resuelven léxicamente respecto al ancestro existente más cercano canonicalizado; los segmentos `..` se rechazan incondicionalmente (`parent traversal '..' is not allowed`).
- Cualquier ruta resuelta que no cumpla `resolved.starts_with(&canon_root)` falla con `path escapes workspace root` (`-32602`).

### 4. Registro de Auditoría Redactado (`--audit-log <path>`)

Cada invocación a `tools/call` agrega una línea JSON a `journal/mcp-audit.jsonl` (o a la ruta indicada en `--audit-log <path>`):

```json
{"tool":"import_csv","policy":"read_only","project":"~/projects/demo","outcome":"denied","reason":"write command `table.import` is not allowed in read-only mode"}
```

- `project` pasa por `bi_observability::redact` (que delega en `inricate_observability::redact`, reemplazando el prefijo del directorio personal del usuario por `~`).
- `reason` pasa por `redact_paths_in_text`, que detecta tokens con aspecto de ruta (Unix `/...`, `~/...`, rutas Windows/UNC y rutas relativas multisegmento) y redacta los prefijos personales antes de escribir en disco.

## Relación con `Libraries/Agent/crates/mcp-framework`

> **Nota de Implementación:** Aunque `Libraries/Agent/crates/mcp-framework` proporciona un `Server`, `Policy`, `StdioTransport` y `HttpTransport` opcional sobre `command-registry` y `confined-roots`, **`prisma-mcp` no depende de `mcp-framework`**. La inspección de `Applications/Prisma/apps/mcp/Cargo.toml` confirma que `prisma-mcp` depende directamente de `command-registry`, `bi-application`, `bi-project`, `bi-connectors`, `bi-domain`, `bi-observability` y `bi-ravel-adapter`, e implementa su propio bucle `stdio` síncrono en `main()`, su propio `McpPolicy`, `confine_to_root` y `write_audit`.

## Páginas Relacionadas

- [Referencia de Herramientas prisma-mcp](./prisma-mcp/)
- [Registro de Comandos](../command-registry/)
- [CLI y Servidor MCP de OBID](../../obid/cli-and-mcp/)
