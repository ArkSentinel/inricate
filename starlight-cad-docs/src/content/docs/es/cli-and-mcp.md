---
title: CLI y Servidor MCP
description: Automatización headless mediante cad-cli e integración con Model Context Protocol mediante cad-mcp-server.
---

CADecode sigue una arquitectura **headless-first**: tanto `cad-cli` como `cad-mcp-server` son adaptadores ligeros sobre `cad-application::dispatch` y `Libraries/Agent`.

## `cad-cli`

Ejecuta cualquier comando registrado desde la terminal:

```sh
cad-cli dispatch <COMMAND> '<JSON-PARAMS>'
```

También incluye subcomandos dedicados para operaciones frecuentes como `document.open_dxf`, `document.import_report`, `document.layouts`, `document.validate`, `entity.list` y creación de primitivas (`entity.add_line`, `entity.add_circle`, `entity.add_arc`, `entity.add_lwpolyline`, `entity.add_text`).

## `cad-mcp-server`

El servidor MCP expone:

- **`cad_dispatch`**: Herramienta genérica para invocar cualquier comando registrado por su identificador con parámetros JSON.
- **`command_<id>`**: Envoltorios por comando redirigidos al mismo despacho.
- **Confinamiento:** Las rutas de archivo se validan mediante raíces confinadas de `Libraries/Agent` para que ningún agente automatizado acceda fuera de los directorios autorizados.
