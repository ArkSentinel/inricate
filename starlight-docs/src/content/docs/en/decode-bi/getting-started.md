---
title: Getting Started with Decode BI
description: Step-by-step walkthrough to create a project, import data, prepare tables, define relationships and measures, build visuals, filter, save, and export using UI and CLI.
sidebar:
  label: Getting Started
---

This guide walks through a complete end-to-end workflow in Decode BI, showing both the **macOS desktop UI** actions and the equivalent **`prisma-cli`** commands (`Applications/Prisma/apps/cli/src/main.rs`).

> **Note:** `prisma-cli` operates on the exact same `AppSession` and project format as the macOS application. Commands support `--json` for structured output and `--root <dir>` to confine file paths inside a workspace root.

---

## 1. Create a New Project

A Decode BI project is stored as a structured directory containing `prisma.json`, `manifest.json` (in transactional v4 projects), `transforms.json`, `data/*.parquet`, `sources/*.parquet`, and `journal/`.

### macOS UI

1. In the Welcome window, click **New Project**, or choose **File > New Project...** (`Cmd+N`).
2. Enter a project name and choose a destination folder in `NewProjectPanel`.
3. Decode BI creates the project directory, acquires an advisory lock (`journal/project.lock`), and opens an empty report with `Page 1`.

### CLI Equivalent

```bash
prisma-cli project init ./sales_demo --name "Sales Demo"
```

---

## 2. Import Data

You can import tabular files (`csv`, `xlsx`, `sqlite`, `parquet` in the macOS import sheet; `csv`, `parquet`, `json` in `prisma-cli import`) or type/paste small tables directly via **Enter Data**.

### macOS UI

1. Choose **File > Import...** (or click **Import Data** in the Welcome window / ribbon).
2. In `ImportSheetController`, select the source kind (`CSV`, `Excel`, `SQLite`, or `Parquet`), choose the file, and specify a sheet or table/object name if required (`Excel` and `SQLite`).
3. Click **Preview** to inspect the inferred schema and leading rows without loading the entire file into memory.
4. Enter a table name and click **Import**.

### CLI Equivalent

```bash
prisma-cli import ./sales_demo csv ./Documentation/datasets/sales.csv --table Sales
prisma-cli import ./sales_demo csv ./Documentation/datasets/products.csv --table Products
```

Verify the loaded tables and metadata without reading rows:

```bash
prisma-cli project info ./sales_demo --json
```

---

## 3. Prepare Data (ETL)

If your imported tables require column selection, filtering, renaming, type casting, aggregation, or joins, use the Data Prep editor (`DataPrepSheet`) or `prisma-cli transform`.

### macOS UI

1. Right-click a table in the sidebar (or choose **File > Data Prep...**).
2. Select a query from the left **Queries** list (or click **New Query** / **Register CSV**).
3. In the right-hand step builder, choose an operation (`Select Columns`, `Filter Rows`, `Rename Column`, `Cast Column`, `Group Aggregate`, or `Join`), fill in the parameters, and click **Add Step**.
4. Click **Preview** to execute the pipeline up to the active step (bounded to 200 preview rows) and inspect column statistics in the **Column Profile** pane.
5. Click **Apply** to materialize the pipeline into the semantic model in a single transactional step.

### CLI Equivalent

```bash
prisma-cli transform ./sales_demo sales_clean sales \
  '{"FilterRows":{"Gt":["amount",{"Literal":{"Float":0.0}}]}}'
```

See [ETL Editor and Data Preparation](../etl-editor/) for the full list of `TransformOp` JSON schemas.

---

## 4. Build Relationships

Relationships propagate filters from lookup tables ("one" side) to fact tables ("many" side).

### macOS UI

1. Switch to the **Model** view using the left View Rail or open the **Relationships** section in the sidebar.
2. Right-click **Relationships** and choose **Add Relationship...** (`RelationshipSheet`).
3. Select the **Many Table** and **Many Column** (for example `Sales[product_id]`), then the **One Table** and **One Column** (for example `Products[id]`).
4. Confirm to create the active many-to-one relationship.

> **Important:** Decode BI enforces at most one active relationship per pair of tables and rejects cyclic relationship paths at creation time. Double-clicking or using the context menu on an inactive parallel relationship activates it and atomically deactivates its sibling.

---

## 5. Create Measures

Measures are dynamic DAX calculations evaluated in the active filter context by Ravel.

### macOS UI

1. In the sidebar, right-click the **Measures** section and select **New Measure...** (`MeasureSheet`), or choose a template from **Quick Measure** (Sum, Average, Row Count, Distinct Count, Ratio via `DIVIDE`, Year-to-Date, or Previous Year Difference).
2. Enter a measure name (for example `Total Sales`) and a DAX formula:
   ```dax
   SUM(Sales[amount])
   ```
3. Click **Validate** to check syntax and schema references against Ravel inline.
4. Click **Save** when validation succeeds.

### CLI Equivalent

You can evaluate an existing measure or register and evaluate a formula directly:

```bash
prisma-cli query ./sales_demo --measure "Total Sales" --formula "SUM(Sales[amount])"
```

To group by a dimension column (`Table[Column]`):

```bash
prisma-cli query ./sales_demo --measure "Total Sales" --dimension "Products[category]" --json
```

You can also validate the entire semantic model and inspect the dependency graph:

```bash
prisma-cli validate-model ./sales_demo --json
```

---

## 6. Create Visualizations

### macOS UI

1. Switch to the **Report** view on the View Rail.
2. Choose **Add > Add Visual...** (or use the toolbar/ribbon button) to open `VisualSetupSheet`.
3. Select a visual type (for example `Bar`, `Line`, `Table`, `Matrix`, `KPI Card`, `Scatter`, or `Slicer`).
4. Assign a dimension column (when applicable) and one or more measures.
5. Drag, resize, align (**Canvas > Align**), or reorder (**Canvas > Order**) visuals on the page surface. Add additional pages using **File > New Page** or the bottom `PageStripController`.

---

## 7. Apply Filters and Interactive Selection

Decode BI supports three filter scopes and interactive page filtering:

- **Filter Cards (`RightDockController`):** Add **Visual**, **Page**, or **Report** filters using operators such as include, exclude, equals, greater than, greater than or equal, less than, and less than or equal.
- **Slicers:** Place a `Slicer` visual bound to a column (for example `Products[category]`) and click tiles to filter all visuals on the current page. Clicking all tiles clears back to unfiltered state; selecting none clears via `SetSlicerSelection`.
- **Cross-Selection:** Click a bar, line point, scatter marker, table row, or matrix cell to cross-filter or highlight other visuals on the page. Click empty canvas space or press `Escape` to clear the live cross-selection.

---

## 8. Save, Snapshot, and Reopen

### macOS UI

1. Choose **File > Save** (`Cmd+S`) to atomically write `prisma.json`, `transforms.json`, `data/*.parquet` sidecars, and `manifest.json` with SHA-256 checksums.
2. Optionally open **File > Version History...** (`VersioningSheet`) to commit a named Content-Addressed Storage (CAS) snapshot, compare semantic diffs, or create a branch.
3. Optionally open **File > Document Security...** (`DocumentSecuritySheet`) to seal an encrypted `.prisma` container.

### CLI Equivalent

```bash
# Commit an incremental CAS snapshot
prisma-cli snapshot ./sales_demo --message "Baseline sales model"
```

When reopening a project directory, Decode BI checks `journal/project.lock`, verifies manifest checksums (for transactional v4 bundles), and reloads embedded Parquet sidecars before falling back to external source paths.

---

## 9. Export Results

Decode BI exports report pages (visual output) and tabular datasets.

### macOS UI

From **File > Export**:

- **Export PNG...** (`ExportFormat::Png`)
- **Export PDF...** (`ExportFormat::Pdf` — rasterized single page)
- **Export Vector PDF...** (`ExportFormat::VectorPdf` — selectable text)
- **Export Workbook...** (`.xlsx`)
- **Export Presentation...** (`.pptx`)
- **Export CSV...** (`.csv`)

### CLI Equivalent

```bash
# Export first page as selectable-text Vector PDF
prisma-cli export ./sales_demo --format vector_pdf --out ./out/report.pdf --overwrite

# Export first page as 2x HiDPI PNG
prisma-cli export ./sales_demo --format png --scale 2.0 --out ./out/report.png --overwrite

# Export PowerPoint presentation
prisma-cli export ./sales_demo --format pptx --out ./out/report.pptx --overwrite

# Export Excel workbook for a table
prisma-cli export ./sales_demo --format xlsx --table Sales --out ./out/sales.xlsx --overwrite

# Export table rows as CSV
prisma-cli export ./sales_demo --format csv --table Sales --out ./out/sales.csv --overwrite
```

---

## Next Steps

- Learn about all 13 `etl-connectors`, DirectQuery, and Enter Data in [Data Connection](../connectors/).
- Explore [Semantic Modeling](../semantic-modeling/) to understand evaluation contexts and diagnostics.
- Protect sensitive projects using [Document Security](../security/).
