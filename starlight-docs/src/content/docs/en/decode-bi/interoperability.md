---
title: Formats and interoperability
description: "Which formats you can import and export in Decode BI and what to expect when exchanging files with other tools."
sidebar:
  label: Formats and interoperability
---

Decode BI works with open, standard formats so you can move data and results to other tools.

## Import

- **Data:** CSV, TSV, Excel (`.xlsx`), Parquet, JSON/NDJSON, SQLite, and supported databases.
- **Projects:** `.prisma` project folder or archive and `.prismat` templates.
- **Models from other tools:** TMDL / `model.bim` (common subset of tables, columns, measures, and relationships) and PBIP/PBIT partially.
- **Themes:** you can import a Power BI theme (color and background subset) and save it as a report theme.

## Export

- **Pages:** PNG, PDF (raster or vector with selectable text), SVG, and PPTX.
- **Data:** CSV and Excel (`.xlsx`).
- **Projects:** `.prismat` template or `.prisma` project to open on another device with Decode BI.
- **Tables and matrices:** export to Excel/CSV respecting active filters.

## What to expect when exchanging files

- **Native roundtrip:** a project exported and reopened in Decode BI preserves data, model, pages, and formatting.
- **TMDL / PBIP:** import is useful for bringing in models and measures, but not every visual feature from other tools translates; review the result.
- **Vector PDF export:** keeps selectable text; raster is lighter and more compatible.
- **Excel:** importing reads values, not formulas or charts.
- **Security:** if a project has roles or hidden columns, restricted exports may omit or redact data according to the defined policy.

## Recommendations

- Always keep the original project before importing or exporting to another format.
- Check totals and filters after any conversion.
- To share with people who do not use Decode BI, export to PDF/Excel or provide a `.prismat` template without data.
