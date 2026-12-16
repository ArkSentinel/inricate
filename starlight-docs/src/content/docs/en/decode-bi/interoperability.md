---
title: Interoperability and Formats
description: Import, export, roundtrip, structural conformance, semantic equivalence, and external compatibility boundaries for .prisma, .prismat, .obid (draft), TMDL, model.bim, PBIP, PBIR, .pbit, CSV, XLSX, Parquet, PPTX, PNG, PDF, SVG, PBIX, and Power Query M.
sidebar:
  label: Interoperability
---

Decode BI supports native project containers, portable templates, open draft interchange (`.obid`), textual semantic formats (`TMDL`, `model.bim`, `PBIP`/`PBIR`), `.pbit` templates, tabular data formats (`CSV`, `XLSX`, `Parquet`), and visual document exports (`PNG`, `PDF`, `Vector PDF`, `PPTX`, `SVG`).

To avoid misleading compatibility claims, this page strictly separates five verification levels:

1. **Import / Export:** Whether Decode BI reads or writes the format.
2. **Roundtrip:** What survives an Export -> Import (or Import -> Export) cycle inside Decode BI.
3. **Structural Conformance:** Adherence to container layout, JSON schemas, or text syntax validated by internal tests.
4. **Semantic Equivalence:** Preservation of data types, measures, relationships, and report layout semantics.
5. **Verified External Compatibility:** Whether the output has been tested against external third-party runtimes (such as Power BI Desktop or Analysis Services).

The machine-readable catalog is maintained at [`Documentation/catalogs/format-compatibility.json`](/assets/data/format-compatibility.json).

---

## 1. Compatibility Matrix

| Format | Import | Export | Roundtrip | Structural Conformance | Semantic Equivalence | Verified External Compatibility |
|---|---|---|---|---|---|---|
| **`.prisma`** (dir & ZIP) | Yes | Yes | Lossless | Verified (`bi-project`) | Authoritative native format | Native Decode BI only |
| **`.prismat`** (template) | Yes | Yes | Lossless (schema/layout/DAG; zero data) | Verified (`bi-project`) | Exact schema & DAG without rows | Native Decode BI only |
| **`.obid`** (Draft `0.1.0-draft`) | Yes | Yes | Full via `extensions/prisma/project.json`; partial via OBID profiles | Validated (`obid-core` / `obid-validator` JSON Schema 2020-12) | Tables, columns, relationships, DAX measures, pages; unknown visuals -> `Table` | Local-only draft (`Libraries/obid`) |
| **TMDL** | Yes | Yes | Core subset lossless | Internal tests (`tmdl_pbip.rs`) | Coarse types (`double`, `string`, `boolean`, `variant`), measures, `fromColumn`/`toColumn` | Not externally certified against TOM/SSAS |
| **`model.bim`** (TMSL JSON) | Yes | Yes | Core subset lossless | Internal tests (`tmdl_pbip.rs`) | Core tables, columns, measures, relationships (`compatibilityLevel: 1604`) | Not externally certified against SSAS |
| **PBIP** | Yes | Yes | Semantic subset + pages; visual types degrade | Internal deterministic Git tests | Model via TMDL subset; pages & `customPbirMeta` preserved | Not tested against Power BI Desktop binary |
| **PBIR** | Partial | Yes | Lossy (all imported visuals become `Table`) | Internal JSON layout (`pbir-v1`) | Page names & IDs preserved; visual types/bindings/filters not parsed on import | Not externally certified |
| **`.pbit`** | Partial (`DataModelSchema` BIM only) | Yes | Lossy (`DataModelSchema` only; layout/M ignored on import) | Internal ZIP/BIM tests | Schema/measures via BIM; `Report/Layout` and `DataMashup` not imported | Not externally certified against Power BI Desktop |
| **`.pbix`** | **No** | **No** | No | Not implemented (`REQ-INT-04`) | Not implemented | None |
| **Power Query M** | **No** | **No** | No | Not implemented (`REQ-INT-05`) | Not implemented | None |
| **CSV** | Yes | Yes | Lossless (for typed non-mixed columns) | RFC 4180 (`csv` crate) | Exact within `MemoryBudget` | Standard RFC 4180 tools |
| **XLSX** | Yes | Yes | Values only (no formulas/charts) | OpenXML ZIP + `calamine` / `bi-render::office` | Cached values + ISO-8601 dates | Standard OpenXML readers |
| **Parquet** | Yes | Yes | High fidelity for scalar Arrow types | Arrow 59 / Parquet 59 | Exact columnar interchange for supported types | Standard Arrow/Parquet tools |
| **PPTX / PNG / PDF / SVG** | Export-only | Yes | N/A | `bi-render` / `graphics-render` tests | WYSIWYG visual/page output | Standard viewers (see Vector PDF limits) |

---

## 2. Explicit Interoperability Limitations

> **Critical Boundaries (V1.0):**
>
> 1. **`.pbix` is NOT supported:** Reading or writing `.pbix` files (which embed proprietary compressed ABFv2 / VertiPaq binary databases) is **not implemented** (`REQ-INT-04` is `RESEARCH` / `NOT_STARTED`). Export models from external tools into `PBIP`/`TMDL`, `model.bim`, or raw `CSV`/`Parquet` files instead.
> 2. **Power Query M translation is NOT supported:** Translating Power Query M scripts into Decode BI `TransformGraph` pipelines is **not implemented** (`REQ-INT-05` is `RESEARCH` / `NOT_STARTED`). While `etl-transform` includes an internal M parser/evaluator module, no `.pbix`/`.pbit` `DataMashup` translation pipeline exists in Decode BI.
> 3. **PBIR import maps visuals to `VisualKind::Table`:** In `bi_project::tmdl_pbip::import_pbip_directory` (`tmdl_pbip.rs:531-536`), every imported PBIR visual is instantiated as `VisualKind::Table` with a default `(0, 0, 320, 200)` rectangle. Unknown `customPbirMeta` nodes are preserved in `journal/pbir_preservation_bag.json` (`InteropPreservationBag`).
> 4. **`.pbit` import uses BIM (`DataModelSchema`) only:** `import_pbit_archive` (`tmdl_pbip.rs:604-633`) extracts `DataModelSchema` and delegates to `import_model_bim`. Report pages from `Report/Layout` and M queries from `DataMashup` are not imported.
> 5. **`.obid` is a local-only draft:** `.obid` implements the `0.1.0-draft` specification in `Libraries/obid`. See OBID Specification Overview.

---

## 3. Native and Draft Container Formats

### `.prisma` (Working Directory and Archive)

- **Working directory:** Contains `prisma.json` (`SCHEMA_VERSION = 4`), `manifest.json` (`ProjectManifestV4` with SHA-256 checksums), `transforms.json`, `data/*.parquet`, `sources/*.parquet`, `journal/`, and `history/`.
- **ZIP archive (`export_prisma_archive` / `import_prisma_archive`):** Stores `data/*.parquet` uncompressed (`Stored`) for zero re-compression overhead and compresses JSON/text (`Deflated`), excluding `journal/` and `staging/`. Enforces path-traversal, symlink, and ZIP-bomb checks (`MAX_ARCHIVE_BYTES = 8 GiB`, `MAX_ENTRY_BYTES = 2 GiB`, `MAX_COMPRESSION_RATIO = 100.0`).
- **Encrypted container:** Wrapped in AES-256-GCM chunks with Argon2id / Keychain DEK wrapping (see [Document Security](../security/)).

### `.prismat` (Portable Template, `DOC-04`)

Exports schema, measures, relationships, report pages/visuals, and optional `transforms.json` into a ZIP archive with `template_manifest.json` (`PRISMAT_FORMAT_VERSION = 1`, `data_stripped = true`, `document_sha256`). Embedded data rows and credentials are excluded.

### `.obid` (Open Business Intelligence Document — Draft)

- **Export (`prisma-cli export-obid <dir> --out <file.obid>`):** Writes `extensions/prisma/project.json` (for lossless Decode BI roundtrip), `semantic/model.json`, `reports/report.json`, and `data/*.parquet`, plus any previously preserved `journal/obid_preserved.json` manifest extensions.
- **Import (`prisma-cli import-obid <file.obid> --dest <dir>`):** Uses `extensions/prisma/project.json` if present, or reconstructs tables, columns, DAX measures, relationships, pages, and mapped visuals from standard OBID parts, emitting an `InteropDiagnosticReport` with warnings for unmapped visual types (falling back to `Table`), non-DAX measure dialects, or OBID calculation groups.

---

## 4. Semantic & Report Interchange (TMDL, `model.bim`, PBIP/PBIR, `.pbit`)

All commands are available in macOS under **File > Import Interop / Export Interop** (`ShellMenuBuilder.swift`), `ProSheets.swift` (`InteropReportSheet`), and `prisma-cli`:

```bash
# Export deterministic PBIP + PBIR + TMDL directory
prisma-cli export-pbip ./sales_demo --out ./out_pbip

# Export PBIT template (DataModelSchema + Report/Layout summary)
prisma-cli export-pbit ./sales_demo --out ./out_template.pbit
```

- **TMDL (`export_tmdl_directory` / `import_tmdl_directory`):** Writes/reads `database.tmdl` (`compatibilityLevel: 1604`), `model.tmdl`, `tables/*.tmdl` (unassigned measures go to `_measures.tmdl`), and `relationships.tmdl`. Column types map via `double`, `string`, `boolean`, and `variant`.
- **`model.bim` (`export_model_bim` / `import_model_bim`):** Reads and writes tabular JSON (`compatibilityLevel: 1604`) covering tables, columns, measures, and relationships.
- **PBIP/PBIR (`export_pbip_directory` / `import_pbip_directory`):** Emits `<name>.pbip`, `<name>.SemanticModel/definition/` (TMDL), and `<name>.Report/definition/pages/*.json`. Also supports OLS-restricted export via `--policy` (`ExportSecurityPolicy`).

---

## 5. Tabular Data and Visual Document Exports

- **CSV / XLSX / Parquet:** Tabular import and export preserve data values within `MemoryBudget` limits. Note that Excel formulas are never evaluated on XLSX import (cached values are read), and `export --format xlsx` writes clean data sheets via `bi-render::office`.
- **PNG (`ExportFormat::Png`):** Rasterizes the composed `Scene` via `tiny-skia` at configurable scale, capped at `MAX_PIXELS = 64,000,000`.
- **PDF (`ExportFormat::Pdf` & `ExportFormat::VectorPdf`):**
  - `pdf` renders a single-page rasterized PDF.
  - `vector_pdf` emits native PDF vector paths and selectable/searchable text using WinAnsi encoding with a `/ToUnicode` CMap (note: non-ASCII glyph support outside WinAnsi remains a recorded limitation).
- **SVG (`bi_render::to_svg`):** Available in the Rust rendering library (`bi-render` / `graphics-render`) for deterministic vector serialization of `Scene`; not currently exposed as a `prisma-cli export --format` flag.
- **PPTX (`--format pptx`):** Exports report pages into an OpenXML presentation via `bi-render::office::pptx`.
