---
title: Referencia de prisma-cli
description: Referencia completa de los 17 comandos de prisma-cli, flags globales, códigos de salida, confinamiento de ruta raíz y formato de salida JSON.
sidebar:
  label: prisma-cli
---

`prisma-cli` (`Applications/Prisma/apps/cli/src/main.rs`, paquete `prisma-cli` `0.1.0`) es la interfaz de línea de comandos headless para proyectos Prisma BI. Opera exclusivamente sobre `bi_application::AppSession`, valida los comandos centrales frente a `prisma_command_registry()` con `Access::trusted()`, aplica bloqueos de archivo del proyecto y opcionalmente confina todas las rutas a un directorio raíz de espacio de trabajo.

## Flags Globales

| Flag | Valor | Por Defecto | Comportamiento |
|---|---|---|---|
| `--json` | Ninguno | `false` | Emite sobres JSON estructurados (`{"ok":true,"data":...}` en `stdout`; `{"ok":false,"error":"...","code":<2|3>}` en `stderr`) en lugar de texto legible para humanos. |
| `--root` | `<dir>` | `None` | Canonicaliza `<dir>` y confina dentro de él cada ruta de proyecto, archivo de entrada, política, especificación y salida. Rechaza componentes `..` y cualquier ruta que escape de `<dir>` con código de salida `2`. |

## Códigos de Salida

| Código | Variantes de DomainError | Significado |
|---|---|---|
| `0` | N/A | El comando finalizó correctamente. |
| `2` | `DomainError::Input`, `DomainError::Semantic` | Rechazo corregible por el usuario: argumentos faltantes, comando desconocido, parámetro JSON/esquema inválido, bloqueo tomado por otro proceso, archivo origen faltante, ruta fuera de `--root`, archivo de salida existente sin `--overwrite`, fallo de `validate-model` o fallo en aserción de `test-measures`. |
| `3` | `DomainError::Execution`, `DomainError::Internal`, `DomainError::Invariant` | Fallo de ejecución interno o inesperado (error de E/S, sidecar corrupto/ilegible al guardar, fallo de renderizado). |

## Resumen de Comandos (17 Comandos)

| Comando | ID en Registro | Efecto | Propósito |
|---|---|---|---|
| `commands` | N/A | Lectura | Listar los 22 comandos de `prisma_command_registry()` |
| `describe` | N/A | Lectura | Describir el esquema y las compuertas de un comando registrado |
| `project init` | `project.init` | Escritura | Crear un nuevo paquete de proyecto Prisma vacío |
| `project info` | `project.info` | Lectura | Inspeccionar metadatos del proyecto y legibilidad de datasets |
| `import` | `table.import` | Escritura | Importar CSV, Parquet o JSON al modelo |
| `transform` | `transform.apply` | Escritura | Registrar y ejecutar un paso `TransformOp` en el pipeline |
| `query` | `query.evaluate` | Lectura / Escritura (si `--formula` añade medida) | Evaluar una medida o fórmula DAX ad-hoc |
| `export` | `export.run` | Escritura | Exportar página, visual o tabla a PDF, PNG, XLSX, PPTX o CSV |
| `refresh` | `source.refresh` | Escritura | Recargar cada tabla desde su origen registrado |
| `export-obid` | N/A | Escritura | Exportar proyecto a un archivo `.obid` (formato borrador) |
| `import-obid` | N/A | Escritura | Importar un archivo `.obid` a un proyecto Prisma |
| `export-pbip` | N/A | Escritura | Exportar proyecto como directorio PBIP + PBIR + TMDL |
| `export-pbit` | N/A | Escritura | Exportar proyecto como plantilla `.pbit` sin datos |
| `snapshot` | N/A | Escritura | Confirmar una instantánea (snapshot) CAS incremental |
| `restore-snapshot` | N/A | Escritura | Restaurar de forma no destructiva una revisión CAS anterior |
| `validate-model` | N/A | Lectura | Validar el modelo semántico y construir grafo de dependencias |
| `test-measures` | N/A | Lectura | Ejecutar aserciones escalares de medidas desde un archivo JSON |

---

## Referencia de Comandos

### 1. `commands`

- **Sintaxis**: `prisma-cli commands [--json]`
- **Argumentos / Opciones**: Ninguno.
- **Comportamiento**: Invoca `prisma_command_registry().to_json()`, devolviendo `{ "count": 22, "commands": [...] }`. En modo texto imprime `<count> commands`.
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json commands
  ```

### 2. `describe`

- **Sintaxis**: `prisma-cli describe <command-id> [--json]`
- **Argumentos posicionales**: `<command-id>` (requerido) — identificador con puntos como `table.import`.
- **Comportamiento**: Invoca `prisma_command_registry().describe(id)` e imprime su mini-doc de parámetros, JSON Schema y flags `effect`, `permission`, `confirmation` e `history`.
- **Errores**: La ausencia de `<command-id>` o un identificador desconocido devuelven código de salida `2`.
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json describe table.import
  ```

### 3. `project init`

- **Sintaxis**: `prisma-cli project init <project-dir> [--name <name>] [--json] [--root <dir>]`
- **ID en Registro**: `project.init` (`Effect::Write`, `Permission::Write`, `Confirmation::None`)
- **Argumentos posicionales**: `<project-dir>` (requerido) — directorio destino para el paquete de proyecto.
- **Opciones**: `--name <name>` (opcional, por defecto `"Prisma Project"`).
- **Comportamiento**: Adquiere un `ProjectLock`, crea un `Project::empty` con id `prisma-cli`, escribe el paquete transaccional y un grafo de transformación vacío, y devuelve `{ project_dir, name, digest }`.
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json project init ./my_proj --name "SalesDemo"
  ```

### 4. `project info`

- **Sintaxis**: `prisma-cli project info <project-dir> [--json] [--root <dir>]`
- **ID en Registro**: `project.info` (`Effect::Read`, `Permission::Read`, `Confirmation::None`)
- **Argumentos posicionales**: `<project-dir>` (requerido).
- **Comportamiento**: Abre el proyecto sin abortar ante datasets ilegibles (`open_session_without_data`) e inspecciona la legibilidad del sidecar/origen de cada tabla. Devuelve `{ id, name, tables, measures, pages, document_digest, table_status }`.
- **Restricciones**: No modifica el proyecto; adquiere un bloqueo del proyecto durante la lectura.
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json project info ./my_proj
  ```

### 5. `import`

- **Sintaxis**: `prisma-cli import <project-dir> <csv|parquet|json> <file> --table <name> [--json] [--root <dir>]`
- **ID en Registro**: `table.import` (`Effect::Write`, `Permission::Write`, `Confirmation::None`)
- **Argumentos posicionales**: `<project-dir>`, `<csv|parquet|json>`, `<file>` (todos requeridos).
- **Opciones**: `--table <name>` (requerido).
- **Comportamiento**: Lee el archivo de origen usando `MemoryBudget::default()`, deriva `TableId` desde `name.to_lowercase()`, registra `TableSource` si no existe, registra el dataset columnar en `AppSession`, escribe sidecars Arrow/Parquet y guarda el paquete. Devuelve `{ table, rows }`.
- **Errores**: Formato no soportado, ausencia de `--table`, sidecars existentes corruptos (`refuse_unrewritten_sidecars`) o fallo de confinamiento de ruta.
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json import ./my_proj csv ./sales.csv --table Sales
  ```

### 6. `transform`

- **Sintaxis**: `prisma-cli transform <project-dir> <query-id> <table-id> <op-json> [--json] [--root <dir>]`
- **ID en Registro**: `transform.apply` (`Effect::Write`, `Permission::Write`, `Confirmation::None`)
- **Argumentos posicionales**:
  - `<project-dir>`: Directorio del proyecto.
  - `<query-id>`: Identificador de la consulta de transformación (también se convierte en nombre/id de la tabla resultante).
  - `<table-id>`: Identificador de tabla origen existente en el modelo semántico.
  - `<op-json>`: Objeto `bi_transform::TransformOp` serializado en JSON.
- **Comportamiento**: Registra los batches de datasets existentes como orígenes Arrow, inserta o actualiza un `QueryPipeline` de un paso (`cli_step_1`) en el grafo de transformación, ejecuta `apply_transforms()`, persiste orígenes en `sources/<id>.parquet` y `transforms/graph.json`, y guarda el paquete. Devuelve `{ query_id, table, rows }`.
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json transform ./my_proj q_sales sales '{"LimitRows":{"count":2}}'
  ```

### 7. `query`

- **Sintaxis**: `prisma-cli query <project-dir> [--measure <name>] [--formula <dax>] [--dimension <Table[Column]>] [--json] [--root <dir>]`
- **ID en Registro**: `query.evaluate` (`Effect::Read`, `Permission::Read`, `Confirmation::None`)
- **Argumentos posicionales**: `<project-dir>` (requerido).
- **Opciones**:
  - `--measure <name>`: Nombre de una medida existente, o nombre asignado a la medida ad-hoc cuando se usa `--formula` (por defecto `"CliMeasure"` si se pasa `--formula` sin `--measure`).
  - `--formula <dax>`: Expresión DAX ad-hoc.
  - `--dimension <Table[Column]>`: Columna de agrupación opcional con sintaxis `Table[Column]`.
- **Comportamiento y Nota de Efecto Lateral**: Se requiere al menos `--measure` o `--formula`. Cuando se proporciona `--formula` y aún no existe una medida con ese nombre, `prisma-cli` añade la medida mediante `Command::AddMeasure` y **guarda el proyecto** antes de evaluar. Devuelve `{ rows: [{ keys, values }] }`.
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json query ./my_proj --formula "SUM(Sales[Amount])" --measure TotalSales --dimension "Sales[Category]"
  ```

### 8. `export`

- **Sintaxis**: `prisma-cli export <project-dir> --out <file> [--format <pdf|vector_pdf|png|xlsx|pptx|csv>] [--page <id>] [--table <name>] [--visual <id>] [--scale <number>] [--overwrite] [--json] [--root <dir>]`
- **ID en Registro**: `export.run` (`Effect::Write`, `Permission::Write`, `Confirmation::None`)
- **Opciones**:
  - `--out <file>` (requerido): Ruta de salida.
  - `--format <fmt>` (por defecto `"pdf"`): Uno de `pdf`, `vector_pdf`, `png`, `xlsx`, `pptx`, `csv`.
  - `--page <id>` (por defecto: primera página del informe): Página objetivo para `pdf`, `vector_pdf`, `png`, `pptx` o `xlsx`/`csv` de visual.
  - `--table <name>`: Nombre o id de tabla (soportado por `csv` y `xlsx`).
  - `--visual <id>`: Identificador de visual (soportado por `csv` y `xlsx`).
  - `--scale <number>` (por defecto `1.0`): Factor de escala para `pdf`, `vector_pdf` y `png`.
  - `--overwrite` (por defecto `false`): Permite reemplazar un archivo existente.
- **Restricciones**:
  - `csv` requiere `--table <name>` o `--visual <id>`.
  - `pptx` exporta exactamente una página (la indicada por `--page`, o la primera página).
  - `xlsx` sin `--table` ni `--visual` exporta cada visual de consulta completo, visible, distinto de segmentador y no estático en todas las páginas.
  - Falla con código `2` si el destino existe y no se especifica `--overwrite`.
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json export ./my_proj --format pdf --out ./report.pdf --overwrite
  ```

### 9. `refresh`

- **Sintaxis**: `prisma-cli refresh <project-dir> [--json] [--root <dir>]`
- **ID en Registro**: `source.refresh` (`Effect::Write`, `Permission::Write`, `Confirmation::None`)
- **Comportamiento**: Recorre cada tabla del modelo, recarga su dataset desde su `TableSource` registrado mediante `read_source_arrow`, adjunta los datasets actualizados y guarda el proyecto. Devuelve `{ refreshed: <count> }`.
- **Errores**: Rechaza con código `2` si alguna tabla carece de `TableSource` registrado (`table '<name>' has no source`).
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json refresh ./my_proj
  ```

### 10. `export-obid`

- **Sintaxis**: `prisma-cli export-obid <project-dir> --out <file.obid> [--timestamp <iso8601>] [--json] [--root <dir>]`
- **Opciones**: `--out <file.obid>` (requerido), `--timestamp <iso8601>` (por defecto `"2026-12-06T00:00:00Z"`).
- **Comportamiento**: Llama a `bi_project::export_project_to_obid` para generar un archivo `.obid` autocontenido (formato borrador local; véase [CLI y Servidor MCP de OBID](../../obid/cli-and-mcp/)).
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json export-obid ./my_proj --out ./model.obid
  ```

### 11. `import-obid`

- **Sintaxis**: `prisma-cli import-obid <file.obid> --dest <dir> [--json] [--root <dir>]`
- **Argumentos posicionales**: `<file.obid>` (requerido).
- **Opciones**: `--dest <dir>` (requerido).
- **Comportamiento**: Llama a `bi_project::import_obid_to_project` y devuelve `{ project, report }`.
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json import-obid ./model.obid --dest ./imported_proj
  ```

### 12. `export-pbip`

- **Sintaxis**: `prisma-cli export-pbip <project-dir> --out <dir> [--policy <policy.json>] [--timestamp <iso8601>] [--audit-log <file.jsonl>] [--json] [--root <dir>]`
- **Opciones**:
  - `--out <dir>` (requerido): Directorio destino para la salida PBIP + PBIR + TMDL.
  - `--policy <policy.json>` (opcional): Ruta a un JSON `bi_project::ExportSecurityPolicy`. Si se especifica, ejecuta `export_pbip_restricted`.
  - `--timestamp <iso8601>` (por defecto `"2026-12-06T00:00:00Z"`): Usado junto con `--policy`.
  - `--audit-log <file.jsonl>` (por defecto `<project-dir>/journal/export_audit.jsonl`): Usado junto con `--policy`.
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json export-pbip ./my_proj --out ./pbip_out
  ```

### 13. `export-pbit`

- **Sintaxis**: `prisma-cli export-pbit <project-dir> --out <file.pbit> [--json] [--root <dir>]`
- **Opciones**: `--out <file.pbit>` (requerido).
- **Comportamiento**: Llama a `bi_project::export_pbit_archive` para generar una plantilla `.pbit` sin datos.
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json export-pbit ./my_proj --out ./template.pbit
  ```

### 14. `snapshot`

- **Sintaxis**: `prisma-cli snapshot <project-dir> [--message <text>] [--timestamp <iso8601>] [--json] [--root <dir>]`
- **Opciones**: `--message <text>` (por defecto `"snapshot"`), `--timestamp <iso8601>` (por defecto `"2026-12-06T00:00:00Z"`).
- **Comportamiento**: Llama a `bi_project::commit_cas_snapshot` para registrar una revisión incremental deduplicada en almacenamiento direccionado por contenido (CAS) y devuelve los metadatos de la revisión serializados.
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json snapshot ./my_proj --message "Before model refactor"
  ```

### 15. `restore-snapshot`

- **Sintaxis**: `prisma-cli restore-snapshot <project-dir> --revision <id> [--timestamp <iso8601>] [--json] [--root <dir>]`
- **Opciones**: `--revision <id>` (requerido), `--timestamp <iso8601>` (por defecto `"2026-12-06T00:00:00Z"`).
- **Comportamiento**: Llama a `bi_project::restore_cas_revision` para restaurar de forma no destructiva una revisión previa como una nueva entrada de revisión.
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json restore-snapshot ./my_proj --revision rev-0001
  ```

### 16. `validate-model`

- **Sintaxis**: `prisma-cli validate-model <project-dir> [--json] [--root <dir>]`
- **Comportamiento**: Abre la sesión, ejecuta `bi_domain::validate_model` y `bi_domain::build_dependency_graph`. Si `validation.valid` es `false`, devuelve un error `DomainError::Semantic` y sale con código `2`.
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json validate-model ./my_proj
  ```

### 17. `test-measures`

- **Sintaxis**: `prisma-cli test-measures <project-dir> --spec <assertions.json> [--json] [--root <dir>]`
- **Opciones**: `--spec <assertions.json>` (requerido) — arreglo JSON de objetos de aserción:
  ```json
  [
    { "measure": "TotalSales", "expected_scalar": 175.0, "tolerance": 0.0001 }
  ]
  ```
  (`tolerance` es opcional y su valor por defecto es `1e-4`).
- **Comportamiento**: Evalúa cada medida en contexto escalar (`dimension: None`) y verifica `|(actual - expected)| <= tolerance`. Si falla una o más aserciones, sale con código `2` (`DomainError::Semantic`); en caso contrario devuelve `{ passed, failed: 0, results }`.
- **Ejemplo**:
  ```bash
  ./Applications/Prisma/target/debug/prisma-cli --json test-measures ./my_proj --spec ./assertions.json
  ```

## Páginas Relacionadas

- [Resumen de CLI](./)
- [Registro de Comandos](../command-registry/)
- [Referencia de prisma-mcp](../mcp/prisma-mcp/)
