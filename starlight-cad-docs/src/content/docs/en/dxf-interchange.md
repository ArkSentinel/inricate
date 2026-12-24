---
title: DXF Interchange & DWG Policy
description: Supported DXF versions, V1 entities, fidelity levels L0–L5, and V1 DWG exclusion policy.
---

## DXF-First Architecture

CADecode exchanges drawings through `cad-io-adapter` (`inricate-cad-io`) and reports non-preserved or skipped records explicitly via `document.import_report`. Silent data loss on import is treated as a critical defect.

### Supported DXF Versions

- **R2000** (`AC1015`)
- **R2010** (`AC1024`)
- **R2018** (`AC1032`)

### V1 Canonical Entities

`LINE`, `CIRCLE`, `ARC`, `LWPOLYLINE`, `TEXT`, `MTEXT`, `DIMENSION`, `HATCH`, `INSERT`, `SPLINE`, `ELLIPSE`, `POINT`, `RAY`, `XLINE`.

All canonical geometry is stored in `f64` y-up coordinates inside `cad-domain`.

## Fidelity Levels (L0–L5)

| Level | Meaning |
|---|---|
| `L0` Open | File opens without crash or error |
| `L1` Read-semantic | Entities parsed into canonical model without silent drops |
| `L2` Write | Model serializes to a valid file readable by an independent oracle |
| `L3` Round-trip | Read, write, and re-read preserves entities and unknown objects |
| `L4` Semantic-under-edit | Round-trip survives edits to unrelated entities |
| `L5` Visual | Rendered output matches oracle render within tolerance |

## DWG Policy (ADR-0001)

DWG read/write is **excluded from V1**. Clean-room evaluation found no license-compatible open-source DWG candidate (GPL/LGPL and paid proprietary SDKs are incompatible with CADecode's licensing and USD 29.99 perpetual model). Any future DWG support requires an explicit legal and engineering decision.
