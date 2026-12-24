---
title: Restricciones Paramétricas y Operaciones 2D
description: Restricciones geométricas 2D, operaciones booleanas y límites de precisión en CADecode.
---

## Restricciones paramétricas de boceto

CADecode integra `Engines/Constraint` a través de `cad-adapters` y expone la gestión de restricciones mediante `constraint.add`, `constraint.list`, `constraint.remove` y `constraint.clear`, junto con el panel Swift `CadConstraintsPanel`.

- **Techo interactivo:** El solucionador jacobiano denso es adecuado para bocetos 2D interactivos de hasta ~710 parámetros; el escalado disperso (`Engines/Numerical/faer`) está contemplado para ensamblajes paramétricos mayores.

## Booleanas 2D y sombreados

Las operaciones booleanas 2D y el procesamiento de contornos de sombreado se adaptan desde `Engines/Vector` (`vector-geometry` y `vector-pathops`). Las operaciones por debajo de escala `1e-6` requieren normalización previa.

## Precisión

Toda la geometría canónica en `cad-domain` emplea coordenadas de punto flotante de 64 bits (`f64`), con traslación relativa a cámara en el renderizador Metal para evitar imprecisiones en coordenadas grandes.
