---
title: Commands & Shortcuts
description: Overview of the CommandRegistry categories, command line parsing, and drafting shortcuts.
---

All CADecode operations pass through a single `CommandRegistry` in `cad-application`, ensuring identical execution across the SwiftUI/AppKit command line, `cad-cli`, and `cad-mcp-server`.

## Command Categories

The core V1 command reference documents **144** registered command specifications across 10 categories (with ongoing expansion on `main`):

| Category | Count | Examples |
|---|---|---|
| Session | 45 | `entity.add_line`, `entity.add_circle`, `entity.add_arc`, `entity.add_lwpolyline`, `entity.add_ellipse`, `constraint.add` |
| Transform | 34 | Move, Copy, Rotate, Scale, Mirror, Offset, Trim, Extend, Fillet, Chamfer, Array, Break, Join, Stretch, Explode, Lengthen |
| Table | 31 | `block.create`, `block.redefine`, `dimstyle.create`, `layer.set_lineweight`, `linetype.create` |
| Project | 11 | `document.new`, `document.open_dxf`, `document.export_dxf`, `document.load_project`, `document.save_project`, `xref.attach` |
| Measure | 8 | Distance, Length, Area, Angle, Radius, Coordinate inquiry |
| Query | 6 | `entity.list`, `constraint.list` |
| Inspect | 5 | `command.parse_line`, `document.import_report`, `document.layouts`, `document.validate` |
| History | 2 | `undo`, `redo` |
| Page | 1 | `document.plot_pdf` |
| Visual | 1 | Viewport visual state |

## Command Line Parsing

The bottom command line tokenizes input via `command.parse_line`, resolves aliases (`L` for Line, `C` for Circle, `PL` for Polyline), checks positional dispatch eligibility, and forwards any registered command id directly to `cad_session_dispatch_named`.
