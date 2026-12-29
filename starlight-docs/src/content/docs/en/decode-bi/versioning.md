---
title: Versions and History
description: Undo and redo, named snapshots, semantic diffs, local branches, non-destructive restore, compaction and crash recovery in Decode BI.
sidebar:
  label: Versions and History
  order: 14
---

Decode BI keeps several layers of history so you can experiment without fear: instant undo and redo, named snapshots inside the project, comparison between snapshots, local branches, and automatic recovery from interrupted saves.

## Undo and redo

- Press `Cmd+Z` to undo and `Shift+Cmd+Z` to redo. Undo is available in the **Edit** menu and as **Undo** / **Redo** buttons in the Data Preparation window.
- Every edit is one history step: adding a measure, moving a visual, changing a filter, applying a DataPrep step, editing a relationship.
- If a command fails validation, nothing is added to the history and the previous state stays intact.
- History is saved with the project, so closing and reopening a project does not lose your recent undo steps. Making a new edit after undoing clears the redo stack.
- History keeps a bounded number of steps per direction (up to 64 undo and 64 redo frames); very old steps are trimmed.

## Named snapshots

For checkpoints you want to keep and compare, use **File > Version History & Branches…**.

1. Open the project and choose **File > Version History & Branches…**.
2. Type a **Snapshot message** describing the state, for example `Baseline sales model`.
3. Click **Create Snapshot**. A new revision (`rev-0001`, `rev-0002`, …) is stored in the project's `history/` folder.
4. Select a snapshot in **Snapshots (N):** to see its details. The current branch is shown as **Branch: name**.

Snapshots are incremental: a table's cached data is stored only once and reused by later snapshots that did not change it, so snapshots are cheap in disk space.

## Compare snapshots

1. In the version window, choose a snapshot in **From** and another in **To**.
2. Click **Semantic Diff**.
3. The diff lists added, removed and modified tables (columns), measures (formula and format changes), relationships and pages (visuals added or removed). The comparison ignores ordering, so moving items without changing them does not appear as a difference.

## Restore a snapshot

1. Select the snapshot you want to restore.
2. Click **Restore Selected**.

Restoring is non-destructive: Decode BI verifies the snapshot and its stored data, writes it as the current project state, and appends a **new** revision marked as restored from the selected one. Older and newer snapshots remain in the list, and you can undo or restore again if needed.

## Branches

Use branches for experiments that should not disturb your main timeline:

| Action | What it does |
|---|---|
| **Create Branch** | Type a **New branch name** and create a branch pointing at the selected snapshot or the current head |
| **Switch** | Saves a checkpoint on the current branch, then loads the selected branch's head into the project |
| **Merge** | Compares the current branch with the selected one; fast-forwards when one is ahead, or reports conflicts if both changed the same measures or tables |

`main` starts as the initial branch. Switching branches never loses work because the outgoing branch is checkpointed first.

## Compact history

Over time snapshots keep old copies of data files. Click **Compact (Keep 5)** to keep the five most recent snapshots plus the head of every branch and delete data blobs no longer referenced. The version list stays; only unreferenced stored data is removed.

## Crash recovery and project lock

You do not need to do anything to enable recovery:

- **Transactional saves:** each save writes to a staging area, rotates backups and commits with a single atomic rename. A crash or power loss leaves either the previous complete state or the new complete state, never a mix.
- **Automatic rollback:** if a save was interrupted, the next open restores the previous consistent files and cleans temporary folders.
- **Rotating backups:** the newest three valid backups of the main project document are kept; if the main document is unreadable, the newest valid backup is used.
- **Project lock:** only one Decode BI window can edit a project folder at a time. The lock is released automatically if the app quits or crashes. If a project seems locked, close the other window or tab and try again.
- **Newer project versions:** opening a project saved by a newer Decode BI version is refused; update the app to open it.

## Technical note (for developers)

Snapshots use content-addressed storage under `history/objects/` with a revision index in `history/revisions.json` and branches in `history/branches.json`; a per-stack undo journal is stored in `journal/undo_history.json` with a SHA-256 envelope check. Saves follow a staging → backup rotation (3 copies) → rollback snapshot → atomic manifest rename sequence. Git-friendly deterministic PBIP/TMDL export is available from the interoperability tools; see [Interoperability and Formats](../interoperability/).

## Next steps

- [Projects and Files](../projects/)
- [Security and Privacy](../security/)
- [Interoperability and Formats](../interoperability/)
- [Troubleshooting](../troubleshooting/)
