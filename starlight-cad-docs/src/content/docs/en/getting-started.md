---
title: Getting Started
description: Templates, workspace layout, drafting aids, and status bar controls in CADecode.
---

## Templates

When creating a new drawing from the Start view, CADecode offers four built-in drafting templates:

- **Blank Drawing:** Default drafting settings.
- **Metric Drafting:** 1-unit grid snap, 15-degree polar tracking, `OSNAP` enabled.
- **Imperial Drafting:** 0.1-unit grid snap, 15-degree polar tracking, `OSNAP` enabled.
- **Freehand — No Aids:** Grid, snap, polar, and `OSNAP` disabled.

## Workspace Layout

- **Top Toolbar / Ribbon:** Switch between ribbon mode and compact vertical/mini toolset modes.
- **Canvas Viewport:** Metal `MTKView` with camera-relative `f64` rendering, draw-on-invalidate updates, and layout tabs (`Model` + paper-space layouts).
- **Trailing Inspectors:** Layers, Blocks, External References, Properties, and Selection Summary.
- **Bottom Command Line & Status Bar:** Interactive command prompt (`L`, `C`, `PL`, etc.) and function-key drafting toggles.

## Status Bar Toggles

| Toggle | Shortcut | Function |
|---|---|---|
| `OSNAP` | `F3` | Object snap (endpoint, midpoint, center, intersection, etc.) |
| `GRID` | `F7` | Drafting grid visibility |
| `ORTHO` | `F8` | Orthogonal cursor constraint |
| `SNAP` | `F9` | Grid snap increment |
| `POLAR` | `F10` | Polar angle tracking |
| `OTRACK` | `F11` | Object snap tracking |
| `DYN` | `F12` | Dynamic input HUD |
