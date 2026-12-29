---
title: Decode BI User Manual
description: User guide for Decode BI on macOS and Windows (Microsoft Store coming soon) — what the app is, who it is for, where to start, requirements, availability, platform differences, and an index of common tasks.
sidebar:
  label: User Manual
  order: 1
---

**Decode BI** is Inricate's local-first business intelligence app for macOS and Windows. You import data from files or databases, clean it with DataPrep and DTL, relate tables in a semantic model, write DAX measures, build interactive pages, and export the result — all on your device, with no account, no cloud service and no telemetry.

> **Availability:** Decode BI is **coming soon to the Mac App Store and Microsoft Store at USD 19.99**, a one-time purchase with no subscription, in-app purchases or trial. Until each store release is published there is no download link; the installation steps in [Getting Started](getting-started/) and [Platforms and Windows Installation](platforms/) apply as soon as each release is available. See [Licensing](licensing/) for details.

## Who is it for

- Analysts, controllers and consultants who want Power BI-style desktop reporting without sending data to a cloud account.
- Small teams that work with CSV, Excel, Parquet, SQLite or local SQL databases and need a repeatable path from raw table to report.
- Anyone who needs a report they can print, share as PDF or PNG, or hand off as Excel, PowerPoint or TMDL/PBIP files.

## Requirements at a glance

| Item | Detail |
|---|---|
| Operating system | macOS 14.0 (Sonoma) or later on Apple Silicon (arm64); Windows 10 version 2004 (build 19041) or later / Windows 11 x64 (Microsoft Store, coming soon) |
| Computer | Any Mac that supports macOS 14.0 (Sonoma) or later; on Windows, an x64 PC |
| Account | None required for the app; an Apple Account is only needed to buy it on the Mac App Store, or a Microsoft account to buy it on Microsoft Store |
| Network | Not required. Network is used only for sources you configure (HTTP/API, PostgreSQL, MySQL, SQL Server) or if you enable your own AI provider in Settings |
| Languages | English and Spanish interface; number and date formats for System, English (United States), English (United Kingdom) and Spanish (Spain) |
| Storage | Projects are folders on your device; keep them in a location you back up |

## Start here

| If you want to… | Read |
|---|---|
| Install the app and build a first report step by step | [Getting Started](getting-started/) |
| Compare platforms and install on Windows when available | [Platforms and Windows Installation](platforms/) |
| Follow a longer guided exercise | [Tutorials](../tutorials/) |
| Create, open, save and recover projects | [Projects and Files](projects/) |
| Import CSV, Excel, Parquet, SQLite or databases | [Import Data and Connectors](connectors/) |
| Clean, filter, join and reshape tables | [Prepare Data with DataPrep and DTL](etl-editor/) |
| Relate tables and write DAX measures | [Semantic Model and DAX Measures](semantic-modeling/) |
| Pick and format the right visual | [Visualizations](visualizations/) |
| Filter, slice and cross-highlight | [Filters and Interactions](filtering-interactions/) |
| Export or print a page | [Exporting and Printing](exporting/) |
| Exchange TMDL, PBIP, OBID, Excel or CSV files | [Interoperability and Formats](interoperability/) |
| Change theme, language, autosave or the AI provider | [Settings](settings/) |
| Protect data, credentials and exports | [Security and Privacy](security/) |
| Manage roles, RLS, DLP, alerts, forecast or audit | [Governance for Users](governance/) |
| Undo, restore a snapshot or create a branch | [Versions and History](versioning/) |
| Learn the keyboard shortcuts | [Keyboard Shortcuts](shortcuts/) |
| Fix an error message | [Troubleshooting](troubleshooting/) |
| Contact support or read the FAQ | [Support](support/) |
| Understand purchase, updates and licensing | [Licensing](licensing/) |

## How this manual is organised

- Every page starts with what the feature is for and when to use it, then gives numbered steps with the exact labels you see in the app.
- Screenshots use a synthetic sample project from macOS; your data and project names will differ. The Windows build is coming soon to Microsoft Store; see [Platforms and Windows Installation](platforms/) for its requirements, shortcuts and platform differences.
- Most menu paths and shortcuts in this manual describe the macOS app. On Windows the desktop shell uses `Ctrl` shortcuts, Windows Credential Manager and MSIX packaging; see [Platforms and Windows Installation](platforms/). The app is called **Decode BI** throughout. You may see “Prisma” in the technical reference for internal engine or file-format names (for example, the `.prisma` project format), never as the app name.
- Reference material lives outside this manual: [Ravel DAX functions](../ravel/functions/), [ETL functions](../etl/functions/), [transform operations](../etl/operations/), and [developer documentation](../developers/).

## A typical workflow

1. **Create a project** — [Projects and Files](projects/).
2. **Import data** — [Import Data and Connectors](connectors/).
3. **Prepare it** — [Prepare Data with DataPrep and DTL](etl-editor/) if the raw tables need cleaning or combining.
4. **Model it** — add relationships, a date table and measures in [Semantic Model and DAX Measures](semantic-modeling/).
5. **Build pages** — visuals in [Visualizations](visualizations/), filters and interactions in [Filters and Interactions](filtering-interactions/).
6. **Share it** — [Exporting and Printing](exporting/) or [Interoperability and Formats](interoperability/).
