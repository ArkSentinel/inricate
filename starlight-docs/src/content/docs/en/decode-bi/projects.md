---
title: Projects and Files
description: Create, open, save and recover Decode BI projects on macOS and Windows — autosave, recent projects, project folder contents, versions and shortcuts.
sidebar:
  label: Projects and Files
  order: 3
---

A **project** in Decode BI is a folder on your Mac or Windows PC. It contains the report pages, the semantic model, the data preparation queries, cached table data and recovery journals. Nothing is uploaded; the project lives where you save it. Projects use the same `.prisma` format on both platforms.

## Create a project

1. In the Welcome window click **New Project…**, or choose **File > New Project…** (`Cmd+N`).
2. Choose the destination folder and type a project name. The default name is `Untitled Project`.
3. Click **Create**. Decode BI creates the project folder and opens an empty report with one page.

You can also start from a template: choose **Data > Template Gallery…**, or pick a commercial template from the Welcome window or the New Project panel.

> A new project is created in a folder you choose. Two projects cannot share the same folder; the save panel warns if something already exists at the chosen path.

## Open and save

| Action | How |
|---|---|
| Open a project | **File > Open…** (`Cmd+O`), pick the project folder; or click a project in **Recent Projects** in the Welcome window |
| Open a recent project | **File > Open Recent**, or **File > Open…** shows the recent list in the Welcome window |
| Open an encrypted project | **File > Open Encrypted Project…**, then enter the password |
| Save | **File > Save** (`Cmd+S`) |
| Save a copy | **File > Save As…** (`Shift+Cmd+S`) |
| Close | **File > Close** (`Cmd+W`) |
| Refresh data from sources | **File > Refresh Data** (`Cmd+R`) |

### Recent projects

The Welcome window lists up to ten recent projects in **Recent Projects**. Use **Filter recents** to search the list, right-click a project to **Remove from Recents**, or use **Clear Missing Projects** to drop entries whose folder was moved or deleted. Recently opened projects also appear under **File > Open Recent** and can be cleared with **Clear Menu**. The recent list is stored locally on this device only (the sandbox container on macOS; `%APPDATA%\DecodeBI` for the Windows desktop shell) and is never written into a project.

## What is inside a project folder

You normally do not need to edit these files by hand, but knowing what they are helps when backing up or troubleshooting.

| Item | Purpose |
|---|---|
| `prisma.json` | The project document: tables, model, measures, pages and visuals |
| `manifest.json` | Transactional manifest with checksums used to detect incomplete saves |
| `transforms.json` | Data preparation queries and steps |
| `data/`, `sources/` | Cached table data stored inside the project as Parquet sidecars |
| `journal/` | Recovery backups, activity and history metadata |
| `history/` | Named snapshots, branches and deduplicated revision objects |

> **Tip:** Back up the whole project folder while Decode BI is closed, or copy it with **File > Save As…**. The cached data lets a project open even if an external CSV or Excel file was moved later.

## Autosave and recovery

- **Autosave:** a project with unsaved changes is written automatically after a short quiet period (2 seconds by default). Change the delay or turn autosave off in **Settings > Data & Save**.
- **Unsaved changes:** if you close a project with autosave off and pending edits, Decode BI asks whether to save or discard them. The status bar shows **Saved** or **Unsaved changes**.
- **Interrupted saves:** saves are transactional. If the app quits during a save, the next open restores the previous consistent state automatically instead of leaving a half-written project.
- **Corrupted project file:** Decode BI keeps the last valid backups and falls back to them when the main document cannot be read. The newest valid copy is used.
- **Project changed on disk:** if another app or person changes the project while it is open, a dialog lets you **Reload**, **Save a copy**, **Compare** or **Cancel**.
- **Project already open elsewhere:** a project folder can only be edited by one window at a time. Close the other window before reopening it.
- **Newer project format:** a project saved by a newer version of Decode BI is refused rather than opened with possible data loss. Update the app to open it.

For named snapshots, branches, diffs and non-destructive restore, see [Versions and History](../versioning/).

## Hidden data and missing sources

When you reopen a project, Decode BI uses the cached data inside the project first. If an external source file was moved or deleted, the rest of the project still opens and the affected table is reported as unreadable. To fix it:

1. Choose **Data > Data Source Settings…**.
2. Check the source **Location** and **Credential** status.
3. Restore the file or update the source, then choose **File > Refresh Data** (`Cmd+R`).

## Keyboard shortcuts for files

The table below uses macOS shortcuts. On Windows the desktop shell uses `Ctrl` and a smaller verified set — New `Ctrl+N`, Open `Ctrl+O`, Save `Ctrl+S`, Save As `Ctrl+Shift+S`, Refresh `Ctrl+R`, Undo `Ctrl+Z`, Redo `Ctrl+Y` or `Ctrl+Shift+Z` — and some macOS-only commands such as `Cmd+W` Close are not bound in the Windows shell; use the menus or buttons there. See [Platforms and Windows Installation](../platforms/).

| Command | Shortcut |
|---|---|
| New Project… | `Cmd+N` |
| Open… | `Cmd+O` |
| Save | `Cmd+S` |
| Save As… | `Shift+Cmd+S` |
| Close | `Cmd+W` |
| Import Data… | `Shift+Cmd+I` |
| Save automatically | on by default, 2 s quiet period |
| Recent project search | type in **Filter recents** |
| Select all | `Cmd+A` |
| Undo | `Cmd+Z` |
| Redo | `Shift+Cmd+Z` |

The complete list is in [Keyboard Shortcuts](../shortcuts/).

## Next steps

- [Import Data and Connectors](../connectors/)
- [Versions and History](../versioning/)
- [Settings](../settings/)
- [Platforms and Windows Installation](../platforms/)
- [Troubleshooting](../troubleshooting/)
