---
title: CLI & MCP Server
description: Headless automation via cad-cli and Model Context Protocol integration via cad-mcp-server.
---

CADecode is built **headless-first**: both `cad-cli` and `cad-mcp-server` are thin adapters over `cad-application::dispatch` and `Libraries/Agent`.

## `cad-cli`

Execute any registered command from the terminal:

```sh
cad-cli dispatch <COMMAND> '<JSON-PARAMS>'
```

Dedicated convenience subcommands are also provided for common operations such as `document.open_dxf`, `document.import_report`, `document.layouts`, `document.validate`, `entity.list`, and adding primitives (`entity.add_line`, `entity.add_circle`, `entity.add_arc`, `entity.add_lwpolyline`, `entity.add_text`).

## `cad-mcp-server`

The MCP server exposes:

- **`cad_dispatch`**: Generic tool to invoke any registered command by id with JSON parameters.
- **`command_<id>`**: Per-command tool wrappers rewritten to the same dispatch pipeline.
- **Confinement:** File paths are validated through `Libraries/Agent` confined roots so automated agents cannot access paths outside authorized project directories.
