---
title: CADecode Documentation
description: Official technical manual for CADecode (codename PLANO), Inricate's native local-first 2D CAD for macOS and iOS/iPadOS.
---

CADecode is a native, local-first 2D CAD application for macOS 14.0+ (Apple Silicon) and iOS/iPadOS, built with a SwiftUI, AppKit, and Metal (`MTKView`) interface over a Rust geometry and command core.

## Key Pillars

- **Local-First & Offline:** Zero cloud account, zero telemetry, and atomic versioned project storage (`cad-project` via `Libraries/Persistence`).
- **DXF-First Interchange:** In-house DXF reader and writer (`cad-io-adapter`) supporting R2000 (AC1015), R2010 (AC1024), and R2018 (AC1032) with explicit import reporting (`document.import_report`).
- **Headless Parity:** Every UI action dispatches through `cad-application` (`CommandRegistry`), exposing identical behavior in the desktop/mobile UI, `cad-cli`, and `cad-mcp-server`.
- **Perpetual License Target:** Designed around a USD 29.99 perpetual license with no subscription and no per-unit royalties.

## Pre-Release Notice

CADecode is currently in active pre-release development. Public Apple-notarized DMG and Mac App Store builds are pending Developer ID signing, notarization, and final V0 verification.
