---
title: Documentación de CADecode
description: Manual técnico oficial de CADecode (nombre en clave PLANO), el CAD 2D nativo y local-first de Inricate para macOS e iOS/iPadOS.
---

CADecode es una aplicación CAD 2D nativa y local-first para macOS 14.0+ (Apple Silicon) e iOS/iPadOS, construida con una interfaz SwiftUI, AppKit y Metal (`MTKView`) sobre un núcleo de geometría y comandos en Rust.

## Pilares principales

- **Local-first y sin conexión:** Sin cuenta en la nube, sin telemetría y con almacenamiento de proyectos atómico y versionado (`cad-project` mediante `Libraries/Persistence`).
- **Intercambio DXF-first:** Lector y escritor DXF propios (`cad-io-adapter`) compatibles con R2000 (AC1015), R2010 (AC1024) y R2018 (AC1032) con reporte explícito de importación (`document.import_report`).
- **Paridad headless:** Cada acción de la interfaz pasa por `cad-application` (`CommandRegistry`), ofreciendo comportamiento idéntico en escritorio, móvil, `cad-cli` y `cad-mcp-server`.
- **Objetivo de licencia perpetua:** Diseñada alrededor de un objetivo de 29,99 USD en licencia perpetua, sin suscripciones ni regalías por unidad.

## Aviso de prelanzamiento

CADecode se encuentra actualmente en desarrollo previo al lanzamiento. Las compilaciones públicas notarizadas por Apple y las versiones de App Store están pendientes de firma Developer ID, notarización y verificación final V0.
