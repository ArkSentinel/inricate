---
title: Decode BI User Manual
description: "What Decode BI is, what you can do with your data, and how to get started on macOS and iPad."
sidebar:
  label: Introduction
---

**Decode BI** is a **local-first** business intelligence app: import your data, prepare it, build a model and DAX measures, design interactive reports, and export them — all on your device, with no cloud account and no telemetry.

It is available for **macOS 14 or later** (Apple Silicon) and **iPadOS 18 or later**. You can start with the included demo or import your own files.

![Decode BI Commercial Control Tower](/assets/images/bi-studio/decode-bi-torre-control-2026.webp)

## What you can do

- **Import data:** CSV, Excel, Parquet, JSON, SQLite, local folders, and hand-entered data.
- **Prepare tables:** filter rows, select or rename columns, change types, group, and join tables with the visual steps editor.
- **Model:** create table relationships, mark a date table, write DAX measures, and add what-if parameters.
- **Build reports:** KPI cards, line, bar, column, area, pie, donut, funnel, map, table, matrix, slicers, and more.
- **Interact:** filter with slicers, click to cross-filter other visuals, use bookmarks, and move between pages.
- **Export:** PNG, PDF, vector PDF, SVG, Excel, and CSV; desktop also exports PDF and PPTX.
- **Work offline:** projects, data, and history stay on your device.

## Getting started

1. **Install the app** for macOS or iPad from the store.
2. **Open a sample project** or create a new one.
3. Follow [Getting started](./getting-started/) to import data, create your first measure, and build a report.

The **Commercial Control Tower** shown above is a demo page with synthetic data: four KPI cards with target and trend, filters for year, category, and segment, plus compliance and executive readout panels.

## Interface at a glance

| Area | What it is for |
|---|---|
| **Left sidebar** | Switch between **Report**, **Data**, **Model**, **DAX Query**, and **Model Definition** views. |
| **Toolbar** | Create projects, import data, add visuals, create measures, undo/redo, and export. |
| **Workspace** | Shows the report, data grid, or model diagram for the active view. |
| **Right panel** | Configures visuals (fields and formatting), filters, and interactions. |
| **Page panel (bottom)** | Switch pages, add pages, or duplicate the current page. |

In **Report** view, select any card or chart to change its formatting; the **slicers** in the left rail filter the page and all visuals update automatically.

## Interface highlights

- **Clear KPIs:** cards show the main value, target, and variance; green when the value meets its target and red when it does not.
- **Touch and keyboard filters:** on iPad tap a value to select it; on macOS click. With a keyboard, Cmd/Ctrl+click adds or removes values for multi-select.
- **Themes:** choose a light, dark, or high-contrast theme in report settings.

## Requirements

| | macOS | iPad |
|---|---|---|
| OS | macOS 14 (Sonoma) or later | iPadOS 18 or later |
| Processor | Apple Silicon | iPad compatible with iPadOS 18 |
| Connection | Not required to work | Not required to work |
| Account | Not required | Not required |

## More help

- [Getting started](./getting-started/)
- [Visualizations](./visualizations/)
- [Connectors and data sources](./connectors/)
- [Modeling and DAX measures](./semantic-modeling/)
- [Data preparation (ETL)](./etl-editor/)
- [Support and troubleshooting](./support/)
- [DAX compatibility](/docs/bi/en/ravel/compatibility/)
- [DAX function reference](/docs/bi/en/ravel/functions/)
