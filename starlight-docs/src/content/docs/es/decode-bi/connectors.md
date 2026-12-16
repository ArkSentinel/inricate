---
title: Conexion a Datos
description: Conectores soportados en etl-connectors y bi-connectors, DirectQuery local en SQLite, Introducir datos, resolucion de credenciales, TLS, tipos de datos, limites exactos, errores comunes y actualizacion de origenes.
sidebar:
  label: Conexion a Datos
---

La ingesta de datos en Decode BI esta gestionada por `bi-connectors` (que envuelve a `etl-connectors` de `Engines/ETL`), **DirectQuery** local sobre SQLite (`direct_query.rs`) y **Introducir datos (Enter Data)** (`entered.rs`). La ingesta se ejecuta de forma independiente del motor semantico (Ravel) para transmitir archivos grandes en lotes Arrow `RecordBatch` de `65,536` filas dentro de presupuestos de memoria explicitos.

Dos principios rigen cada conector:

1. **Nunca adivinar en silencio:** Una columna que mezcla numeros y texto se rechaza como defecto de datos en lugar de convertirla silenciosamente a nulos o cadenas.
2. **Nunca materializar sin necesidad:** Las vistas previas leen ventanas acotadas (`preview_*`), y las cargas completas comprueban las dimensiones declaradas o estimadas contra `MemoryBudget` / `EtlMemoryBudget` antes de materializar.

---

## 1. Inventario de Conectores (Los 13 `etl-connectors` + Superficies Decode BI)

`etl_connectors::ConnectorRegistry::with_builtins` registra **13 tipos de conectores integrados** (`Engines/ETL/crates/etl-connectors/src/registry.rs`). No todos los 13 estan expuestos en todas las superficies UI o CLI de Decode BI; la siguiente tabla documenta la exposicion exacta entre `etl-connectors`, `bi-connectors` / `prisma-cli` y `ImportSheetController` de macOS.

| Tipo (`kind`) | Registro `etl-connectors` | `bi-connectors` / `prisma-cli` | Superficie UI macOS | Notas |
|---|---|---|---|---|
| `csv` | Si | Si (`read_csv_arrow`, `prisma-cli import csv`) | `ImportSheetController` (`CSV`) | Texto delimitado RFC 4180 |
| `tsv` | Si | Si (`read_tsv_arrow` via `etl_connectors`) | `CSV` (configuracion de delimitador) | Texto separado por tabuladores |
| `xlsx` | Si | Si (`read_xlsx_arrow`) | `ImportSheetController` (`Excel`) | Requiere nombre explicito de hoja |
| `parquet` | Si | Si (`read_parquet_arrow`, `prisma-cli import parquet`) | `ImportSheetController` (`Parquet`) | Arrow 59 / Parquet 59 (snappy, gzip, brotli, lz4, zstd) |
| `sqlite` | Si | Si (`read_sqlite_arrow`) | `ImportSheetController` (`SQLite`) | `SQLITE_OPEN_READ_ONLY`, requiere tabla o vista |
| `json` | Si | Si (`read_json_arrow`, `prisma-cli import json`) | Via conexion/CLI | NDJSON plano; rechaza `Struct`/`List`/`Map` anidados |
| `folder` | Si | Si (`read_folder_arrow`) | Via conexion/API | Escanea `.parquet`/`.csv` deterministamente, anade `__source_file`, rechaza symlinks que escapen |
| `arrow-ipc` | Si | Via `etl-connectors` (`ArrowIpcConnector`) | No en `ImportSheetController` | Admite `format`: `file` o `stream` |
| `http` | Si | Via `etl-connectors` (`HttpConnector`) | `SourceSettingsSheet` / conexion | Flujos NDJSON o `json-array`, paginacion RFC 8288 `Link` |
| `postgres` | Si | Via `etl-connectors` (`PostgresConnector`) | `SourceSettingsSheet` / conexion | Solo lectura, TLS `rustls` obligatorio |
| `mysql` | Si | Via `etl-connectors` (`MySqlConnector`) | `SourceSettingsSheet` / conexion | Solo lectura, verificacion de identidad TLS obligatoria |
| `mariadb` | Si | Via `etl-connectors` (`MySqlConnector`) | `SourceSettingsSheet` / conexion | Comparte conector MySQL con TLS obligatorio |
| `sqlserver` | Si | Via `etl-connectors` (`SqlServerConnector`) | `SourceSettingsSheet` / conexion | Solo lectura `tiberius`, `EncryptionLevel::Required`, requiere objeto tabla |

Ademas de los 13 `etl-connectors`, Decode BI implementa dos modulos locales especializados en `bi-connectors`:

- **DirectQuery local SQLite** (`crates/bi-connectors/src/direct_query.rs`) — expuesto en macOS en **Datos > DirectQuery...** (`DirectQuerySheet.swift`).
- **Introducir datos (Enter Data)** (`crates/bi-connectors/src/entered.rs`) — expuesto en macOS en **Archivo > Introducir datos...** (`EnterDataSheet.swift`).

---

## 2. DirectQuery Local en SQLite (`direct_query.rs`)

V1.0 soporta ejecucion en vivo / DirectQuery exclusivamente contra una **base de datos SQLite local**, consultando una tabla cada vez en modo estricto de solo lectura.

- **Garantia de solo lectura:** Abre la base de datos mediante URI `file:...?mode=ro` y confirma `PRAGMA query_only`. Tambien verifica la identidad del archivo y la huella de esquema de la tabla antes de cada ventana transmitida.
- **Gramatica SQL analizada por AST:** Las sentencias se analizan en un AST estricto (`DirectQueryPlan`) en lugar de filtrarse por listas negras de palabras:
  ```text
  select_stmt := SELECT projection FROM table_ref [WHERE expr] [LIMIT integer]
  projection  := '*' | ident (',' ident)*
  table_ref   := ident
  expr        := term (OR term)*
  term        := factor (AND factor)*
  factor      := '(' expr ')' | comparison
  comparison  := ident cmp operand | ident IS [NOT] NULL
               | ident [NOT] IN '(' operand (',' operand)* ')'
  cmp         := '=' | '<>' | '!=' | '<' | '<=' | '>' | '>='
  operand     := '?' | '?' integer | number | string | NULL | TRUE | FALSE
  ident       := bare identifier | "double-quoted identifier"
  ```
- **Construcciones SQL rechazadas:** `JOIN`, operadores de conjunto (`UNION`), CTEs (`WITH`), subconsultas, llamadas a funciones, DDL/DML, `ATTACH`, `PRAGMA`, `EXPLAIN`, comentarios, multiples sentencias, `OFFSET`, `GROUP BY`, `ORDER BY` y tablas de sistema `sqlite_*`.
- **Enlace de parametros:** Los marcadores `?` y `?N` (base 1) se enlazan como parametros `rusqlite` (nunca se interpolan en texto SQL). Mezclar `?` y `?N` se rechaza (`MixedParameters`).
- **Manejo de tipos y BLOB:** Los valores `BLOB` se muestran como texto hexadecimal en minusculas con prefijo `0x` (a diferencia de la importacion SQLite, que rechaza `BLOB`). Ventanas iniciales vacias o compuestas solo por `NULL` infieren tipos desde el tipo declarado en SQLite (`DATE` pasa a ser texto).

### Limites de DirectQuery

| Constante de Limite | Valor | Comportamiento al Exceder |
|---|---|---|
| `MAX_WINDOW_ROWS` | `65,536` filas | Transmitidas por ventana |
| `MAX_WINDOW_BYTES` | `8 MiB` (`8 * 1024 * 1024`) | Rechazado con `DirectQueryError::WindowTooLarge` |
| `MAX_TOTAL_ROWS` | `1,000,000` filas | Rechazado con `DirectQueryError::RowLimitExceeded` (nunca se trunca en silencio) |
| `DEFAULT_DEADLINE` | `30` segundos | Rechazado con `DirectQueryError::DeadlineExceeded` |
| `MAX_SQL_BYTES` | `64 KiB` (`64 * 1024`) | Rechazado en tiempo de analisis |
| `MAX_NESTING` | `64` niveles | Rechazado en tiempo de analisis |

---

## 3. Introducir Datos (`entered.rs`)

Introducir datos construye una tabla tipada a partir de una rejilla TSV pegada o editada sin archivos externos.

- **Tipos declarados soportados (`EnteredType`):**
  - `text` -> Arrow `Utf8` (`ColumnTypeKind::Text`)
  - `number` -> Arrow `Float64` o `Decimal128` (escala maxima `4`, precision maxima `38`) (`ColumnTypeKind::Number`)
  - `integer` -> Arrow `Int64` dentro del rango entero exacto de flotante (`±9,007,199,254,740,992` = `2^53`) (`ColumnTypeKind::Number`)
  - `date` -> Arrow `Date32` o `Date64` desde texto ISO `YYYY-MM-DD` / fecha-hora (`ColumnTypeKind::Text` en el modelo)
  - `boolean` -> Arrow `Boolean` (`ColumnTypeKind::Boolean`)
- **Seguridad contra formulas:** Las celdas que comienzan con `=` o `@` nunca se evaluan. En columnas `text` se almacenan literalmente; en cualquier otro tipo de columna se rechazan.
- **Nulos frente a cadenas vacias:** Las celdas vacias sin comillas se convierten en `NULL`; `""` entre comillas se convierte en cadena vacia.

### Limites de Introducir Datos

| Constante de Limite | Valor | Variante de Error |
|---|---|---|
| `ENTERED_MAX_ROWS` | `10,000` filas de datos | `EnteredDataError::TooManyRows` |
| `ENTERED_MAX_COLUMNS` | `256` columnas | `EnteredDataError::TooManyColumns` |
| `ENTERED_MAX_CELL_BYTES` | `65,536` bytes UTF-8 por celda | `EnteredDataError::CellsRejected` |
| `ENTERED_MAX_TSV_BYTES` | `8 MiB` (`8 * 1024 * 1024`) en total | `EnteredDataError::TsvTooLarge` |

---

## 4. Autenticacion, Credenciales y TLS

Los conectores que acceden a endpoints remotos o bases de datos (`http`, `postgres`, `mysql`, `mariadb`, `sqlserver`) aplican separacion estricta de credenciales:

- **`credential_ref` opaco:** `ConnectorSourceRef` solo transporta `id`, `kind`, `locator` (redactado en `Debug`) y una referencia opaca opcional `credential_ref`. Las contrasenas o tokens incrustados directamente en cadenas de conexion o localizadores (como `password=...` en PostgreSQL o contrasenas/opciones de consulta `?`/`#` en URL de MySQL) se rechazan explicitamente.
- **`CredentialResolver` y Keychain del SO:** Al abrir la conexion, `CredentialResolver::resolve(credential_ref)` recupera los secretos en `SecretString` (cuya salida `Debug` siempre es `SecretString([REDACTED])`). En Decode BI, los secretos se guardan en el llavero de la plataforma (`OsKeychainStore` usando `Security.framework` en macOS bajo `KEYCHAIN_SERVICE`) y nunca se escriben en `prisma.json`, `transforms.json`, `connections.json` ni en logs.
- **Exigencia de TLS / `rustls`:**
  - **PostgreSQL (`postgres_connector.rs`):** Exige `SslMode::Require` con `rustls` (`config_platform_verifier` o certificado raiz PEM/DER explicito mediante `with_tls_root_cert`), proveedor criptografico `ring` y ALPN.
  - **MySQL / MariaDB (`mysql_connector.rs`):** Exige `SslOpts` con `with_danger_skip_domain_validation(false)` y `with_danger_accept_invalid_certs(false)`, soporta `with_tls_root_cert` personalizado y deshabilita opciones en URL (`?`, `#`) para impedir la omision de TLS.
  - **SQL Server (`sqlserver_connector.rs`):** Exige `EncryptionLevel::Required` mediante `tiberius`.
  - **HTTP (`http_connector.rs`):** Admite tokens bearer via `CredentialResolver` o cabecera en memoria sin registrar secretos.

---

## 5. Opciones de Configuracion (`ConnectorSpec`)

En `etl-connectors`, `ConnectorSpec` acepta entradas tipadas `ConnectorOption` (`Text`, `Integer`, `Boolean`) y rechaza opciones desconocidas por tipo:

| Conector | Opciones aceptadas en `ConnectorSpec.options` | Objeto (`spec.object`) |
|---|---|---|
| `csv`, `tsv`, `parquet`, `json`, `folder` | Ninguna via registro (`CsvOptions`/`ParquetOptions` en API Rust directa) | No permitido |
| `xlsx` | Ninguna via registro (`XlsxOptions` en API Rust directa) | Opcional en vista previa, obligatorio en lectura completa (nombre de hoja) |
| `sqlite` | Ninguna via registro (`SqliteOptions` en API Rust directa) | Obligatorio para lectura (nombre de tabla o vista) |
| `arrow-ipc` | `format`: `"file"` (por defecto) o `"stream"` | No permitido |
| `http` | `credential_ref`, `format` (`"ndjson"` / `"json-array"`), `timeout_ms`, `max_response_bytes`, `max_rows`, `sample_rows`, `max_retries`, `follow_link_pagination` | No permitido |
| `postgres` | `credential_ref` (obligatorio), `schema` (por defecto `"public"`), `timeout_ms`, `batch_rows` | Opcional (nombre de tabla) |
| `mysql`, `mariadb` | `credential_ref` (obligatorio), `schema` (por defecto `"default"`), `timeout_ms`, `batch_rows` | Opcional (nombre de tabla) |
| `sqlserver` | `credential_ref` (obligatorio), `schema` (por defecto `"dbo"`), `timeout_ms`, `batch_rows` | Obligatorio (nombre de tabla) |

---

## 6. Tipos de Datos e Inferencia

Durante la ingesta, los conectores mapean los valores de origen a tipos Arrow (`Int64`, `Float64`, `Decimal128`, `Boolean`, `Utf8`, `Timestamp`, `Duration`) y al modelo de dominio de Decode BI (`ColumnTypeKind`):

| `ColumnTypeKind` de Dominio | Representacion Arrow en Sesion | Notas |
|---|---|---|
| `Number` | `Float64` (o `Int64`/`Decimal128` en Introducir datos) | `attach_reopened_datasets` normaliza `Int`/`UInt`/`Float` a `Float64` |
| `Text` | `Utf8` | Fechas y horas de CSV/XLSX/SQLite se almacenan como texto ISO-8601 `Utf8` |
| `Boolean` | `Boolean` | `true`/`false` |
| `Unknown` | Rechazado al cargar el modelo Ravel | Toda columna debe resolverse a un tipo concreto antes de que Ravel cargue el modelo |

---

## 7. Limites Exactos de Memoria y Tamano

### Presupuestos Compartidos de Ingesta (`EtlMemoryBudget` y `bi_domain::MemoryBudget`)

| Eje | Tope por Defecto | Ambito |
|---|---|---|
| `max_bytes` | `512 MiB` (`536,870,912` bytes) | Por tabla |
| `max_session_bytes` | `1 GiB` (`1,073,741,824` bytes) | Combinado entre todas las tablas cargadas en la sesion |
| `max_rows` | `1,000,000` filas | Por tabla |
| `max_columns` | `1,024` columnas | Por tabla |
| `max_cells` | `8,000,000` celdas (`rows * columns`) | Por tabla |

### Limites Especificos por Conector

| Conector | Limite | Valor | Proposito |
|---|---|---|---|
| **XLSX** | `MAX_XLSX_UNCOMPRESSED_BYTES` | `1 GiB` (`1,073,741,824` bytes) | Comprobado en el directorio central ZIP antes de analizar hojas (proteccion contra bombas ZIP) |
| **XLSX** | `MAX_XLSX_SHEETS` | `64` hojas | Rechaza libros sobredimensionados |
| **SQLite** | `MAX_SQLITE_TEXT_BYTES` | `512 MiB` | Limita el texto UTF-8 total por objeto importado |
| **SQLite** | `MAX_SQLITE_OBJECTS` | `1,024` tablas/vistas | Limita el listado del selector de esquema |
| **HTTP** | `timeout` / `max_response_bytes` / `max_rows` por defecto | `30s` / `512 MiB` / `1,000,000` filas | `MAX_ROW_BYTES = 16 MiB`, `MAX_PAGES = 10,000`, `MAX_RETRIES = 5`, `MAX_RETRY_DELAY = 30s` |
| **PostgreSQL** | `DEFAULT_TIMEOUT` / `MAX_BATCH_ROWS` / `MAX_CELL_BYTES` | `30s` / `4,096` filas / `16 MiB` | Transmision acotada por lotes |
| **MySQL / MariaDB** | `DEFAULT_TIMEOUT` / `MAX_BATCH_ROWS` / `MAX_BATCH_BYTES` / `MAX_COLUMNS` | `30s` / `16,384` filas / `8 MiB` / `4,096` cols | `MAX_CELL_BYTES = 16 MiB` |
| **SQL Server** | `timeout` / `MAX_BATCH_ROWS` / `MAX_CELL_BYTES` / `MAX_SCAN_PREDICATES` | `30s` / `4,096` filas / `64 KiB` / `100` | Transmision TDS acotada |
| **CSV Inline MCP** | `MAX_INLINE_CSV_BYTES` | `1 MiB` | Aplica solo a cargas CSV inline por MCP (las exportaciones a disco se transmiten en flujo) |

---

## 8. Errores Comunes y Actualizacion de Origenes

### Errores Comunes de Ingesta

- **`column mixes incompatible types`:** Un lote muestreado o posterior contiene texto en una columna numerica o numeros en una columna de texto. Corrija los datos de origen o realice un casting explicito en el [Editor ETL](../etl-editor/).
- **`above the ... table budget` / `session budget`:** La tabla supera `1,000,000` filas, `8,000,000` celdas, `512 MiB` por tabla o `1 GiB` en la sesion. Filtre o agregue filas durante la preparacion.
- **`SQLite column ... has unsupported type BLOB`:** Las tablas SQLite importadas rechazan columnas `BLOB` (use DirectQuery si necesita inspeccionar `BLOB` codificados en hexadecimal).
- **`WAL mode ... -shm index cannot be created`:** Las bases SQLite en modo solo lectura con WAL requieren un directorio escribible para `-shm` o hacer checkpoint a `journal_mode=delete`.
- **`refusing symbolic link` / `symlink escapes`:** El conector `folder` rechaza enlaces simbolicos que apunten fuera del directorio seleccionado.

### Actualizacion de Origenes (Refresh)

- **Actualizacion manual:** Elija **Archivo > Actualizar** en macOS o ejecute `prisma-cli refresh <project-dir>`. Decode BI vuelve a leer cada `TableSource` registrado, valida la compatibilidad de esquema contra el modelo publicado, intercambia los conjuntos de datos atomicamente mediante copy-on-write y reescribe los sidecars `data/*.parquet` al guardar.
- **Actualizacion automatica de pagina (`bi-application/src/refresh.rs`, `RefreshPolicyView.swift`):** Soporta politicas de actualizacion por pagina con intervalos desde `MIN_REFRESH_INTERVAL = 60` segundos hasta `MAX_REFRESH_INTERVAL = 24` horas. Los fallos conservan la instantanea actual y reintentan con retroceso exponencial (`RETRY_BASE = 1s` hasta `RETRY_CAP = 60s`).
