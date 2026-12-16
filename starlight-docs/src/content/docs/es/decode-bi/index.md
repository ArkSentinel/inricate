---
title: Manual de Usuario de Decode BI
description: Introduccion a Decode BI, arquitectura local-first, requisitos del sistema, instalacion, primer inicio y organizacion de la interfaz en macOS.
sidebar:
  label: Introduccion
---

**Decode BI** (V1.0, version de crate `0.1.0`) es el estudio de Business Intelligence de escritorio **local-first** de Inricate. Proporciona ingesta de datos, preparacion visual de datos (ETL), modelado semantico con expresiones DAX, informes interactivos y exportacion determinista sin requerir cuentas en la nube, servidores remotos ni conexion obligatoria a Internet.

Decode BI delega el analisis de expresiones semanticas, la evaluacion de relaciones y las consultas agrupadas a **Ravel** (`bi-ravel-adapter`), mientras que Decode BI es propietario de los conectores de datos, el DAG de transformaciones, la persistencia de proyectos, el layout de escenas visuales, el renderizado, la seguridad y la experiencia nativa de escritorio.

---

## 1. Arquitectura Local-First

Decode BI aplica una separacion estricta entre el nucleo compartido en Rust y las interfaces de presentacion de plataforma (`MASTER_ENGINEERING_SPEC.md` y `README.md`):

```mermaid
flowchart TD
    Shell["Shell nativo macOS (apps/macos, Swift 6 / AppKit)"] -->|C ABI JSON + repr-C| FFI["bi-ui-ffi"]
    CLI["CLI Headless (prisma-cli) y MCP (prisma-mcp)"] --> App
    FFI --> App["bi-application (AppSession, Commands, History)"]
    App --> Domain["bi-domain (Tipos puros, Invariantes, Presupuestos)"]
    App --> Connectors["bi-connectors (etl-connectors, DirectQuery, Enter Data)"]
    App --> Transform["bi-transform (etl-transform / DAG DataFusion)"]
    App --> Adapter["bi-ravel-adapter (Capa anticorrupcion)"]
    Adapter --> Ravel["Motor Semantico Ravel"]
    App --> Query["bi-query + bi-jobs (Cache LRU, Cancelacion)"]
    App --> Visuals["bi-visuals (Escena Grammar of Graphics)"]
    Visuals --> Render["bi-render (PNG, SVG, PDF, XLSX, PPTX)"]
    App --> Project["bi-project (Persistencia, Seguridad, CAS, Interop)"]
    Project --> Libs["inricate-security, inricate-licensing, persistence, obid-core"]
```

Invariantes arquitectonicas principales:

- **Unica sesion autoritativa:** Todas las mutaciones del documento, reconstrucciones del modelo semantico, historial de deshacer/rehacer y orquestacion de consultas se ejecutan dentro de `bi_application::AppSession`. La shell de macOS, `prisma-cli` y `prisma-mcp` invocan exactamente los mismos comandos de aplicacion.
- **Sin dependencia de nube:** La ingesta de datos, la evaluacion de consultas, la exportacion, el cifrado de contenedores y la verificacion de licencias se ejecutan localmente en la estacion de trabajo del usuario.
- **Sin coercion silenciosa de datos:** Los conflictos de tipos durante la ingesta o las formulas invalidas se rechazan explicitamente con clases de error estructuradas (`input`, `semantic`, `execution`, `internal`) en lugar de descartar valores en silencio.
- **Interfaces secundarias congeladas:** Segun `Applications/Prisma/README.md` y `MASTER_ENGINEERING_SPEC.md`, la shell nativa de macOS (`apps/macos`) es la prioridad de interfaz activa exclusiva para V1.0. La shell multiplataforma `crates/bi-ui` (Iced) y los objetivos iPadOS permanecen congelados en el repositorio.

---

## 2. Casos de Uso Principales

- **Analisis de BI offline autocontenido:** Importar archivos CSV, TSV, Excel (`.xlsx`), Parquet, JSON/NDJSON, carpetas locales o bases de datos SQLite en modo solo lectura dentro de un directorio o archivo `.prisma` atomico y portable.
- **Pipelines ETL reproducibles:** Limpiar, filtrar, convertir tipos (`cast`), agregar y combinar conjuntos de datos mediante un DAG de transformaciones tipado (`bi-transform`) respaldado por Apache Arrow y DataFusion.
- **Modelado semantico DAX:** Definir medidas, relaciones muchos-a-uno, tablas de fechas marcadas, parametros What-If y filtros interactivos evaluados por Ravel.
- **Informes interactivos y exportacion de alta fidelidad:** Construir paneles multipagina con filtrado cruzado, segmentadores (slicers) y marcadores (bookmarks), y exportar paginas o conjuntos de datos a PNG, PDF rasterizado, PDF vectorial con texto seleccionable, CSV, XLSX y PPTX.
- **Automatizacion headless y verificacion en CI:** Automatizar inicializacion de proyectos, ingesta, transformacion, validacion de modelo (`validate-model`), pruebas de medidas (`test-measures`), instantaneas y exportaciones mediante `prisma-cli` y `prisma-mcp`.
- **Comparticion protegida de documentos:** Sellar contenedores `.prisma` con cifrado autenticado AES-256-GCM, derivacion de clave Argon2id, firmas criptograficas Ed25519 y exportaciones restringidas PBIP/tabulares.

---

## 3. Requisitos del Sistema y Plataformas Soportadas

| Requisito | Especificacion | Referencia en Fuente |
|---|---|---|
| Sistema Operativo (UI Escritorio) | macOS 14.0 (Sonoma) o superior | `apps/macos/Package.swift` (`.macOS(.v14)`) |
| Arquitectura de Procesador | Apple Silicon (`arm64`) e Intel (`x86_64`) | `tooling/package-macos.sh` |
| Toolchain Rust (Compilacion desde fuente) | Rust `1.90+` (edition `2024`), Swift `6.0` | `Cargo.toml`, `apps/macos/Package.swift` |
| Presupuesto de Memoria por Defecto | `512 MiB` por tabla, `1 GiB` por sesion, `1,000,000` filas/tabla | `crates/bi-domain/src/limits.rs` |
| Automatizacion Headless | Binarios `prisma-cli` y `prisma-mcp` | `apps/cli`, `apps/mcp` |

> **Nota:** La interfaz de escritorio para Windows y Linux (`crates/bi-ui` en Iced 0.14) e iPadOS estan congeladas en V1.0 y no reciben desarrollo activo de UI ni instaladores empaquetados en el arbol actual.

---

## 4. Instalacion y Actualizaciones

### Instalacion del Paquete en macOS

Decode BI empaqueta `Decode BI.app` y `Decode BI.dmg` mediante `tooling/package-macos.sh`, que agrupa el ejecutable `Decode BI`, los recursos de localizacion `Prisma_Prisma.bundle`, `libbi_ui_ffi.dylib` y `Contents/Resources/build.json`.

1. Abra `Decode BI.dmg` y arrastre `Decode BI.app` a `/Applications`.
2. **Primer inicio con Gatekeeper:** En el arbol de codigo actual (`tooling/package-macos.sh`), el paquete lleva una firma **ad hoc** (`codesign -s -`) y **no** esta firmado con Developer ID ni notarizado por Apple. En una maquina distinta a la que lo compilo, macOS Gatekeeper bloquea el primer inicio:
   - Abra **Ajustes del Sistema > Privacidad y seguridad**.
   - Localice el aviso para `Decode BI.app` y pulse **Abrir de todos modos**.
   - Confirme cuando se le solicite.

### Actualizaciones

No existe un servicio de actualizacion automatica en segundo plano ni comprobacion remota de versiones en V1.0. Decode BI realiza cero llamadas de red no solicitadas. Para actualizar a una version mas reciente, reemplace `Decode BI.app` con el nuevo `.dmg` (o recompile desde las fuentes). Los proyectos `.prisma` existentes mantienen compatibilidad entre versiones menores; abrir un proyecto escrito por un `schema_version` superior al de la aplicacion en ejecucion se rechaza de forma segura para evitar corrupcion de datos.

---

## 5. Primer Inicio y Ventana de Bienvenida

Cuando inicia Decode BI sin un argumento de proyecto, `WelcomeWindowController` abre la ventana de Bienvenida con acciones rapidas respaldadas por `RecentProjectsStore` (almacenado localmente, nunca dentro de los archivos del proyecto):

- **Nuevo proyecto:** Crea un nuevo directorio de proyecto `.prisma` mediante `NewProjectPanel`.
- **Abrir proyecto:** Abre un directorio o archivo `.prisma` existente.
- **Abrir reciente:** Lista directorios de proyectos abiertos recientemente en el equipo local.
- **Importar datos:** Inicia una sesion nueva y abre el flujo de importacion de datos.
- **Ajustes:** Abre `SettingsWindowController` para configurar perfiles de disposicion del espacio de trabajo (`WorkspaceProfileID`), apariencia (`ShellAppearance`) y perfiles de teclado (`KeyProfileKind`).

---

## 6. Organizacion de la Interfaz de Usuario (`apps/macos`)

La shell de escritorio de macOS (`apps/macos`) esta implementada de forma nativa en **Swift 6 y AppKit** (nota: no utiliza SwiftUI, siguiendo las Apple HIG con controles nativos `NSSplitViewController`, `NSToolbar`, `NSVisualEffectView` y superficies `NSView`).

### Disposicion de la Ventana Principal

```text
+-----------------------------------------------------------------------+
| NSToolbar (Unified Compact) + CommandRibbonController + BusyBar       |
+------+------------------+------------------------------+--------------+
| View | Barra lateral    | Superficie central           | Dock derecho |
| Rail | (SidebarCtrl)    |                              | (RightDock)  |
|      |                  | - Lienzo Informe + PageStrip |              |
| 1.   | - Tablas         | - Rejilla Datos (DataGrid)   | - Inspector  |
| 2.   | - Medidas        | - Grafo Modelo (ModelPane)   |   de Filtros |
| 3.   | - Param. What-If | - Consola DAX Query          | - Inspector  |
| 4.   | - Relaciones     | - Definicion Modelo (SL)     |   Unificado  |
| 5.   | - Paginas        |                              |              |
+------+------------------+------------------------------+--------------+
| StatusBarController (Estado del proyecto, memoria/trabajos, layout)   |
+-----------------------------------------------------------------------+
```

### Componentes Clave de la Shell

| Componente | Modulo Fuente | Responsabilidad |
|---|---|---|
| **View Rail** | `Views/ViewRailController.swift` | Selector vertical izquierdo de 48 pt entre las 5 vistas del espacio de trabajo: **Informe (Report)**, **Datos (Data)**, **Modelo (Model)**, **Consulta DAX (DAX Query)** y **Definicion de Modelo (Model Definition)** (solo lectura). |
| **Barra lateral (Sidebar)** | `Controllers/SidebarController.swift` | Muestra tablas, columnas, medidas, parametros What-If, relaciones y paginas; ofrece menus contextuales para crear medidas, marcar tablas de fechas, abrir Data Prep y gestionar relaciones. |
| **Lienzo de Informe y Tira de Paginas** | `Controllers/CanvasController.swift`, `Views/PageStripController.swift` | Superficie interactiva de informe que renderiza `bi_visuals::Scene` mediante CoreGraphics, con seleccion, arrastre/redimensionamiento, filtrado cruzado y pestanas inferiores de paginas. |
| **Rejilla de Datos (Data Grid)** | `Controllers/DataGridController.swift` | Inspeccion tabular virtualizada de las tablas cargadas. |
| **Vista de Modelo** | `Views/ModelPane.swift`, `Views/ModelGraphView.swift` | Vista de diagrama de tablas y relaciones. |
| **Consola DAX Query** | `Views/QueryConsole.swift` | Ejecuta consultas DAX de solo lectura (`DEFINE` / `EVALUATE`) contra el modelo Ravel cargado. |
| **Vista de Definicion de Modelo** | `Views/ModelDefinitionView.swift` | Vista textual de solo lectura de tablas, medidas, relaciones y metadatos TMDL de Ravel. |
| **Dock derecho** | `Views/RightDockController.swift`, `Controllers/InspectorController.swift` | Aloja las tarjetas de filtro de informe/pagina/visual y el inspector unificado de campos y formato. |
| **Paleta de Comandos** | `Views/CommandPaletteController.swift` | Lanzador rapido por teclado sobre `CommandRegistry`. |
| **Barra de Menus** | `Shell/ShellMenuBuilder.swift` | Menus estandar de macOS (`Decode BI`, `Archivo`, `Edicion`, `Ver`, `Lienzo`, `Datos`, `Informe`, `Anadir`, `Ventana`, `Ayuda`) mapeados a `CommandID`. |

---

## Siguientes Pasos

- Siga la guia de [Primeros Pasos](./getting-started/) para crear su primer proyecto, importar datos, escribir una medida y exportar un informe.
- Consulte [Conexion a Datos](./connectors/) para conocer todos los conectores soportados, autenticacion y limites de recursos.
- Explore [Editor ETL y Preparacion de Datos](./etl-editor/) para transformar conjuntos de datos antes de modelarlos.
