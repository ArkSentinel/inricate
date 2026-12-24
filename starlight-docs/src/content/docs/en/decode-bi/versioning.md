---
title: Saving, history, and recovery
description: "How Decode BI saves projects, undo changes, and recover your work."
sidebar:
  label: Saving and history
---

Decode BI saves changes safely and keeps a history so you can go back.

## Saving and autosave

- Projects are saved in a local folder with all their data and report.
- The app autosaves changes after a short delay; you can also save manually with **Cmd+S** on macOS or the **Save** button on iPad.
- If you close the app with pending changes, you will be asked to confirm before quitting.

## Undo and redo

- Use **Undo** (`Cmd+Z`) and **Redo** (`Shift+Cmd+Z`) to revert edits, filters, formatting, or structure.
- History is kept when you close and reopen the project, up to a configurable number of steps.

## Crash recovery

- If the app closes unexpectedly, reopening the project restores the last consistent version and preserves internal backups.
- Temporary save files prevent leaving the project half-written.
- If a project was opened in a newer version of Decode BI, the app warns you before modifying it.

## Backups

- Close the project and copy its entire folder (including the data folder) to another drive.
- To share a project, export it as a template or project file from **File > Export**.
- Do not edit internal project files by hand.
