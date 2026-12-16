---
title: Interoperabilidad y Formatos
description: Importacion, exportacion, roundtrip, conformidad estructural, equivalencia semantica y limites de compatibilidad externa para .prisma, .prismat, .obid (borrador), TMDL, model.bim, PBIP, PBIR, .pbit, CSV, XLSX, Parquet, PPTX, PNG, PDF, SVG, PBIX y Power Query M.
sidebar:
  label: Interoperabilidad
---

Decode BI soporta contenedores nativos de proyecto, plantillas portables, intercambio abierto en borrador (`.obid`), formatos semanticos textuales (`TMDL`, `model.bim`, `PBIP`/`PBIR`), plantillas `.pbit`, formatos tabulares (`CSV`, `XLSX`, `Parquet`) y exportaciones visuales de documentos (`PNG`, `PDF`, `PDF vectorial`, `PPTX`, `SVG`).

Para evitar afirmaciones engañosas de compatibilidad, esta pagina distingue estrictamente cinco niveles de verificacion:

1. **Importacion / Exportacion:** Si Decode BI lee o escribe el formato.
2. **Roundtrip (Ida y vuelta):** Que sobrevive a un ciclo Exportar -> Importar (o Importar -> Exportar) dentro de Decode BI.
3. **Conformidad estructural:** Adherencia al diseno del contenedor, esquemas JSON o sintaxis textual validada por pruebas internas.
4. **Equivalencia semantica:** Preservacion de tipos de datos, medidas, relaciones y semantica de diseno de informes.
5. **Compatibilidad externa verificada:** Si la salida ha sido probada contra motores externos de terceros (como Power BI Desktop o Analysis Services).

El catalogo legible por maquina se mantiene en [`Documentation/catalogs/format-compatibility.json`](/assets/data/format-compatibility.json).

---

## 1. Matriz de Compatibilidad

| Formato | Importacion | Exportacion | Roundtrip | Conformidad Estructural | Equivalencia Semantica | Compatibilidad Externa Verificada |
|---|---|---|---|---|---|---|
| **`.prisma`** (dir y ZIP) | Si | Si | Sin perdida | Verificada (`bi-project`) | Formato nativo autoritativo | Solo Decode BI nativo |
| **`.prismat`** (plantilla) | Si | Si | Sin perdida (esquema/layout/DAG; sin datos) | Verificada (`bi-project`) | Esquema y DAG exactos sin filas | Solo Decode BI nativo |
| **`.obid`** (Borrador `0.1.0-draft`) | Si | Si | Completo via `extensions/prisma/project.json`; parcial via perfiles OBID | Validada (`obid-core` / `obid-validator` JSON Schema 2020-12) | Tablas, columnas, relaciones, medidas DAX, paginas; visuales desconocidos -> `Table` | Borrador local-only (`Libraries/obid`) |
| **TMDL** | Si | Si | Subconjunto principal sin perdida | Pruebas internas (`tmdl_pbip.rs`) | Tipos base (`double`, `string`, `boolean`, `variant`), medidas, `fromColumn`/`toColumn` | No certificada externamente contra TOM/SSAS |
| **`model.bim`** (TMSL JSON) | Si | Si | Subconjunto principal sin perdida | Pruebas internas (`tmdl_pbip.rs`) | Tablas, columnas, medidas y relaciones basicas (`compatibilityLevel: 1604`) | No certificada externamente contra SSAS |
| **PBIP** | Si | Si | Subconjunto semantico + paginas; tipos visuales degradan | Pruebas internas deterministicas Git | Modelo via subconjunto TMDL; paginas y `customPbirMeta` preservados | No probada contra binario Power BI Desktop |
| **PBIR** | Parcial | Si | Con perdida (todo visual importado pasa a `Table`) | Layout JSON interno (`pbir-v1`) | Nombres e IDs de pagina preservados; tipos/bindings/filtros visuales no se analizan al importar | No certificada externamente |
| **`.pbit`** | Parcial (solo `DataModelSchema` BIM) | Si | Con perdida (solo `DataModelSchema`; layout/M ignorados al importar) | Pruebas internas ZIP/BIM | Esquema/medidas via BIM; `Report/Layout` y `DataMashup` no se importan | No certificada externamente contra Power BI Desktop |
| **`.pbix`** | **No** | **No** | No | No implementado (`REQ-INT-04`) | No implementado | Ninguna |
| **Power Query M** | **No** | **No** | No | No implementado (`REQ-INT-05`) | No implementado | Ninguna |
| **CSV** | Si | Si | Sin perdida (para columnas tipadas no mixtas) | RFC 4180 (`csv` crate) | Exacta dentro de `MemoryBudget` | Herramientas RFC 4180 estandar |
| **XLSX** | Si | Si | Solo valores (sin formulas ni graficos) | ZIP OpenXML + `calamine` / `bi-render::office` | Valores en cache + fechas ISO-8601 | Lectores OpenXML estandar |
| **Parquet** | Si | Si | Alta fidelidad para tipos escalares Arrow | Arrow 59 / Parquet 59 | Intercambio columnar exacto para tipos soportados | Herramientas Arrow/Parquet estandar |
| **PPTX / PNG / PDF / SVG** | Solo exportacion | Si | N/A | Pruebas `bi-render` / `graphics-render` | Salida visual/pagina WYSIWYG | Visores estandar (ver limites PDF vectorial) |

---

## 2. Limitaciones Explicitas de Interoperabilidad

> **Fronteras Criticas (V1.0):**
>
> 1. **`.pbix` NO esta soportado:** Leer o escribir archivos `.pbix` (que incrustan bases binarias comprimidas propietarias ABFv2 / VertiPaq) **no esta implementado** (`REQ-INT-04` en estado `RESEARCH` / `NOT_STARTED`). Exporte previamente los modelos desde herramientas externas hacia `PBIP`/`TMDL`, `model.bim` o archivos `CSV`/`Parquet`.
> 2. **La traduccion de Power Query M NO esta soportada:** Traducir scripts Power Query M a pipelines `TransformGraph` de Decode BI **no esta implementado** (`REQ-INT-05` en estado `RESEARCH` / `NOT_STARTED`). Aunque `etl-transform` contiene un modulo interno de parser/evaluador M, no existe traduccion de `DataMashup` de `.pbix`/`.pbit` en Decode BI.
> 3. **La importacion PBIR mapea los visuales a `VisualKind::Table`:** En `bi_project::tmdl_pbip::import_pbip_directory` (`tmdl_pbip.rs:531-536`), cada visual PBIR importado se instancia como `VisualKind::Table` con un rectangulo por defecto `(0, 0, 320, 200)`. Los nodos desconocidos `customPbirMeta` se preservan en `journal/pbir_preservation_bag.json` (`InteropPreservationBag`).
> 4. **La importacion `.pbit` utiliza unicamente BIM (`DataModelSchema`):** `import_pbit_archive` (`tmdl_pbip.rs:604-633`) extrae `DataModelSchema` y delega en `import_model_bim`. Las paginas de `Report/Layout` y las consultas M de `DataMashup` no se importan.
> 5. **`.obid` es un borrador local-only:** `.obid` implementa la especificacion `0.1.0-draft` en `Libraries/obid`. Consulte Resumen de Especificacion OBID.

---

## 3. Formatos de Contenedor Nativos y en Borrador

### `.prisma` (Directorio de Trabajo y Archivo)

- **Directorio de trabajo:** Contiene `prisma.json` (`SCHEMA_VERSION = 4`), `manifest.json` (`ProjectManifestV4` con sumas SHA-256), `transforms.json`, `data/*.parquet`, `sources/*.parquet`, `journal/` e `history/`.
- **Archivo ZIP (`export_prisma_archive` / `import_prisma_archive`):** Almacena `data/*.parquet` sin recompresion (`Stored`) y comprime JSON/texto (`Deflated`), excluyendo `journal/` y `staging/`. Aplica guardias contra path traversal, symlinks y bombas ZIP (`MAX_ARCHIVE_BYTES = 8 GiB`, `MAX_ENTRY_BYTES = 2 GiB`, `MAX_COMPRESSION_RATIO = 100.0`).
- **Contenedor cifrado:** Envuelto en bloques AES-256-GCM con envoltura de DEK via Argon2id o Keychain (consulte [Seguridad de Documentos](../security/)).

### `.prismat` (Plantilla Portable, `DOC-04`)

Exporta esquema, medidas, relaciones, paginas/visuales y `transforms.json` opcional en un ZIP con `template_manifest.json` (`PRISMAT_FORMAT_VERSION = 1`, `data_stripped = true`, `document_sha256`). Las filas de datos embebidas y las credenciales se excluyen.

### `.obid` (Open Business Intelligence Document — Borrador)

- **Exportacion (`prisma-cli export-obid <dir> --out <file.obid>`):** Escribe `extensions/prisma/project.json` (para roundtrip Decode BI sin perdidas), `semantic/model.json`, `reports/report.json` y `data/*.parquet`, ademas de extensiones preservadas en `journal/obid_preserved.json`.
- **Importacion (`prisma-cli import-obid <file.obid> --dest <dir>`):** Usa `extensions/prisma/project.json` si esta presente, o reconstruye tablas, columnas, medidas DAX, relaciones, paginas y visuales mapeados desde partes OBID estandar, emitiendo un `InteropDiagnosticReport` con advertencias para tipos visuales no mapeados (respaldo a `Table`), dialectos distintos de DAX o grupos de calculo OBID.

---

## 4. Intercambio Semantico y de Informes (TMDL, `model.bim`, PBIP/PBIR, `.pbit`)

Todos los comandos estan disponibles en macOS bajo **Archivo > Importar Interop / Exportar Interop** (`ShellMenuBuilder.swift`), `ProSheets.swift` (`InteropReportSheet`) y `prisma-cli`:

```bash
# Exportar directorio PBIP + PBIR + TMDL determinista
prisma-cli export-pbip ./sales_demo --out ./out_pbip

# Exportar plantilla PBIT (DataModelSchema + resumen Report/Layout)
prisma-cli export-pbit ./sales_demo --out ./out_template.pbit
```

- **TMDL (`export_tmdl_directory` / `import_tmdl_directory`):** Lee y escribe `database.tmdl` (`compatibilityLevel: 1604`), `model.tmdl`, `tables/*.tmdl` (medidas sin tabla van a `_measures.tmdl`) y `relationships.tmdl`. Los tipos de columna se mapean mediante `double`, `string`, `boolean` y `variant`.
- **`model.bim` (`export_model_bim` / `import_model_bim`):** Lee y escribe JSON tabular (`compatibilityLevel: 1604`) con tablas, columnas, medidas y relaciones.
- **PBIP/PBIR (`export_pbip_directory` / `import_pbip_directory`):** Genera `<nombre>.pbip`, `<nombre>.SemanticModel/definition/` (TMDL) y `<nombre>.Report/definition/pages/*.json`. Tambien soporta exportacion restringida por OLS mediante `--policy` (`ExportSecurityPolicy`).

---

## 5. Datos Tabulares y Exportaciones Visuales de Documentos

- **CSV / XLSX / Parquet:** La importacion y exportacion tabular preservan los valores dentro de los limites de `MemoryBudget`. Las formulas de Excel nunca se evaluan al importar XLSX (se leen los valores cacheados), y `export --format xlsx` escribe hojas limpias mediante `bi-render::office`.
- **PNG (`ExportFormat::Png`):** Rasteriza la `Scene` compuesta via `tiny-skia` a escala configurable, limitada a `MAX_PIXELS = 64,000,000`.
- **PDF (`ExportFormat::Pdf` y `ExportFormat::VectorPdf`):**
  - `pdf` renderiza un PDF rasterizado de una pagina.
  - `vector_pdf` emite trazos vectoriales PDF nativos y texto seleccionable/buscable en codificacion WinAnsi con `/ToUnicode` CMap (nota: el soporte de glifos no ASCII fuera de WinAnsi sigue siendo una limitacion registrada).
- **SVG (`bi_render::to_svg`):** Disponible en la libreria de renderizado Rust (`bi-render` / `graphics-render`) para serializacion vectorial determinista de `Scene`; actualmente no esta expuesto como bandera `--format` en `prisma-cli export`.
- **PPTX (`--format pptx`):** Exporta paginas de informe a una presentacion OpenXML mediante `bi-render::office::pptx`.
