---
title: Seguridad de Documentos
description: Contenedores .prisma cifrados (AES-256-GCM por bloques con AAD canonico), proteccion por contrasena Argon2id, envoltura DEK en Keychain del SO, firmas criptograficas Ed25519, integridad SHA-256, exportacion restringida RLS/OLS, logs de auditoria y limites locales.
sidebar:
  label: Seguridad de Documentos
---

Decode BI implementa una arquitectura local-first de documentos seguros compartida entre las aplicaciones de Inricate mediante `Libraries/Security/crates/inricate-security` (`secure_doc.rs`, `credentials.rs`, `archive.rs`, `policy.rs`) y `crates/bi-project` (`secure_container.rs`, `credentials.rs`, `export_policy.rs`). Todas las operaciones criptograficas utilizan exclusivamente crates auditados de RustCrypto, nunca primitivas propias.

---

## 1. Contenedores `.prisma` Cifrados (`DOC-01`)

Al sellar un proyecto desde **Archivo > Seguridad del documento...** (`DocumentSecuritySheet` en macOS) o `bi_project::export_encrypted_prisma_archive`, Decode BI empaqueta el directorio del proyecto (excluyendo carpetas transitorias `journal/` y `staging/`) en un flujo ZIP y lo envuelve en un `EncryptedDocumentContainer` autenticado:

- **Cifrado:** Cifrado autenticado **AES-256-GCM** (`aes-gcm`) por bloques.
- **Tamano de bloque (chunk):** Tamano por defecto en texto plano `DEFAULT_CHUNK_SIZE = 64 KiB` (`65,536` bytes), limite superior estricto `MAX_CHUNK_SIZE = 4 MiB` y limite de flujo `MAX_CHUNKS_PER_STREAM = 1,000,000,000` para impedir desbordamiento de nonces.
- **Nonces sin colision:** Cada sellado genera una clave de cifrado de datos (`DEK`) aleatoria de 32 bytes (almacenada en `zeroize::Zeroizing`) y un `base_nonce` aleatorio de 12 bytes. Cada bloque `i` deriva deterministicamente un nonce unico a partir de `base_nonce` e `i`.
- **Vinculacion mediante AAD canonico:** Cada bloque utiliza Datos Autenticados Asociados (AAD) canonicos ligados a `(format_version, document_id, manifest_sha256, chunk_index, is_final)`. Reordenar, truncar o trasplantar bloques entre documentos falla inmediatamente la autenticacion AEAD.
- **Permisos de archivo:** Los contenedores cifrados y los archivos temporales durante el descifrado se crean atomicamente con permisos POSIX `0600` en Unix.

---

## 2. Contrasenas y Derivacion de Claves (`DOC-02`)

Las contrasenas nunca cifran los bloques directamente; en su lugar derivan una Clave de Cifrado de Clave (`KEK`) que envuelve la `DEK` del documento:

- **KDF:** **Argon2id** (`argon2` crate) con una sal aleatoria de 16 bytes por documento.
- **Perfil de produccion (`Argon2Profile::standard()`):**
  - Coste de memoria: `65,536 KiB` (**64 MiB**)
  - Coste de tiempo (iteraciones): `3` pasadas
  - Paralelismo: `1` carril
- **Rotacion de contrasena sin recifrado:** Cambiar la contrasena de un contenedor (`rotate_encrypted_prisma_password` / pestana **Rotar contrasena**) desenvuelve la `DEK` con la `KEK` anterior y la vuelve a envolver con la nueva `KEK` Argon2id sin descifrar ni recifrar los bloques de datos.

---

## 3. Integracion con Keychain del SO e Higiene de Credenciales (`DOC-02`, `P5-WP03`)

Las credenciales de origenes de datos (contrasenas de bases de datos, tokens API) y las claves opcionales de contenedores se mantienen estrictamente fuera de los archivos del proyecto:

- **Invariante `credentials_embedded = false`:** `SecureManifest::canonical_bytes` con `require_share_safe = true` rechaza cualquier manifiesto que intente declarar `credentials_embedded = true`.
- **Keychain del SO (`OsKeychainStore` y `PrismaKeychain`):** En macOS, `Security.framework` almacena secretos bajo `KEYCHAIN_SERVICE` (y `com.inricate.prisma.document` en la shell macOS) indexados por identificadores opacos de cuenta/referencia.
- **Envoltura de DEK en Keychain:** `wrap_encrypted_prisma_for_keychain` permite re-envolver la `DEK` de un contenedor `.prisma` cifrado para desbloqueo local mediante Keychain sin incrustar la contrasena en el archivo.
- **Revocacion verificada (`CredentialVault::revoke`):** Eliminar una credencial vuelve a consultar el Keychain para confirmar su ausencia; si la entrada persiste, la revocacion falla de forma cerrada con `CredentialError::RevokeFailed`.

---

## 4. Firmas Criptograficas Ed25519 (`DOC-03`)

Decode BI soporta firmas **Ed25519** (`ed25519-dalek`) independientes y multifirmante sobre los bytes canonicos de `SecureManifest` (`sign_encrypted_prisma_container`, `verify_encrypted_prisma_signatures`):

- **Cabecera multifirmante:** Hasta `MAX_SIGNERS = 64` firmantes independientes (`signer_id`, `display_label`, `role`, `pubkey_hex`, `signed_at`, `signature_hex`). La verificacion (`SignatureReport`) informa la validez individual por firmante y falla si alguna firma o entrada del manifiesto fue alterada.
- **Firmas por revision CAS (`VER-04`):** Las revisiones CAS individuales tambien pueden firmarse en `history/signatures.json` mediante `sign_cas_revision` y verificarse con `verify_cas_revision_signatures`.

> **Distincion Juridica Obligatoria (`SignatureLegalStatus`):** Toda firma lleva explicitamente el tipo `SignatureLegalStatus::CryptographicOnlyNotLegallyQualified`. Estas firmas Ed25519 verifican **integridad tecnica de bytes y posesion de la clave de firma**; **NO** son firmas electronicas cualificadas con validez juridica automatica (como eIDAS QES / prestador cualificado) y no conllevan certificacion legal externa.

---

## 5. Verificacion de Integridad y Endurecimiento de Contenedores

### Integridad del Manifiesto (`SHA-256`)

- **Contenedores cifrados (`SecureManifest`):** Registra `format_version`, `document_id`, `app_id`, `schema_version`, `created_at`, `self_contained`, `credentials_embedded = false` y entradas ordenadas `ManifestEntryDigest` (`path`, `size_bytes`, `sha256_hex`) hasta `MAX_MANIFEST_ENTRIES = 50,000` y `MAX_MANIFEST_JSON_BYTES = 16 MiB`.
- **Directorios transaccionales v4 (`ProjectManifestV4`):** `manifest.json` registra `generation`, `engine_commit` opcional y un mapa `checksums` (`ruta_relativa -> sha256_hex`) verificado al abrir.

### Protecciones frente a Archivos Hostiles (`bi-project::container` e `inricate-security::archive`)

Antes de extraer cualquier byte de archivos `.prisma` o `.prismat`, una pasada previa sobre el directorio central aplica:

| Guardia | Limite / Regla |
|---|---|
| Path traversal y rutas absolutas | Rechaza `..`, `/` inicial, `\` inicial y componentes no normales |
| Enlaces simbolicos | Rechaza cualquier symlink en directorios de proyecto o archivos |
| Tamano total descomprimido | `MAX_ARCHIVE_BYTES = 8 GiB` |
| Tamano maximo por entrada | `MAX_ENTRY_BYTES = 2 GiB` |
| Ratio de compresion (bomba ZIP) | `MAX_COMPRESSION_RATIO = 100.0` |

---

## 6. Exportaciones Restringidas (RLS/OLS) y Logs de Auditoria (`DOC-05`)

`bi_project::export_policy` aplica `ExportSecurityPolicy` en exportaciones tabulares (`filter_and_redact_table_export`) y exportaciones PBIP/TMDL (`export_pbip_restricted`):

- **Seguridad a Nivel de Objeto (OLS):** `hidden_tables` bloquea tablas completas (denegando la exportacion directa u omitiendolas de metadatos PBIP/TMDL restringidos); `hidden_columns` elimina columnas restringidas de cabeceras, filas y archivos `.tmdl`.
- **Seguridad a Nivel de Fila (RLS):** `row_filters` filtra las filas exportadas para emitir unicamente aquellas que cumplen las reglas `(column_name, allowed_value)` del rol `role_name`.
- **Uso en CLI:**
  ```bash
  prisma-cli export-pbip ./sales_demo --out ./restricted_pbip \
    --policy ./policy.json \
    --audit-log ./sales_demo/journal/export_audit.jsonl
  ```
- **Registro de auditoria (`ExportAuditEntry`):** Cada intento permitido o denegado anade una linea JSON al registro de auditoria con `timestamp`, `role_name`, `target`, `format`, `allowed`, `rows_exported` y `redacted_columns`.

---

## 7. Recuperacion, Modelo de Amenazas y Limitaciones Locales

### Recuperacion

- **Recuperacion ante cierres inesperados:** Gestionada mediante `staging/gen-<N>` y `journal/backup-<counter>.json` (consulte [Versionado e Historial](../versioning/)).
- **Perdida de contrasena de cifrado:** Dado que Decode BI usa Argon2id + AES-256-GCM local **sin custodia en la nube ni llaves maestras**, si olvida la contrasena de un contenedor y no existe copia en su Keychain del SO, **el contenedor cifrado no puede recuperarse**.

### Modelo de Amenazas y Limitaciones Explicitas

| Protegido Frente a | NO Protegido Frente a (Limitaciones Locales) |
|---|---|
| Lectura o manipulacion offline de archivos `.prisma` en reposo | Malware, acceso root/administrador o inspeccion de memoria en un equipo desbloqueado |
| Filtracion de credenciales dentro de `.prisma`, `.prismat`, `.obid` o logs | Sesion comprometida del Keychain del SO mientras el usuario esta autenticado |
| Reordenamiento, truncamiento de bloques, bombas ZIP o path traversal | Ataques de fuerza bruta offline contra contrasenas debiles elegidas por el usuario |
| Columnas/filas no autorizadas en exportaciones restringidas `DOC-05` | RLS interactivo en consultas dentro de sesiones locales no selladas (Post-V1 `MOD-04`) |
| Alteracion de manifiestos firmados (`Ed25519`) | Validez juridica de no repudio / eIDAS QES (`CryptographicOnlyNotLegallyQualified`) |
