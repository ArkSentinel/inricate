---
title: Decode BI User Manual
description: Introduction to Decode BI, local-first architecture, system requirements, installation, first launch, and macOS application layout.
sidebar:
  label: Introduction
---

**Decode BI** (V1.0, crate version `0.1.0`) is Inricate's local-first desktop Business Intelligence studio. It provides data ingestion, visual data preparation (ETL), semantic modeling with DAX expressions, interactive reporting, and deterministic export without requiring cloud accounts, remote servers, or mandatory internet connectivity.

Decode BI delegates semantic expression parsing, relationship evaluation, and grouped analytical queries to **Ravel** (`bi-ravel-adapter`), while Decode BI itself owns data connectors, the transformation DAG, project persistence, visual scene layout, rendering, security, and the native desktop experience.

---

## 1. Local-First Architecture

Decode BI enforces a strict separation between the shared Rust core and platform presentation shells (`MASTER_ENGINEERING_SPEC.md` and `README.md`):

```mermaid
flowchart TD
    Shell["macOS Native Shell (apps/macos, Swift 6 / AppKit)"] -->|C ABI JSON + repr-C| FFI["bi-ui-ffi"]
    CLI["Headless CLI (prisma-cli) & MCP (prisma-mcp)"] --> App
    FFI --> App["bi-application (AppSession, Commands, History)"]
    App --> Domain["bi-domain (Pure Types, Invariants, Budgets)"]
    App --> Connectors["bi-connectors (etl-connectors, DirectQuery, Enter Data)"]
    App --> Transform["bi-transform (etl-transform / DataFusion DAG)"]
    App --> Adapter["bi-ravel-adapter (Anti-Corruption Layer)"]
    Adapter --> Ravel["Ravel Semantic Engine"]
    App --> Query["bi-query + bi-jobs (LRU Cache, Cancellation)"]
    App --> Visuals["bi-visuals (Grammar of Graphics Scene)"]
    Visuals --> Render["bi-render (PNG, SVG, PDF, XLSX, PPTX)"]
    App --> Project["bi-project (Persistence, Security, CAS, Interop)"]
    Project --> Libs["inricate-security, inricate-licensing, persistence, obid-core"]
```

Key architectural invariants:

- **Single authoritative session:** All document mutations, semantic model rebuilds, undo/redo history, and query orchestration execute inside `bi_application::AppSession`. The macOS shell, `prisma-cli`, and `prisma-mcp` invoke the exact same application commands.
- **No cloud dependency:** Data ingestion, query evaluation, export, container encryption, and license verification run locally on the user's workstation.
- **No silent data coercion:** Type mismatches during ingestion or invalid formulas are rejected explicitly with structured error classes (`input`, `semantic`, `execution`, `internal`) rather than silently dropping values.
- **Frozen secondary shells:** As recorded in `Applications/Prisma/README.md` and `MASTER_ENGINEERING_SPEC.md`, the native macOS shell (`apps/macos`) is the exclusive active UI priority for V1.0. The cross-platform `crates/bi-ui` (Iced) shell and iPadOS targets remain frozen in the repository.

---

## 2. Primary Use Cases

- **Self-contained offline BI analysis:** Import CSV, TSV, Excel (`.xlsx`), Parquet, JSON/NDJSON, local folders, or read-only SQLite databases into an atomic, portable `.prisma` project directory or archive.
- **Reproducible ETL pipelines:** Clean, filter, cast, aggregate, and join datasets using a typed transformation DAG (`bi-transform`) backed by Apache Arrow and DataFusion.
- **DAX semantic modeling:** Define measures, many-to-one relationships, marked date tables, what-if parameters, and interactive filters evaluated by Ravel.
- **Interactive reporting and high-fidelity export:** Build multi-page dashboards with cross-filtering, slicers, and bookmarks, and export pages or datasets to PNG, raster PDF, selectable-text vector PDF, CSV, XLSX, and PPTX.
- **Headless automation and CI verification:** Automate project initialization, ingestion, transformation, model validation (`validate-model`), measure testing (`test-measures`), snapshots, and exports via `prisma-cli` and `prisma-mcp`.
- **Protected document sharing:** Seal `.prisma` archives with AES-256-GCM authenticated encryption, Argon2id key derivation, Ed25519 cryptographic signatures, and restricted PBIP/tabular exports.

---

## 3. System Requirements and Supported Platforms

| Requirement | Specification | Source Reference |
|---|---|---|
| Operating System (Desktop UI) | macOS 14.0 (Sonoma) or newer | `apps/macos/Package.swift` (`.macOS(.v14)`) |
| Processor Architecture | Apple Silicon (`arm64`) and Intel (`x86_64`) | `tooling/package-macos.sh` |
| Rust Toolchain (Building from Source) | Rust `1.90+` (edition `2024`), Swift `6.0` | `Cargo.toml`, `apps/macos/Package.swift` |
| Default Ingestion Memory Budget | `512 MiB` per table, `1 GiB` per session, `1,000,000` rows/table | `crates/bi-domain/src/limits.rs` |
| Headless Automation | `prisma-cli` and `prisma-mcp` binaries | `apps/cli`, `apps/mcp` |

> **Note:** Windows and Linux desktop UI (`crates/bi-ui` on Iced 0.14) and iPadOS are frozen in V1.0 and do not receive active UI development or packaged installers in the current tree.

---

## 4. Installation and Updates

### Installing the macOS Application Bundle

Decode BI packages `Decode BI.app` and `Decode BI.dmg` using `tooling/package-macos.sh`, which bundles the `Decode BI` executable, `Prisma_Prisma.bundle` localization resources, `libbi_ui_ffi.dylib`, and `Contents/Resources/build.json`.

1. Open `Decode BI.dmg` and drag `Decode BI.app` into `/Applications`.
2. **First launch with Gatekeeper:** In the current source tree (`tooling/package-macos.sh`), the bundle is **ad-hoc signed** (`codesign -s -`) and is **not** signed with a Developer ID certificate or notarized by Apple. On a machine other than the build host, macOS Gatekeeper blocks the first launch:
   - Open **System Settings > Privacy & Security**.
   - Locate the message for `Decode BI.app` and click **Open Anyway**.
   - Confirm when prompted.

### Updates

There is no background auto-updater daemon or remote update check in V1.0. Decode BI performs zero unsolicited network calls. To update to a newer release, replace `Decode BI.app` with the new `.dmg` bundle (or rebuild from source). Existing `.prisma` projects remain compatible across minor versions; opening a project written by a newer `schema_version` than the running application is safely refused to prevent data corruption.

---

## 5. First Launch and Welcome Window

When you launch Decode BI without a project argument, `WelcomeWindowController` opens the Welcome window, providing quick actions backed by `RecentProjectsStore` (stored locally, never inside project files):

- **New Project:** Creates a new `.prisma` project directory using `NewProjectPanel`.
- **Open Project:** Opens an existing `.prisma` project directory or archive.
- **Open Recent:** Lists recently opened project directories on the local machine.
- **Import Data:** Starts a new session and opens the data import flow.
- **Settings:** Opens `SettingsWindowController` to configure workspace layout presets (`WorkspaceProfileID`), appearance (`ShellAppearance`), and keyboard profiles (`KeyProfileKind`).

---

## 6. User Interface Organization (`apps/macos`)

The macOS desktop shell (`apps/macos`) is implemented natively in **Swift 6 and AppKit** (note: it does not use SwiftUI, following Apple HIG with native `NSSplitViewController`, `NSToolbar`, `NSVisualEffectView`, and `NSView` surfaces).

### Main Window Layout

```text
+-----------------------------------------------------------------------+
| NSToolbar (Unified Compact) + CommandRibbonController + BusyBar       |
+------+------------------+------------------------------+--------------+
| View | Sidebar          | Center Surface               | Right Dock   |
| Rail | (SidebarCtrl)    |                              | (RightDock)  |
|      |                  | - Report Canvas + PageStrip  |              |
| 1.   | - Tables         | - Data Grid (DataGridCtrl)   | - Filters    |
| 2.   | - Measures       | - Model Graph (ModelPane)    |   Inspector  |
| 3.   | - What-If Params | - DAX Query Console          | - Unified    |
| 4.   | - Relationships  | - Model Definition (RO)      |   Inspector  |
| 5.   | - Pages          |                              |              |
+------+------------------+------------------------------+--------------+
| StatusBarController (Project status, memory/jobs, layout indicators)  |
+-----------------------------------------------------------------------+
```

### Key Shell Components

| Component | Source Module | Responsibility |
|---|---|---|
| **View Rail** | `Views/ViewRailController.swift` | 48 pt left-edge switcher between the 5 workspace views: **Report**, **Data**, **Model**, **DAX Query**, and **Model Definition** (read-only). |
| **Sidebar** | `Controllers/SidebarController.swift` | Displays tables, columns, measures, what-if parameters, relationships, and pages; provides context menus for authoring measures, marking date tables, opening Data Prep, and managing relationships. |
| **Report Canvas & Page Strip** | `Controllers/CanvasController.swift`, `Views/PageStripController.swift` | Interactive report surface rendering `bi_visuals::Scene` via CoreGraphics, supporting selection, drag/resize, cross-filtering, and bottom page tabs. |
| **Data Grid** | `Controllers/DataGridController.swift` | Virtualized tabular inspection of loaded tables. |
| **Model View** | `Views/ModelPane.swift`, `Views/ModelGraphView.swift` | Diagram view of tables and relationships. |
| **DAX Query Console** | `Views/QueryConsole.swift` | Executes read-only `DEFINE` / `EVALUATE` DAX queries against the loaded Ravel model. |
| **Model Definition View** | `Views/ModelDefinitionView.swift` | Read-only textual view of tables, measures, relationships, and Ravel TMDL metadata. |
| **Right Dock** | `Views/RightDockController.swift`, `Controllers/InspectorController.swift` | Hosts report/page/visual filter cards and the visual formatting/field inspector. |
| **Command Palette** | `Views/CommandPaletteController.swift` | Keyboard-driven quick launcher over `CommandRegistry`. |
| **Menu Bar** | `Shell/ShellMenuBuilder.swift` | Standard macOS menus (`Decode BI`, `File`, `Edit`, `View`, `Canvas`, `Data`, `Report`, `Add`, `Window`, `Help`) mapped to `CommandID`. |

---

## Next Steps

- Follow [Getting Started](./getting-started/) to create your first project, import data, write a measure, and export a report.
- Review [Data Connection](./connectors/) for all supported connectors, authentication, and resource limits.
- Explore [ETL Editor and Data Preparation](./etl-editor/) to transform datasets before modeling.
