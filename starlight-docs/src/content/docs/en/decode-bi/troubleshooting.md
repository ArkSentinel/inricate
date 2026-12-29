---
title: Troubleshooting
description: Solutions to common problems in Decode BI — installation from Mac App Store or Microsoft Store, opening and saving projects, permissions and credentials on macOS and Windows, importing data, DAX errors, visuals, exports, AI questions and performance.
sidebar:
  label: Troubleshooting
  order: 16
---

Most messages in Decode BI explain what to change. This page lists the problems users run into most often, with the likely cause and the steps to fix them. If nothing here helps, create a **Support Bundle** and write to [inricate@gmail.com](mailto:inricate@gmail.com).

The menu labels and shortcuts below use macOS (`Cmd`, `Option`); on Windows the desktop shell uses `Ctrl` (for example `Ctrl+S`, `Ctrl+R`, `Ctrl+O`) and its own menus. See [Platforms and Windows Installation](../platforms/).

## Installation and purchase

| Problem | Likely cause | Solution |
|---|---|---|
| Cannot find Decode BI in the Mac App Store | The macOS release is not published yet | Decode BI is coming soon to the Mac App Store at USD 19.99. There is no download link until it is published |
| Cannot find Decode BI in Microsoft Store | The Windows release is not published yet | Decode BI is coming soon to Microsoft Store at USD 19.99. There is no public ZIP, MSIX or download link until it is published |
| Mac App Store says the app is not compatible | macOS older than 14.0 or not Apple Silicon | Use a Mac with macOS 14.0 (Sonoma) or later and Apple Silicon (arm64) |
| Microsoft Store says the app is not compatible | Windows older than build 19041 or not x64 | Use Windows 10 version 2004 (build 19041) or later, or Windows 11, on x64 |
| Purchase or receipt question | Billing is handled by Apple or Microsoft for its store | Check your purchase in the Mac App Store under your Apple Account or in Microsoft Store purchase history under your Microsoft account; Decode BI has no in-app purchases, subscription or trial |
| Updates do not appear | Updates come through the store you bought from | On macOS open **App Store > Updates** or let the App Store update automatically; on Windows use Microsoft Store app updates or check **Library** |

## Opening, saving and recovery

| Problem | Likely cause | Solution |
|---|---|---|
| “Decode BI cannot start” or “could not load its engine” | The app build is incompatible or damaged | Reinstall or update the app from the store you bought it from (Mac App Store or Microsoft Store). If it persists, generate a support bundle where available and contact support |
| “Could not load the project” | The folder was moved, is incomplete, or was written by a newer version | Open the correct project folder with **File > Open…**. If the project uses a newer format, update the app before opening it. Restore a backup if the folder is damaged |
| “The project changed on disk” | Another app or person changed the project after it was opened | Choose **Reload** to read the new state, **Save a copy** to keep your version, **Compare** or **Cancel** |
| Project seems locked or will not open | Another window already has the project open | Close the other window or tab and open the project again |
| Unsaved work warning when closing | Autosave is off, or the project has no folder yet | Click **Save and close** (or **Save and close (enter path)**) or save first with `Cmd+S` (`Ctrl+S` on Windows) |
| Data disappeared after reopening | An external CSV/Excel/SQLite source moved or changed | Open **Data > Data Source Settings…**, check the **Location**, restore the file and choose **File > Refresh Data** (`Cmd+R` on macOS; `Ctrl+R` on Windows) |
| “Could not save” | The destination folder is read-only, removed or full | Choose another folder with **File > Save As…** or free disk space |

## Permissions and credentials

| Problem | Likely cause | Solution |
|---|---|---|
| A file cannot be read or imported | The app has not been granted access to that location (macOS App Sandbox or Windows file permissions) | Choose the file through the app's open panel (**Choose…**) or check that your Windows user can read the folder. Avoid folders the app cannot access |
| macOS asks for Keychain access or Windows prompts for Credential Manager | A saved database password or API key is about to be used | Allow access; credentials are stored in the macOS Keychain on macOS or Windows Credential Manager on Windows, never in the project file |
| “Credential missing” | The source needs a saved password or token | Open **Data > Data Source Settings…**, select the source and click **Set or Replace Credential** |
| Network source fails to connect | No network, wrong host, TLS requirement or configuration | Check the connection string (no embedded password), schema, TLS CA file and network access; remote databases require TLS |
| Remote database cannot be previewed in the Navigator | Preview is not available for that database | Click **Load** or **Transform Data** to continue; check the preview after loading |

## Importing data

| Problem | Likely cause | Solution |
|---|---|---|
| Column mixes incompatible types | The source column has both numbers and text | Fix the source or cast the column in [DataPrep](../etl-editor/) before loading |
| Table exceeds a budget | More than 512 MiB, 1,000,000 rows, 1,024 columns, 8,000,000 cells or 1 GiB in the session | Filter or aggregate rows in DataPrep, remove unused columns, or split the model. Use Parquet for large files |
| Excel import fails or imports nothing | Missing or wrong **sheet name**, or formulas without cached values | Enter the exact sheet name; open and save the workbook in Excel so cached values exist |
| SQLite import rejects a BLOB column | Imported SQLite tables reject BLOB columns | Exclude the BLOB column or use **Data > Local Database…** DirectQuery |
| SQLite WAL database cannot be opened read-only | WAL mode needs a writable folder for the `-shm` file | Checkpoint the database to `journal_mode=delete` or use a writable folder |
| Folder import refuses a path | A symbolic link points outside the selected folder | Replace it with a real file inside the folder |
| “An import is already running” | Another import or refresh is still in progress | Wait for it to finish or cancel it from the Activity banner |
| Table name error | Empty or invalid table name | Enter a non-empty table name |

## Model and measures

| Problem | Likely cause | Solution |
|---|---|---|
| “The formula is empty.” / “Enter a formula to validate.” | No DAX formula was written | Type the formula, then **Validate** and **Save** |
| Unknown table or column in a measure | The table or column name does not match the model | Use the exact names from the sidebar; wrap names with spaces in single quotes, for example `'Date'[Date]` |
| “A measure named … already exists.” | Duplicate measure name ignoring case and accents | Choose a unique name |
| A measure rename is refused | Other measures reference the old name | Rename the dependent measures first or choose another name |
| “Mark a date table to use time intelligence.” | Date functions or time-intelligence quick measures need a date table | Mark a date table with one row per date, as described in [Semantic Model and DAX Measures](../semantic-modeling/) |
| Relationship rejected | Same table on both sides, a cycle, or missing columns | Pick two different tables and same-type key columns; remove the relationship that closes a loop |
| “No new relationships found by key name.” | Column names do not match after Auto-detect | Add the relationship manually with **Data > Add Relationship…** |
| Model validation errors | Missing references, isolated table, empty table | Open the validation banner in the **Model** view and fix each finding |
| A visual shows nothing or an error | Query failed, filter excludes all rows, or measure returns blank | Check filters in the **Filters** pane, clear the selection with `Escape`, and inspect the message on the visual |

## Visuals, filters and exports

| Problem | Likely cause | Solution |
|---|---|---|
| A visual cannot be placed or saved | Missing required fields | Check the minimum fields in [Visualizations](../visualizations/) |
| Scatter chart does not accept the fields | A scatter needs exactly two measures and one category | Add a second measure or change the visual type |
| Export PDF text is not selectable | Raster PDF embeds the page as an image | Use **File > Export Page as Vector PDF…** |
| Vector PDF shows missing characters | Glyphs outside the supported character set | Use raster PDF or PNG for those characters |
| PowerPoint text is not editable | Each slide is a picture of the page | Edit in Decode BI and re-export, or use XLSX for data |
| Export is refused or asks for confirmation | The project has Confidential or higher labels | Confirm **Export anyway**; the confirmation is logged |
| “There are no queryable visuals to export.” | The page only has text, shapes or images | Add a data visual or export an image of the page |
| Slicer does not affect a visual | Interaction mode is **None** for that pair | Set it back to **Cross-filter** or **Cross-highlight** in **Edit Interactions** |

## Questions and AI provider

| Problem | Likely cause | Solution |
|---|---|---|
| Question is not understood | The local rule-based parser only handles patterns such as “sum of Sales[Amount] by Products[Category]” | Rephrase with table and column names; use **Preview Plan** to check the fields |
| Question says the field is ambiguous | More than one column matches the field name | Type the qualified name `Table[Column]` |
| Questions are still answered locally after enabling AI | The question was understood locally, or the endpoint is incomplete | Check **Endpoint** and **Model** in **Settings > AI**; only unanswered questions are sent to your provider |
| AI provider returns an error | Wrong URL, model name or key | Verify the endpoint accepts chat-completions requests and the key is valid; on macOS the key is stored in the Keychain (platform details for Windows will be documented with the Store release) |

## Performance

- Keep tables within the memory budget (512 MiB per table, 1,000,000 rows, 1 GiB per session).
- Prefer **Parquet** for large local files.
- Remove unused rows and columns in [DataPrep](../etl-editor/); uncheck **Load to model** on staging queries.
- Run **View > Performance analyzer** (`Option+Cmd+A`) to inspect the last query timings.
- Close other projects or extra pages when working on a memory-constrained computer.

## Report a problem

1. Open a project and choose **Help > Create Support Bundle…**.
2. Choose a destination for the `.zip` file. The bundle contains versions, a redacted project shape, the last 200 log lines, a summary and a README explaining its contents. It never includes cell values, DAX formulas, filter values, real table names or full paths.
3. Write to [inricate@gmail.com](mailto:inricate@gmail.com) with the steps to reproduce, what you expected, what happened, your platform and OS version (macOS version and Mac model, or Windows version/build on x64), and the support bundle attached if available.

See also [Support and FAQ](../support/).
