---
title: Soporte y Resolucion de Problemas
description: Preguntas frecuentes (FAQ), resolucion de problemas, clases de error, recuperacion de documentos, diagnosticos y paquetes de soporte redactados (inricate-observability), consejos de rendimiento, limitaciones conocidas y notas de la version V1.0.
sidebar:
  label: Soporte
---

Esta guia cubre el diagnostico de errores, la recuperacion de documentos, los paquetes de soporte con preservacion de privacidad (`inricate-observability`), la optimizacion de rendimiento, las limitaciones conocidas de V1.0 y las notas de lanzamiento ancladas a la compilacion V1.0 (`SOURCE_VERSIONS.json`).

---

## 1. Taxonomia de Errores y Mensajes (`DomainError`)

Todo error visible para el usuario en Decode BI se clasifica en una de cuatro categorias (`crates/bi-domain/src/error.rs`, ADR 0004):

| Clase | Significado | Impacto en Estado | Codigo Salida CLI |
|---|---|---|---|
| `input` | Archivo invalido, tipo no soportado, presupuesto excedido o bloqueo activo | Estado previo del documento intacto | `2` |
| `semantic` | Formula DAX invalida, tabla/columna/medida desconocida o ciclo en el modelo | Modelo sin cambios | `2` |
| `execution` | Archivo faltante, error de permisos del SO, timeout u operacion cancelada | Documento sin cambios | `3` |
| `internal` | Violacion de invariante interna con un `support_id` | Reportado con `support_id` para diagnostico | `3` |

---

## 2. Diagnosticos y Paquete de Soporte (`inricate-observability`)

Al reportar una incidencia, Decode BI puede generar un archivo ZIP determinista y redactado llamado **Paquete de soporte** (**Ayuda > Crear paquete de soporte...** en macOS, `Core.supportBundle`, `Libraries/Security/crates/inricate-observability/src/bundle.rs`).

### Garantia de Privacidad

Por construccion, el paquete de soporte **nunca incluye** valores de celdas, formulas DAX, valores de filtros, nombres visibles de tablas ni rutas absolutas sin redactar. Las rutas se redactan mediante `inricate_observability::redact` (`~` o `...`) y las tablas se representan por identificadores internos.

### Contenido del Paquete de Soporte (Exactamente 6 Entradas, Tope `MAX_BYTES = 1 MiB`)

| Entrada | Contenido |
|---|---|
| `versions.json` | Version de la aplicacion, version ABI FFI, version de esquema de proyecto, commit del motor Ravel, SO y arquitectura (`arm64` / `x86_64`) |
| `manifest.json` | Estructura redactada del proyecto abierto (`support_shape`) |
| `log.txt` | Las `LOG_LINES = 200` lineas mas recientes de `prisma.log`, ya redactadas |
| `pilot.json` | Resumen de rendimiento/piloto (muestras, medianas, fallos) |
| `summary.txt` | Recuentos de tablas/filas, numero de origenes ilegibles, ultima clase de error |
| `README.txt` | Explicacion de que se incluye y que se excluye en el paquete |

### Variables de Entorno de Registro Local

- `PRISMA_LOG_LEVEL`: `info` (por defecto; registra inicio y fin de `open`, `import`, `refresh`, `save`, `export`) o `error` (solo fallos).
- `PRISMA_LOG_DIR`: Sobrescribe el directorio de logs por defecto de la plataforma (util para depuracion aislada o CI).

---

## 3. Resolucion de Problemas y Recuperacion de Documentos

### Gatekeeper de macOS Rechaza el Primer Inicio

- **Causa:** `tooling/package-macos.sh` firma `Decode BI.app` de forma ad hoc (`codesign -s -`) sin notarizacion de Apple Developer ID.
- **Solucion:** Abra **Ajustes del Sistema > Privacidad y seguridad**, localice el aviso de `Decode BI.app` y pulse **Abrir de todos modos**.

### Bloqueo de Proyecto Activo (`journal/project.lock`)

- **Causa:** Otra ventana de Decode BI o proceso `prisma-cli` mantiene actualmente el bloqueo asesor sobre el directorio del proyecto.
- **Solucion:** Cierre el otro proceso. Si un proceso anterior se cerro inesperadamente, el nucleo del SO libera `flock` automaticamente; si persiste en un sistema de archivos externo o de red, confirme que no hay otro proceso ejecutandose antes de reabrir.

### `prisma.json` Danado o Guardado Interrumpido

- **Comportamiento de recuperacion:** Al abrir, `bi-project` restaura automaticamente cualquier `.rollback` pendiente de un guardado transaccional interrumpido, purga directorios `staging/gen-*` huerfanos y recurre a la copia de respaldo rotativa valida mas reciente (`journal/backup-<counter>.json`, hasta `BACKUPS_KEPT = 3`) si `prisma.json` no puede analizarse.
- **Rechazo de esquemas futuros:** Si un proyecto indica un `schema_version` superior al soportado por la compilacion en ejecucion (`> 4`), Decode BI rechaza abrirlo para evitar perdida silenciosa de datos. Actualice Decode BI para abrirlo.

### Origenes Externos Ilegibles al Reabrir

- Si un archivo CSV/XLSX/SQLite de origen fue movido o eliminado, Decode BI abre igualmente el proyecto usando los sidecars `data/*.parquet` embebidos (si existen) o marca las tablas faltantes como no disponibles manteniendo consultables las demas (`prisma-cli project info <dir>` muestra `readable` y `reason` por tabla).

### Olvido de Contrasena de Cifrado

- Los contenedores `.prisma` cifrados derivan claves localmente mediante Argon2id (64 MiB). Si pierde la contrasena y no esta guardada en el Keychain del SO, el descifrado es imposible por diseno.

---

## 4. Consejos de Rendimiento

- **Mantengase dentro de los presupuestos de ingesta:** `MemoryBudget` por defecto limita las tablas a `1,000,000` de filas, `8,000,000` de celdas y `512 MiB` por tabla (`1 GiB` por sesion). Filtre filas/columnas innecesarias temprano en el [Editor ETL](../etl-editor/) y desactive **Cargar en el modelo** en consultas intermedias.
- **Use Parquet / Arrow IPC para archivos locales grandes:** Parquet lee subconjuntos de columnas directamente en lotes Arrow de `65,536` filas sin sobrecarga de analisis textual CSV/XLSX.
- **Inspeccione tiempos de consulta:** Abra **Ver > Analizador de rendimiento** (`PerformanceAnalyzerView.swift`) en macOS para revisar la latencia por visual, y consulte `compile_ms` / `exec_ms` / `has_blocking_operator` en las vistas previas de `DataPrepSheet`.
- **Evite operadores bloqueantes innecesarios en vista previa:** `SortRows`, `Distinct`, `Join` y `GroupAggregate` materializan lotes de entrada (`OperatorStreamingClass::Blocking` / `SortDependent` / `GlobalAggregate`).

---

## 5. Preguntas Frecuentes (FAQ)

- **Envia Decode BI datos o telemetria por Internet?**
  No. Todo procesamiento de datos, evaluacion DAX, renderizado, cifrado y verificacion de licencias es 100% local. Solo hay trafico de red si configura explicitamente un origen `http`, `postgres`, `mysql`, `mariadb` o `sqlserver`.
- **Puedo abrir archivos `.pbix` directamente?**
  No. La importacion de `.pbix` no esta implementada en V1.0. Exporte primero los modelos a `PBIP`/`TMDL`, `model.bim` o CSV/Parquet. Consulte [Interoperabilidad](../interoperability/).
- **Por que `ModelDefinitionView` indica solo lectura?**
  `ModelDefinitionView` inspecciona de forma segura el modelo y los metadatos TMDL de Ravel sin atribuirse edicion textual arbitraria no soportada. Edite tablas, medidas y relaciones desde la barra lateral o mediante `prisma-cli`.
- **Donde se guardan mis contrasenas de bases de datos?**
  Exclusivamente en el Keychain de su SO (`OsKeychainStore` / `Security.framework` en macOS). Nunca dentro de `.prisma`, `.prismat`, `.obid` ni logs.

---

## 6. Limitaciones Conocidas de V1.0

1. **Interfaz de escritorio activa solo en macOS:** Windows/Linux (`bi-ui` Iced) e iPadOS estan congelados; `prisma-cli` y `prisma-mcp` ofrecen ejecucion headless multiplataforma.
2. **Firma ad hoc en macOS:** `Decode BI.app` / `Decode BI.dmg` requieren aprobacion inicial en Gatekeeper mediante **Abrir de todos modos** hasta configurar notarizacion con Developer ID.
3. **Sin importacion de `.pbix` ni traduccion de Power Query M:** `REQ-INT-04` y `REQ-INT-05` permanecen sin implementar (`RESEARCH`).
4. **Subconjunto en la UI ETL:** `DataPrepSheet` expone 6 de las 37 variantes de `TransformOp`; `TransformStep.enabled` aun no es conmutable desde la UI de macOS.
5. **Alcance de importacion PBIR y PBIT:** La importacion de visuales PBIR usa `VisualKind::Table` como respaldo; la importacion PBIT lee unicamente `DataModelSchema` (BIM).
6. **Brechas Post-V1 en modelado semantico (`MOD-02..05`):** Relaciones `1:1` y `N:N`, RLS/OLS interactivo en tiempo de consulta, parametros de campo y autoria en Decode BI de columnas/tablas calculadas y grupos de calculo corresponden a Post-V1.
7. **Glifos no ASCII en PDF vectorial:** El PDF vectorial usa codificacion WinAnsi con `/ToUnicode` CMap; los glifos fuera de WinAnsi presentan limitaciones registradas.

---

## 7. Notas de Version V1.0 (Ancladas a `SOURCE_VERSIONS.json`)

- **Nucleo y Motor:** Decode BI `0.1.0` (`6cd68d9f71`) emparejado con Ravel (`09597e6a1a`, `bi-ravel-adapter` `ENGINE_COMMIT = e0daed0e47`) y ETL (`936787940e`), sobre Rust `1.90+` (edition `2024`), `arrow = "59"`, `parquet = "59"` y `datafusion = "55"`.
- **Shell Nativa macOS (`apps/macos`):** `ViewRailController` de 5 vistas (Informe, Datos, Modelo, Consulta DAX, Definicion de Modelo), hojas nativas de Medidas/Medidas rapidas/Relaciones/What-If/Jerarquias de drill/Data Prep/DirectQuery/Introducir datos, seleccion cruzada, segmentadores, marcadores y perfiles de espacio de trabajo.
- **Seguridad y Versionado de Documentos:** Cifrado AES-256-GCM por bloques de `.prisma` con Argon2id (64 MiB), envoltura de DEK en Keychain del SO, firmas multifirmante Ed25519, exportacion restringida RLS/OLS (`ExportSecurityPolicy`) con log de auditoria, `PersistedHistoryV1` (64 marcos), instantaneas CAS incrementales, diff semantico, ramas locales y recuperacion ante fallos con `manifest.json` v4 transaccional.
- **Interoperabilidad y Automatizacion:** Plantillas portables `.prismat`, importacion/exportacion `.obid` (`0.1.0-draft`), intercambio TMDL/`model.bim`/PBIP/PBIT, `prisma-cli` (`validate-model`, `test-measures`, `snapshot`, `restore-snapshot`, `export-pbip`, `export-pbit`, `export-obid`, `import-obid`, `export` PNG/PDF/Vector PDF/XLSX/PPTX/CSV) y `prisma-mcp`.
