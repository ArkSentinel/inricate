---
title: Versionado e Historial
description: Undo/Redo persistente (PersistedHistoryV1, max 64 marcos), instantaneas CAS incrementales, deduplicacion, diff semantico, ramas locales, merge, restauracion, compactacion, recuperacion ante fallos y exportacion PBIP/TMDL amigable para Git.
sidebar:
  label: Versionado e Historial
---

Decode BI ofrece versionado en varias capas que combina Undo/Redo en sesion, historial persistente entre sesiones, instantaneas en Almacenamiento Direccionado por Contenido (CAS), comparacion semantica independiente del orden, ramas locales experimentales, recuperacion atomica ante fallos y exportacion textual amigable para Git.

---

## 1. Undo/Redo en Memoria y Persistente (`VER-01`)

### `History` en Memoria (`bi-application/src/history.rs`)

Cada mutacion de autoria en `AppSession` pasa por `History::execute`, que clona el valor ligero de esquema/layout `Project` (sin duplicar los buffers de filas de las tablas) y apila una instantanea en la pila de deshacer:

- **Limite por defecto en memoria:** `DEFAULT_HISTORY_LIMIT = 100` pasos (`16` entradas en la envoltura FFI cuando retiene conjuntos completos de datos).
- **Reversion atomica ante errores:** Si un comando falla la validacion o el adjuntado de datasets, se restaura el estado previo de `Project` y no se alteran las pilas de deshacer ni rehacer.
- **Ramificacion:** Ejecutar un comando nuevo tras deshacer limpia la pila de rehacer.

### Historial Persistente entre Sesiones (`PersistedHistoryV1`)

`bi_project::versioning` (`crates/bi-project/src/versioning.rs`) persiste las pilas de deshacer/rehacer entre sesiones en `journal/undo_history.json`:

- **Formato:** `HISTORY_FORMAT_VERSION = 1`, envuelto en un `persistence::VersionedEnvelope` verificado por SHA-256.
- **Capacidad acotada:** `DEFAULT_MAX_HISTORY_FRAMES = 64` marcos por pila (`undo_stack` y `redo_stack`), recortando los mas antiguos (`drain`) para evitar el crecimiento ilimitado del diario.
- **Verificacion de integridad:** `load_undo_history` verifica la suma de comprobacion al abrir y rechaza explicitamente archivos de historial corruptos o manipulados.

---

## 2. Instantaneas CAS Incrementales y Deduplicacion (`VER-02`)

Para puntos de control explicitos del proyecto, Decode BI utiliza un almacen de objetos CAS dentro del directorio del proyecto (`history/`):

```text
<proyecto>/
  history/
    revisions.json              # VersionedEnvelope<RevisionIndex> (rev-0001, rev-0002, ...)
    branches.json               # VersionedEnvelope<BranchIndex> (current_branch, branches)
    signatures.json             # Firmas Ed25519 opcionales por revision
    objects/
      <2-primeros-hex>/
        <sha256-hex>            # Blobs deduplicados de project.json y data/*.parquet
```

### Como Funciona la Deduplicacion (`commit_cas_snapshot`)

1. Calcula el SHA-256 de `prisma.json` y de cada archivo en `data/` (como `data/<table_id>.parquet`).
2. Escribe cada blob en `history/objects/<prefijo>/<sha256>` **unicamente si ese hash no existe ya en disco**. Los datasets Parquet sin cambios nunca se duplican entre revisiones.
3. Anade una entrada monotonica `RevisionEntry` (`rev-0001`, `rev-0002`, ...) a `history/revisions.json` registrando `parent_id`, `restored_from`, `document_sha256`, `artifacts`, `timestamp` y `message`.

- **UI:** **Archivo > Historial de versiones...** (`VersioningSheet` en `ProSheets.swift`).
- **CLI:**
  ```bash
  prisma-cli snapshot ./sales_demo --message "Before Q4 measure refactor"
  ```

---

## 3. Comparacion Semantica (`VER-03`)

Los diffs textuales sobre JSON generan falsos positivos cuando cambia el orden de claves o elementos. `bi_project::semantic_diff` implementa `diff_projects_semantic` y `diff_cas_revisions`:

- **Comparacion independiente del orden:** Indexa tablas, columnas, medidas, relaciones, paginas y visuales por identificador/clave en `BTreeMap` / `BTreeSet`. Reordenar elementos sin cambiar definiciones produce `is_empty: true`.
- **`SemanticDiffReport` estructurado:**
  - `added_tables`, `removed_tables`, `modified_tables` (`TableDiff`: `added_columns`, `removed_columns`)
  - `added_measures`, `removed_measures`, `modified_measures` (`MeasureDiff`: `old_formula`, `new_formula`, `old_format`, `new_format`)
  - `added_relationships`, `removed_relationships`
  - `added_pages`, `removed_pages`, `modified_pages` (`PageDiff`: `added_visuals`, `removed_visuals`)

En macOS, seleccione dos revisiones en `VersioningSheet` y pulse **Diff** para ver el informe `SemanticDiffReport` formateado.

---

## 4. Ramas Locales y Fusion (`VER-04`)

`bi_project::semantic_diff` guarda las ramas experimentales locales en `history/branches.json` (`BranchIndex`), inicializado con `main` apuntando a la ultima revision CAS:

- **Crear rama (`create_branch`):** Crea una rama con nombre apuntando a `from_revision_id` o a la cabecera de la rama actual.
- **Cambiar de rama (`switch_branch`):**
  1. Confirma automaticamente un punto de control CAS (`auto-checkpoint before switch from <rama>`) en la rama saliente para no perder trabajo.
  2. Restaura de forma no destructiva la revision de cabecera de la rama destino en el directorio de trabajo y actualiza `current_branch`.
- **Fusionar rama (`merge_branch`):**
  1. Calcula `diff_cas_revisions` entre la cabecera de la rama destino actual y la rama origen.
  2. Reporta conflictos (`BranchMergeReport.conflicts`) si se modificaron medidas o tablas en ramas divergentes (cuando la cabecera destino no es ancestro directo de la cabecera origen).
  3. En casos fast-forward limpios o sin conflictos, restaura la cabecera origen como una nueva revision y avanza la cabecera de la rama destino.
- **Firmas por revision:** `sign_cas_revision` y `verify_cas_revision_signatures` adjuntan firmas Ed25519 a revisiones CAS especificas en `history/signatures.json`.

---

## 5. Restauracion No Destructiva y Compactacion (`VER-02`)

### Restauracion No Destructiva (`restore_cas_revision`)

Restaurar una revision historica **nunca elimina revisiones posteriores**:

1. Verifica `document_sha256` de la revision objetivo y la suma de comprobacion de cada blob en CAS (validando rutas relativas seguras).
2. Escribe atomicamente los archivos `prisma.json` y `data/*` restaurados en el directorio del proyecto y valida el `Project` cargado.
3. Anade una **nueva** revision (`restored_from: Some(target.revision_id)`) a `history/revisions.json`, conservando la linea temporal completa.

Equivalente CLI:

```bash
prisma-cli restore-snapshot ./sales_demo --revision rev-0001
```

### Compactacion del Historial (`compact_cas_history`)

Para liberar espacio en disco de blobs Parquet obsoletos:

1. Conserva las ultimas `keep_last_n` revisiones (minimo 1; `VersioningSheet` pasa `keepLast: 5`) **mas cualquier revision referenciada como cabecera de rama** en `history/branches.json`.
2. Escanea `history/objects/` y elimina unicamente los blobs que ya no son referenciados por ninguna revision conservada, devolviendo el recuento de blobs eliminados.

---

## 6. Recuperacion ante Fallos (`Persistence` Staging y Rollback, `VER-05`)

Los guardados transaccionales (`manifest.rs` + `Libraries/Persistence/src/staging.rs`, `recovery.rs`, `lock.rs`) protegen los proyectos frente a cortes de energia o cierres inesperados a mitad de escritura:

```mermaid
sequenceDiagram
    participant App as AppSession / bi-project
    participant Stage as staging/gen-N/
    participant Journal as journal/
    participant Root as Raiz del Proyecto

    App->>Stage: 1. Escribir JSON y Parquet en staging
    App->>Stage: 2. Escribir manifest.json / archivo commit en staging
    App->>Journal: 3. Rotar archivos previos (BACKUPS_KEPT = 3)
    App->>Stage: 4. Instantanea de archivos vivos en .rollback
    App->>Root: 5. Promover archivos staged (rollback si falla)
    App->>Root: 6. Unico rename atomico de manifest.json (punto de commit)
    App->>Stage: 7. Eliminar residuos de staging/
```

Garantias clave de recuperacion:

- **Unico punto de confirmacion atomico:** Un lector ve siempre la generacion anterior completa o la nueva generacion completa, nunca una mezcla parcial.
- **Recuperacion de `.rollback` pendiente:** Si ocurre un fallo tras iniciar la promocion pero antes del rename final (`SaveStage::BeforeCommit`), al abrir el proyecto se restaura `.rollback` automaticamente, se purgan directorios `staging/gen-*` huerfanos (`purged_staging`) y se emite un `notice` visible para el usuario.
- **Copias de respaldo rotativas (`BACKUPS_KEPT = 3`):** `journal/backup-<counter>.json` conserva las tres copias validas mas recientes de `prisma.json`. Si `prisma.json` no se puede analizar, `load_recovering` recurre al respaldo mas reciente que analice y valide correctamente (negandose a degradar un `schema_version` futuro no soportado).
- **Archivos temporales ignorados:** Los archivos parciales `prisma.json.tmp.<pid>` nunca se leen durante la recuperacion.
- **Bloqueo asesor (`journal/project.lock`):** Impide que dos instancias de Decode BI escriban simultaneamente en el mismo proyecto; el nucleo del SO libera el bloqueo automaticamente si un proceso muere inesperadamente.

---

## 7. Exportacion PBIP/TMDL Amigable para Git (`VER-04`)

Dado que los directorios `.prisma` contienen archivos binarios `data/*.parquet`, `export_git_friendly_pbip` (`bi_project::semantic_diff`) exporta un espacio de trabajo textual determinista (`*.pbip`, `*.SemanticModel/definition/*.tmdl`, `*.Report/definition/pages/*.json`) sin blobs de datos binarios. Exportaciones repetidas del mismo estado semantico producen archivos byte-identicos aptos para commits, pull requests y diffs linea a linea en Git.
