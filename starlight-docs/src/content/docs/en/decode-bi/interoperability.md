---
title: Interoperability and Formats
description: Import and export formats in Decode BI — project files, templates, TMDL, model.bim, PBIP/PBIR, PBIT, OBID, CSV, Excel, Parquet, PNG, PDF, SVG, PPTX, HTML — with honest status and limits.
sidebar:
  label: Interoperability and Formats
  order: 10
---

Decode BI reads and writes its own project format and a set of interchange formats so you can bring models in from other tools or hand your work to other applications. This page states plainly what each format can do, what is limited and how to run the import or export from the app.

> **Honest status:** Interchange files are produced and validated by Decode BI itself. Compatibility with third-party products such as Power BI Desktop or SQL Server Analysis Services is **not certified**, except for standard formats read by ordinary viewers (CSV, XLSX, Parquet, PNG, PDF, SVG, PPTX). There is no claim of parity with Power BI.

## Where to find the commands

| Purpose | Menu |
|---|---|
| Import an interchange format | **File > Import Format**, then choose the format |
| Export an interchange format | **File > Export Format**, then choose the format |
| Export a report page, workbook, presentation, CSV or HTML | **File** menu (see [Exporting and Printing](../exporting/)) |
| Save a copy of the model as TMDL | **View > Model Definition** (`Cmd+5`), then **Save TMDL…** |
| Report theme | **View > Report Theme > Import Theme…** / **Export Theme…** |

Folder-based formats (PBIP, TMDL) ask you to pick or create a folder; file-based formats use a save panel.

## Compatibility matrix

| Format | Import | Export | Status | Notes and limits |
|---|---|---|---|---|
| **Project folder / `.prisma` archive** | Yes | Yes | Native, lossless | Full project: report, model, queries, cached data, history. Encrypted containers open with **File > Open Encrypted Project…** |
| **`.prismat` template** | Yes | Yes | Native | Schema, measures, relationships, report layout and queries **without data rows**; visuals need data refreshed after opening. Use **File > New from Template (.prismat)…** / **Export Template (.prismat)…** |
| **`.obid` (draft)** | Yes | Yes | Local draft format | Open Business Intelligence Document `0.1.0-draft`. Full round trip through the embedded project snapshot; standalone OBID files reconstruct tables, measures, relationships, pages and mapped visuals. Unknown visual types fall back to a table with a warning |
| **TMDL folder** | Yes | Yes | Supported; read-only in the app | Imports `database.tmdl`, model and tables, relationships and measures; exports a deterministic folder. Types collapse to double, string, boolean or variant; cardinality and cross-filter extensions are not exported. The **Model Definition** view is read-only: edit in the Model view or Measure sheet |
| **`model.bim`** | Yes | Yes | Supported | Tabular JSON (compatibility level 1604) with tables, columns, measures and relationships; partitions, roles, perspectives and calculation groups are not written |
| **PBIP folder (+ PBIR pages)** | Yes | Yes | Partial | Imports the semantic model (TMDL subset) and pages; imported PBIR visuals are mapped to **Table** with a default size, so visual types, bindings and filters are not preserved on import. Export writes a deterministic PBIP + PBIR + TMDL folder |
| **PBIR** | Yes (inside PBIP) | Yes | Partial / lossy import | Page names and IDs are kept; imported visuals become **Table** |
| **`.pbit` template** | Yes | Yes | Partial import | Import reads the model definition only; report layout and Power Query M queries are ignored. Export writes a template with model and report summary |
| **`.pbix`** | **No** | No | Not supported | Reading or writing `.pbix` files is not implemented. In another tool, save the model as PBIP/TMDL, `model.bim`, or export CSV/Parquet, then import those |
| **Power Query M scripts** | **No** | No | Not supported | M scripts are not translated automatically into Decode BI queries. Rebuild the steps in [DataPrep](../etl-editor/) or write them in the DTL editor |
| **CSV / TSV** | Yes | Yes (tables) | Supported | Import options: delimiter, encoding, headers. Memory and row limits apply; mixed-type columns are rejected. Export from the Data view with **Export Full Table as CSV…** |
| **Excel (`.xlsx`)** | Yes | Yes | Supported | Import requires a sheet name; formulas without cached values import blank. Export writes one sheet per queryable visual with numeric values |
| **Parquet** | Yes | No (UI export) | Supported import | Best format for large files; nested types unsupported by the model are rejected |
| **JSON / NDJSON** | Yes | No | Supported import | Flat records only; nested structures are rejected |
| **XML / PDF / Folder** | Yes | No | Supported import | Tabular extraction depends on structure; review the import preview |
| **PNG, raster PDF, Vector PDF, SVG** | No | Yes | Export only | Page images; Vector PDF keeps selectable text with character-coverage limits |
| **PPTX** | No | Yes | Export only | One slide per page, each as a picture (not editable in PowerPoint) |
| **HTML web page / web code bundle** | No | Yes | Export only | Advanced output for the web; review before sharing |

## Import a model or template

1. Open or create a project.
2. Choose **File > Import Format** and pick the format:
   - **Import OBID (.obid)…**
   - **Import PBIP Folder…**
   - **Import PBIT Template…**
   - **Import PBIX File (schema only)…** (listed in the menu; `.pbix` support is not implemented in this version, so do not rely on it)
   - **Import TMDL Folder…**
   - **Import Model BIM (.bim)…**
3. Select the file or folder. When the import finishes, a report sheet lists the imported parts, preserved extensions and any compatibility warnings.
4. For **templates** (`.prismat`), use **File > New from Template (.prismat)…** and choose where to create the new project. Data rows are not included; import or refresh the sources.
5. Check the model in the **Model** view and review any warnings before building visuals.

## Export a model or template

1. Open the project and choose **File > Export Format**:
   - **Export Template (.prismat)…**
   - **Export OBID (.obid)…**
   - **Export PBIP + PBIR…**
   - **Export PBIT Template…**
   - **Export TMDL Folder…**
   - **Export Model BIM (.bim)…**
2. Choose the destination file or folder in the panel.
3. Review the export report with the number of exported parts and any warnings. Some exports ask you to save the project first so the latest state is written.

To save a copy of just the model text, open **View > Model Definition** (`Cmd+5`) and click **Save TMDL…**.

## What is intentionally not supported

- **`.pbix`** files — not implemented.
- **Power Query M** script import — not implemented; rebuild queries with DataPrep/DTL.
- **Full-fidelity Power BI report import** — PBIR pages and visuals are not recreated; imported visuals become plain tables.
- **TMDL write-back from the code view** — the TMDL view is read-only; edit through the Model view, Modeling sheet and Measure sheet.
- **Calculated columns, calculated tables, calculation groups, perspectives, partitions and roles in TMDL/`model.bim` export** — only tables, columns, measures and relationships are written.

## Technical note (for developers)

`.prisma` working folders use schema version 4 with a SHA-256 manifest and embedded Parquet sidecars; `.prisma` ZIP containers store Parquet uncompressed and JSON/text deflated with path-traversal, symlink and decompression-ratio guards. TMDL export writes `database.tmdl`, `model.tmdl`, `tables/*.tmdl` (unassigned measures in `_measures.tmdl`) and `relationships.tmdl`. PBIP export writes `<name>.pbip`, `<name>.SemanticModel/definition` and `<name>.Report/definition/pages`. OBID export writes `extensions/prisma/project.json`, `semantic/model.json`, `reports/report.json` and `data/*.parquet`. The machine-readable source is `Documentation/catalogs/format-compatibility.json`.

## Next steps

- [Exporting and Printing](../exporting/)
- [Import Data and Connectors](../connectors/)
- [Prepare Data with DataPrep and DTL](../etl-editor/)
- [Troubleshooting](../troubleshooting/)
