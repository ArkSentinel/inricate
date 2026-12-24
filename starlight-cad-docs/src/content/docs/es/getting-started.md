---
title: Primeros pasos
description: Plantillas, espacio de trabajo, ayudas de dibujo y controles de la barra de estado en CADecode.
---

## Plantillas

Al crear un dibujo nuevo desde la vista de inicio, CADecode incluye cuatro plantillas de dibujo:

- **Blank Drawing:** Configuración de dibujo predeterminada.
- **Metric Drafting:** Paso de rejilla de 1 unidad, rastreo polar a 15 grados y `OSNAP` activado.
- **Imperial Drafting:** Paso de rejilla de 0.1 unidades, rastreo polar a 15 grados y `OSNAP` activado.
- **Freehand — No Aids:** Rejilla, ajuste, rastreo polar y `OSNAP` desactivados.

## Espacio de trabajo

- **Barra superior / Cinta:** Alterna entre modo cinta completa y modos compactos vertical o mini.
- **Viewport de dibujo:** Renderizador Metal `MTKView` con coordenadas `f64` relativas a la cámara, actualización bajo invalidación y pestañas de presentación (`Model` y presentaciones).
- **Inspectores laterales:** Capas, Bloques, Referencias externas, Propiedades y Resumen de selección.
- **Línea de comandos y barra de estado:** Entrada interactiva de comandos (`L`, `C`, `PL`, etc.) y conmutadores por teclas de función.

## Conmutadores de la barra de estado

| Conmutador | Atajo | Función |
|---|---|---|
| `OSNAP` | `F3` | Referencia a objetos (punto final, punto medio, centro, intersección, etc.) |
| `GRID` | `F7` | Visibilidad de la rejilla |
| `ORTHO` | `F8` | Restricción ortogonal del cursor |
| `SNAP` | `F9` | Ajuste a incremento de rejilla |
| `POLAR` | `F10` | Rastreo de ángulos polares |
| `OTRACK` | `F11` | Rastreo de referencia a objetos |
| `DYN` | `F12` | Entrada dinámica junto al cursor |
