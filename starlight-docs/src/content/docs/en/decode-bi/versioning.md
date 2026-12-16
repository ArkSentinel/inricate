---
title: Versioning and History
description: Persistent Undo/Redo (PersistedHistoryV1, max 64 frames), incremental CAS snapshots, deduplication, semantic diff, local branches, merge, restore, compaction, crash recovery, and Git-friendly PBIP/TMDL export.
sidebar:
  label: Versioning & History
---

Decode BI provides multi-layered versioning combining session-level Undo/Redo, persisted cross-session history, Content-Addressed Storage (CAS) snapshots, order-independent semantic diffs, local experimental branches, atomic crash recovery, and Git-friendly text exports.

---

## 1. In-Memory and Persistent Undo/Redo (`VER-01`)

### In-Memory `History` (`bi-application/src/history.rs`)

Every authoring mutation in `AppSession` passes through `History::execute`, which clones the lightweight `Project` schema/layout value (never duplicating table row buffers) and pushes a snapshot onto the undo stack:

- **Default in-memory limit:** `DEFAULT_HISTORY_LIMIT = 100` steps (`16` entries in the FFI undo wrapper when pinning full datasets).
- **Atomic rollback on error:** If a command fails validation or dataset attachment, the previous `Project` state is restored and neither the undo nor redo stack is modified.
- **Branching:** Executing a new command after an undo clears the redo stack.

### Persistent Cross-Session History (`PersistedHistoryV1`)

`bi_project::versioning` (`crates/bi-project/src/versioning.rs`) persists undo/redo stacks across sessions in `journal/undo_history.json`:

- **Format:** `HISTORY_FORMAT_VERSION = 1`, wrapped inside a SHA-256-verified `persistence::VersionedEnvelope`.
- **Bounded capacity:** `DEFAULT_MAX_HISTORY_FRAMES = 64` frames per stack (`undo_stack` and `redo_stack`), trimming oldest frames (`drain`) when exceeded to prevent unbounded journal growth.
- **Integrity check:** `load_undo_history` verifies the envelope checksum on open and rejects tampered or corrupted history files explicitly.

---

## 2. Incremental CAS Snapshots and Deduplication (`VER-02`)

For explicit project checkpoints, Decode BI uses a Content-Addressed Storage (CAS) object store inside the project directory (`history/`):

```text
<project>/
  history/
    revisions.json              # VersionedEnvelope<RevisionIndex> (rev-0001, rev-0002, ...)
    branches.json               # VersionedEnvelope<BranchIndex> (current_branch, branches)
    signatures.json             # Optional Ed25519 signatures per revision
    objects/
      <first-2-hex-chars>/
        <sha256-hex>            # Deduplicated project.json and data/*.parquet blobs
```

### How Deduplication Works (`commit_cas_snapshot`)

1. Computes SHA-256 of `prisma.json` and every file in `data/` (such as `data/<table_id>.parquet`).
2. Writes each blob to `history/objects/<prefix>/<sha256>` **only if that hash does not already exist on disk**. Unchanged Parquet datasets are never duplicated across revisions.
3. Appends a monotonic `RevisionEntry` (`rev-0001`, `rev-0002`, ...) to `history/revisions.json` recording `parent_id`, `restored_from`, `document_sha256`, `artifacts`, `timestamp`, and `message`.

- **UI:** **File > Version History...** (`VersioningSheet` in `ProSheets.swift`).
- **CLI:**
  ```bash
  prisma-cli snapshot ./sales_demo --message "Before Q4 measure refactor"
  ```

---

## 3. Semantic Diff (`VER-03`)

Raw JSON text diffs produce noisy false positives when keys or array items are reordered. `bi_project::semantic_diff` implements `diff_projects_semantic` and `diff_cas_revisions`:

- **Order-independent comparison:** Indexes tables, columns, measures, relationships, pages, and visuals by identifier/key in `BTreeMap` / `BTreeSet`. Reordering elements without changing definitions yields `is_empty: true`.
- **Structured `SemanticDiffReport`:**
  - `added_tables`, `removed_tables`, `modified_tables` (`TableDiff`: `added_columns`, `removed_columns`)
  - `added_measures`, `removed_measures`, `modified_measures` (`MeasureDiff`: `old_formula`, `new_formula`, `old_format`, `new_format`)
  - `added_relationships`, `removed_relationships`
  - `added_pages`, `removed_pages`, `modified_pages` (`PageDiff`: `added_visuals`, `removed_visuals`)

In macOS, select two revisions in `VersioningSheet` and click **Diff** to view the formatted `SemanticDiffReport`.

---

## 4. Local Branches and Merge (`VER-04`)

`bi_project::semantic_diff` stores local experimental branches in `history/branches.json` (`BranchIndex`), initialized with `main` pointing to the latest CAS revision:

- **Create branch (`create_branch`):** Creates a named branch pointing to `from_revision_id` or the current branch's head revision.
- **Switch branch (`switch_branch`):**
  1. Automatically commits a CAS checkpoint (`auto-checkpoint before switch from <branch>`) on the outgoing branch so work is not lost.
  2. Restores the target branch's head revision non-destructively into the working directory and updates `current_branch`.
- **Merge branch (`merge_branch`):**
  1. Computes `diff_cas_revisions` between the current target branch head and the source branch head.
  2. Flags conflicts (`BranchMergeReport.conflicts`) if measures or tables were modified on diverged branches (when the target head is not a direct ancestor of the source head).
  3. On clean fast-forward/non-conflicting states, restores the source head as a new revision and advances the target branch head.
- **Per-revision signatures:** `sign_cas_revision` and `verify_cas_revision_signatures` attach Ed25519 signatures to specific CAS revisions in `history/signatures.json`.

---

## 5. Non-Destructive Restore and Compaction (`VER-02`)

### Non-Destructive Restore (`restore_cas_revision`)

Restoring a historical revision **never erases newer revisions**:

1. Verifies the target revision's `document_sha256` and every CAS artifact blob checksum (and validates safe relative paths).
2. Atomically writes the restored `prisma.json` and `data/*` files into the project directory and validates the loaded `Project`.
3. Appends a **new** revision (`restored_from: Some(target.revision_id)`) to `history/revisions.json`, preserving the complete timeline.

CLI equivalent:

```bash
prisma-cli restore-snapshot ./sales_demo --revision rev-0001
```

### History Compaction (`compact_cas_history`)

To reclaim disk space from obsolete Parquet blobs:

1. Retains the last `keep_last_n` revisions (at least 1; `VersioningSheet` passes `keepLast: 5`) **plus any revision referenced as a branch head** in `history/branches.json`.
2. Scans `history/objects/` and deletes only blobs no longer referenced by any retained revision, returning the count of removed blobs.

---

## 6. Crash Recovery (`Persistence` Staging and Rollback, `VER-05`)

Transactional saves (`manifest.rs` + `Libraries/Persistence/src/staging.rs`, `recovery.rs`, `lock.rs`) protect projects against mid-save power loss or process crashes:

```mermaid
sequenceDiagram
    participant App as AppSession / bi-project
    participant Stage as staging/gen-N/
    participant Journal as journal/
    participant Root as Project Root

    App->>Stage: 1. Write staged JSON & Parquet files
    App->>Stage: 2. Write staged manifest.json / commit file
    App->>Journal: 3. Rotate previous files (BACKUPS_KEPT = 3)
    App->>Stage: 4. Snapshot live files to .rollback
    App->>Root: 5. Promote staged payload files (rollback on error)
    App->>Root: 6. Single atomic rename of manifest.json (commit point)
    App->>Stage: 7. Remove staging/ debris
```

Key recovery guarantees:

- **Single atomic commit point:** A reader sees either the complete previous generation or the complete new generation—never a partial mix.
- **Pending `.rollback` recovery:** If a crash occurs after promotion began but before the commit rename completed (`SaveStage::BeforeCommit`), opening the project restores `.rollback` automatically and purges orphaned `staging/gen-*` directories (`purged_staging`), reporting a user-facing `notice`.
- **Rotating backups (`BACKUPS_KEPT = 3`):** `journal/backup-<counter>.json` retains the newest three valid copies of `prisma.json`. If `prisma.json` is unparseable, `load_recovering` falls back to the newest backup that both parses and validates (while **refusing** to downgrade a newer unsupported `schema_version`).
- **Temporary files ignored:** Partial `prisma.json.tmp.<pid>` files are never read during recovery.
- **Advisory file lock (`journal/project.lock`):** Prevents two Decode BI instances from writing to the same project directory simultaneously; the OS kernel releases the lock automatically if a process terminates unexpectedly.

---

## 7. Git-Friendly PBIP/TMDL Export (`VER-04`)

Because `.prisma` working directories contain binary `data/*.parquet` sidecars, `export_git_friendly_pbip` (`bi_project::semantic_diff`) exports a deterministic text workspace (`*.pbip`, `*.SemanticModel/definition/*.tmdl`, `*.Report/definition/pages/*.json`) with zero binary data blobs. Repeated exports of the same semantic state produce byte-identical files suitable for Git commits, pull requests, and line-level diffs.
