---
title: Comandos y Atajos
description: Resumen de las categorías de CommandRegistry, análisis de línea de comandos y atajos de dibujo.
---

Todas las operaciones de CADecode pasan por un único `CommandRegistry` en `cad-application`, garantizando ejecución idéntica desde la línea de comandos de SwiftUI/AppKit, `cad-cli` y `cad-mcp-server`.

## Categorías de comandos

La referencia base V1 documenta **144** especificaciones de comandos registradas en 10 categorías (con expansión continua en `main`):

| Categoría | Cantidad | Ejemplos |
|---|---|---|
| Session | 45 | `entity.add_line`, `entity.add_circle`, `entity.add_arc`, `entity.add_lwpolyline`, `entity.add_ellipse`, `constraint.add` |
| Transform | 34 | Move, Copy, Rotate, Scale, Mirror, Offset, Trim, Extend, Fillet, Chamfer, Array, Break, Join, Stretch, Explode, Lengthen |
| Table | 31 | `block.create`, `block.redefine`, `dimstyle.create`, `layer.set_lineweight`, `linetype.create` |
| Project | 11 | `document.new`, `document.open_dxf`, `document.export_dxf`, `document.load_project`, `document.save_project`, `xref.attach` |
| Measure | 8 | Distancia, Longitud, Área, Ángulo, Radio, Consulta de coordenadas |
| Query | 6 | `entity.list`, `constraint.list` |
| Inspect | 5 | `command.parse_line`, `document.import_report`, `document.layouts`, `document.validate` |
| History | 2 | `undo`, `redo` |
| Page | 1 | `document.plot_pdf` |
| Visual | 1 | Estado visual del viewport |

## Análisis de la línea de comandos

La barra de comandos inferior tokeniza la entrada mediante `command.parse_line`, resuelve alias (`L` para Línea, `C` para Círculo, `PL` para Polilínea), comprueba elegibilidad posicional y envía cualquier identificador registrado directamente a `cad_session_dispatch_named`.
