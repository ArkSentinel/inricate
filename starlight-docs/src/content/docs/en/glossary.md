---
title: Bilingual Glossary (EN / ES)
description: English and Spanish terminology used in the Decode BI app and documentation — interface terms, data preparation, semantic model, visuals, security and versioning.
sidebar:
  label: Glossary
---

# Bilingual Glossary (EN / ES)

Interface labels are shown as they appear in the app (English / Spanish). Function names, file extensions and code identifiers are never translated.

| English | Español | Context |
|---|---|---|
| Decode BI | Decode BI | App name (always visible as Decode BI) |
| Mac App Store | Mac App Store | macOS distribution channel (coming soon, USD 19.99 one-time) |
| Microsoft Store | Microsoft Store | Windows distribution channel (coming soon, USD 19.99 one-time) |
| Windows desktop shell | Shell de escritorio de Windows | Cross-platform desktop shell used on Windows (Ctrl shortcuts, MSIX, Windows Credential Manager) |
| Windows Credential Manager | Administrador de credenciales de Windows | Windows secure store for database passwords and API tokens |
| MSIX | MSIX | Windows app package format used for the Microsoft Store build |
| Platforms and Windows Installation | Plataformas e instalación en Windows | Manual page with platform comparison, Windows requirements, shortcuts and limitations |
| Project | Proyecto | A project folder on your device (Mac or Windows PC) |
| Welcome window | Ventana de bienvenida | First window: new, open, import, recent projects |
| Recent Projects | Proyectos recientes | Local list of recent project folders |
| Autosave | Guardado automático | Saving after the quiet period (2 s by default) |
| Get data | Obtener datos | Connector gallery for importing sources |
| Import Data | Importar datos | File > Import Data… command |
| Enter Data | Introducir datos | Manual table entry from pasted rows |
| Navigator | Navegador | Guided-import window listing objects and preview |
| Data Source Settings | Configuración de fuentes | Data menu: credentials, privacy, location |
| Report view | Vista Informe | View rail: Report (`Cmd+1`) |
| Data view | Vista Datos | View rail: Data (`Cmd+2`) |
| Model view | Vista Modelo | View rail: Model (`Cmd+3`) |
| Model Query | Consultas | Read-only DAX query view (`Cmd+4`) |
| Model Definition (TMDL) | Definición del modelo | Read-only TMDL text view (`Cmd+5`) |
| Sidebar | Barra lateral | Left pane with tables, measures, relationships, pages |
| Inspector / Visualizations pane | Inspector / panel Visualizaciones | Right pane with Build, Format, Analytics and Filters |
| Filters pane | Panel Filtros | Right dock pane for report, page and visual filters |
| Canvas | Lienzo | Report editing surface |
| Page | Página | A report page on the canvas |
| Visual | Visual | Chart, table, card, slicer or static element |
| Add visual | Añadir visual | Sheet to pick a visual type and fields |
| Category / X-axis | Categoría / Eje X | Grouping column of a visual |
| Values / Y-axis | Valores / Eje Y | Measures plotted or summarised by a visual |
| Legend / Series | Leyenda / Serie | Optional second grouping column |
| Slicer | Segmentador | Visual that filters the page by value |
| Cross-filter | Filtro cruzado | Selection filters target visuals |
| Cross-highlight | Resaltado cruzado | Selection highlights a subset in target visuals |
| Edit Interactions | Editar interacciones | Mode to set Cross-filter, Cross-highlight or None per pair |
| Bookmark | Marcador | Saved page state (filters, drill, hidden visuals) |
| Presentation | Presentación | Slideshow of pages and bookmarks |
| Data Preparation (DataPrep) | Preparación de datos | Query editor window (`File > Data Prep…`) |
| Query | Consulta | A transformation pipeline in Data Preparation |
| Step | Paso | One operation in a query pipeline |
| Preview | Vista previa | Sample of rows after the selected step |
| Column Profile | Perfil de columna | Nulls, distinct values and range statistics |
| Lineage & Folding | Linaje y Folding | Column origin and remote/local execution |
| DTL Editor | Editor DTL | Power Query M-compatible script editor in DataPrep |
| DTL | DTL | Data Transformation Language (M-compatible subset) |
| Semantic model | Modelo semántico | Tables, columns, relationships, measures and date table |
| Table | Tabla | Model table loaded from a source |
| Column | Columna | Field of a table |
| Measure | Medida | DAX calculation evaluated in filter context |
| Quick measure | Medida rápida | Template that writes a DAX formula |
| Relationship | Relación | Many-to-one (`*:1`) link between two tables |
| Cardinality | Cardinalidad | Relationship type; `*:1` in this version |
| Cross-filter direction | Dirección de filtrado cruzado | Single (1 → *) or Both (bidirectional) |
| Date table | Tabla de fechas | Marked table used by time-intelligence functions |
| Hierarchy | Jerarquía | Ordered drill levels on a table |
| Field parameter | Parámetro de campo | Switchable list of columns or measures |
| What-if parameter | Parámetro what-if | Numeric series and measure driven by a slicer |
| Filter context | Contexto de filtro | Filters active when a measure is evaluated |
| Row context | Contexto de fila | Current row during iteration |
| DAX | DAX | Formula language for measures |
| Ravel | Ravel | Bundled DAX engine (technical name) |
| Format | Formato | Visual formatting tab and options |
| Drill down / Drill up | Bajar nivel / Subir nivel | Navigate hierarchy levels in a visual |
| Conditional formatting | Formato condicional | Threshold, colour scale or icon rules |
| Analytics overlay | Superposición analítica | Forecast, anomalies or measure line on line/scatter |
| Export | Exportar | Writing PNG, PDF, SVG, XLSX, PPTX, CSV or HTML |
| Paginated report | Reporte paginado | Multi-page PDF export with repeated headers |
| Vector PDF | PDF vectorial | PDF with selectable text |
| Interoperability | Interoperabilidad | Import/export of other formats (TMDL, PBIP, OBID…) |
| Sensitivity label | Etiqueta de sensibilidad | Public, Internal, Confidential, Highly confidential |
| DLP / Sensitivity | DLP / Sensibilidad | Governance tab for labels and export checks |
| Row-Level Security (RLS) | Seguridad a nivel de fila (RLS) | Role filter limiting visible rows |
| Object-Level Security (OLS) | Seguridad a nivel de objeto (OLS) | Hidden tables or columns by role |
| Audit log | Registro de auditoría | Local record of governance and export events |
| Alert | Alerta | Threshold rule evaluated on demand |
| Forecast (ETS) | Pronóstico (ETS) | Holt exponential smoothing forecast |
| Keychain | Llavero | macOS secure store for passwords and API keys (Windows uses Windows Credential Manager) |
| Encrypted container | Contenedor cifrado | Sealed, password-protected project export |
| Snapshot | Instantánea | Named revision stored in project history |
| Branch | Rama | Local line of snapshots for experiments |
| Semantic diff | Diff semántico | Comparison of two revisions ignoring order |
| Restore | Restaurar | Return to a snapshot without deleting newer ones |
| Undo / Redo | Deshacer / Rehacer | Step history (`Cmd+Z` / `Shift+Cmd+Z` on macOS; `Ctrl+Z` / `Ctrl+Y` or `Ctrl+Shift+Z` on Windows) |
| Support bundle | Paquete de soporte | Redacted diagnostics zip for support |
| Command Palette | Paleta de comandos | Searchable command launcher (`Cmd+K`) |
| Theme | Tema | Report colour preset; window chrome has its own appearance |
| AI Question Provider (BYOK) | Proveedor de IA para preguntas (BYOK) | Optional, off by default; endpoint and Keychain-stored key |
