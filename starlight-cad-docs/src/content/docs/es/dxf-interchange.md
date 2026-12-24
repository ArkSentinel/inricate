---
title: Intercambio DXF y Política DWG
description: Versiones DXF soportadas, entidades V1, niveles de fidelidad L0–L5 y exclusión de DWG en V1.
---

## Arquitectura DXF-first

CADecode intercambia planos mediante `cad-io-adapter` (`inricate-cad-io`) e informa explícitamente cualquier registro omitido o no preservado a través de `document.import_report`. La pérdida silenciosa de datos al importar se considera un defecto crítico.

### Versiones DXF soportadas

- **R2000** (`AC1015`)
- **R2010** (`AC1024`)
- **R2018** (`AC1032`)

### Entidades canónicas V1

`LINE`, `CIRCLE`, `ARC`, `LWPOLYLINE`, `TEXT`, `MTEXT`, `DIMENSION`, `HATCH`, `INSERT`, `SPLINE`, `ELLIPSE`, `POINT`, `RAY`, `XLINE`.

Toda la geometría canónica se almacena en coordenadas `f64` (eje Y hacia arriba) dentro de `cad-domain`.

## Niveles de fidelidad (L0–L5)

| Nivel | Significado |
|---|---|
| `L0` Open | El archivo abre sin cierres inesperados ni errores |
| `L1` Read-semantic | Entidades analizadas al modelo canónico sin descartes silenciosos |
| `L2` Write | El modelo serializa a un archivo válido legible por un oráculo independiente |
| `L3` Round-trip | Leer, escribir y volver a leer preserva entidades y objetos desconocidos |
| `L4` Semantic-under-edit | El viaje de ida y vuelta sobrevive a ediciones en otras entidades |
| `L5` Visual | La salida renderizada coincide con el oráculo dentro de la tolerancia |

## Política DWG (ADR-0001)

La lectura y escritura de DWG está **excluida de V1**. La evaluación clean-room no encontró ningún candidato open-source compatible con la licencia comercial (GPL/LGPL y SDKs de pago son incompatibles con el modelo perpetuo de 29,99 USD). Cualquier soporte futuro de DWG requiere una decisión legal y técnica explícita.
