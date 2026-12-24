---
title: Decode Flow
description: Local-first visual ETL and data workflow designer for macOS, built in Rust, Apache Arrow, DataFusion, and SwiftUI.
---

**Decode Flow** (internal codename `Trama`) is Inricate's native macOS desktop application for building, running, and inspecting repeatable data workflows without cloud dependencies or telemetry.

## Highlights

- **183 runnable tools** across Preparation, Transform, Join, Parse, Data Investigation, Time Series, Prescriptive, and Spatial categories.
- **221 cataloged functions** (215 callable + 6 syntax metadata entries).
- **Bounded-memory streaming**: 10/10 release reference pipelines run 10M rows x 20 columns under 2 GiB RSS on Apple Silicon.
- **Read/write formats**: CSV/TSV, JSON, Parquet, deterministic XLSX, and transactional SQLite.
- **Database connectors**: TLS-verified engine connectors for PostgreSQL, MySQL, and SQL Server.
- **Isolated Keychain**: credentials live under `com.arksentinel.trama.credentials`, separate from Decode BI (`com.prisma.bi.credentials`), and are never written inside workflow JSON.
- **CLI and unified MCP server**: run and validate the exact same workflows headlessly over the single Rust execution plane.

## Quick Start

1. Open **Decode Flow** on macOS 14.0+ (Apple Silicon).
2. Manage database or API secrets in **Settings -> Credentials (macOS Keychain)**.
3. Add tools from the palette, wire ports, configure parameters in the Inspector, and run.
4. Inspect output pages and page-scoped column profiles directly in the Preview pane.

## Security Model

- Workflow files store credential **reference IDs only**, never secret values.
- File I/O is confined to granted roots in CLI and MCP automation modes.
- HTTP connectors and `Download` enforce SSRF target blocking and connect-time DNS rebinding protection.
- SQL identifiers and literals are escaped per dialect.

## Known Pre-Release Limits (0.1.0)

- Live PostgreSQL/MySQL container reads enforce strict TLS verification (`VerifyCa`) and reject self-signed container certificates unless a trusted CA is supplied.
- App Store notarization requires completing the distribution review after local Developer ID signing.
- Independent empirical parity probing against Alteryx Designer (`EMP-001..054`) remains unexecuted (`PENDING-NO-INSTALL`).
