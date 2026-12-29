---
title: Support and FAQ
description: Get help with Decode BI — support bundle, contact, frequently asked questions about installing from the Mac App Store, permissions, opening and saving projects, exports, privacy and updates.
sidebar:
  label: Support and FAQ
  order: 17
---

## Get help

| Need | Where to go |
|---|---|
| Step-by-step fixes for an error | [Troubleshooting](../troubleshooting/) |
| First steps with the app | [Getting Started](../getting-started/) |
| Built-in reference | **Help > Help & Docs** opens the local help centre; **Help > Keyboard Shortcuts…** lists shortcuts; **View > Command Palette…** (`Cmd+K`) finds any command |
| Contact the team | Write to [inricate@gmail.com](mailto:inricate@gmail.com) |
| Report a bug with diagnostics | **Help > Create Support Bundle…** and attach the `.zip` to your message |

![Main window of Decode BI with the Help menu and the workspace where you can create a support bundle](/docs/bi/images/docs/workspace-en.webp)

## Before you write

Please include:

1. Your macOS version and Mac model.
2. The Decode BI version — see **Decode BI > About Decode BI**.
3. What you were doing, what you expected and what happened.
4. The exact message shown on screen, if any.
5. The **Support Bundle** zip, created from **Help > Create Support Bundle…** with a project open.

### What the support bundle contains

The support bundle is a small `.zip` (at most 1 MiB) designed to be safe to share. It includes:

| Entry | Contents |
|---|---|
| `versions.json` | App version and build, project schema version, engine version, macOS version and architecture |
| `manifest.json` | Redacted structural shape of the open project (no data values) |
| `log.txt` | The newest 200 log lines, already redacted |
| `pilot.json` | Local task and performance summary |
| `summary.txt` | Table and row counts, unreadable sources and last error class |
| `README.txt` | Explanation of what is and is not included |

It never includes cell values, DAX formulas, filter values, real table names or unredacted absolute paths. Review any file before sending if you are unsure.

## Frequently asked questions

### Is Decode BI available now?

Decode BI is coming soon to the Mac App Store at **USD 19.99**, a one-time purchase. There is no public download link until it is published. The app does not offer a subscription, in-app purchases, a trial or in-app licence restoration.

### Do I need an account or an internet connection?

No. Decode BI has no account, no cloud storage and no telemetry. Everything runs locally. Network access is used only for sources you configure (Web/API, PostgreSQL, MySQL, SQL Server) or if you turn on your own AI provider in **Settings > AI**.

### How do I install it when it is available?

Through the Mac App Store on a Mac with macOS 14.0 or later. Open the App Store, find Decode BI, buy it at USD 19.99 and open it from Applications or Launchpad. Updates are installed through the App Store. See [Getting Started](../getting-started/) and [Licensing](../licensing/).

### Why does macOS ask for access to files or Keychain?

The app is sandboxed. Files are read or written only where you choose them in open/save panels. Database passwords and API keys are stored in your macOS Keychain; macOS may ask for permission to use a saved keychain item. Decode BI does not need Full Disk Access.

### Where are my projects saved?

Projects are folders on your Mac, in the location you choose when you create or save them. They contain the report, model, queries, cached data and history. Back up the folder to keep a copy. Recent projects are stored locally on this Mac only.

### How do I open a project I saved earlier?

Use **File > Open…** (`Cmd+O`) and pick the project folder, or choose it from **Recent Projects** in the Welcome window. If a project was created by a newer version of Decode BI, update the app to open it. If an external source file was moved, the project still opens with its cached data; refresh the source later from **Data > Data Source Settings…**.

### Can I export to PDF, Excel or PowerPoint?

Yes. **File > Export Page as PDF…** creates a single-page raster PDF, **Export Page as Vector PDF…** keeps text selectable, and **Export Page as PNG…** and **Export Page as SVG…** produce images. **Export Workbook (XLSX)…** and **Export Presentation (PPTX)…** export the whole report. See [Exporting and Printing](../exporting/) for steps and limits.

### Why is text in my exported PDF not selectable?

Because raster PDF embeds each page as an image. Choose **File > Export Page as Vector PDF…** instead. For pages with characters outside the supported set, use PNG or raster PDF.

### Can I open Power BI `.pbix` files?

No. `.pbix` import and Power Query M import are not implemented. You can import **PBIP Folder…**, **TMDL Folder…**, **Model BIM (.bim)…**, `.pbit` templates (model only), OBID and CSV/Excel/Parquet. See [Interoperability and Formats](../interoperability/).

### Can I share a project with someone else?

Yes. Share the project folder or use **File > Save As…** for a copy. Project folders are not encrypted by default; use **File > Document Security & Signatures…** to create a sealed, password-protected container. See [Security and Privacy](../security/).

### Is my data sent anywhere?

No, unless you explicitly configure a network source or enable your own AI provider. When the AI provider is on, only the question text (without quoted literals) and schema field names are sent to your endpoint, never row values. The AI provider is off by default.

### Where do I report a bug or request a feature?

Write to [inricate@gmail.com](mailto:inricate@gmail.com) with the details listed in [Before you write](#before-you-write). Bug reports with a support bundle are much faster to diagnose.

### Are there tutorials and sample data?

Yes. See [Tutorials](../../tutorials/) and the template gallery (**Data > Template Gallery…**).

## Known limitations in this version

- The Mac App Store build does not include ODBC drivers.
- `.pbix` and Power Query M files are not imported.
- Many-to-one (`*:1`) is the only relationship cardinality offered in this version; one-to-one and many-to-many are not.
- The model definition (TMDL) view is read-only.
- Vector PDF and some exported assets have character coverage limits for non-Latin text.
- Governance tools are local to the project; they do not provide a multi-user server.

## Contact

**Email:** [inricate@gmail.com](mailto:inricate@gmail.com)

We read every message. Do not include passwords, API keys or confidential customer data in emails or support bundles.
