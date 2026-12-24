---
title: Parametric Constraints & 2D Operations
description: 2D geometric constraints, boolean operations, and precision boundaries in CADecode.
---

## Parametric Sketch Constraints

CADecode integrates `Engines/Constraint` through `cad-adapters` and exposes constraint management via `constraint.add`, `constraint.list`, `constraint.remove`, and `constraint.clear`, alongside the Swift `CadConstraintsPanel`.

- **Interactive Ceiling:** The dense Jacobian solver is suited for interactive 2D sketches up to roughly ~710 parameters; sparse Jacobian scaling (`Engines/Numerical/faer`) is tracked for larger parametric assemblies.

## 2D Booleans & Hatching

2D boolean operations and hatch boundary processing are adapted from `Engines/Vector` (`vector-geometry` and `vector-pathops`). Operations below `1e-6` coordinate scale require normalization before boolean dispatch.

## Precision

All canonical geometry in `cad-domain` uses 64-bit floating-point (`f64`) y-up coordinates, with camera-relative translation in the Metal renderer to avoid single-precision jitter at large world coordinates.
