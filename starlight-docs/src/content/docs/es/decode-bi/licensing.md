---
title: Licenciamiento
description: Modelos de licencia Comercial Perpetua, Academica Individual, Institucional y Mac App Store (mas-storekit frente a offline-license), verificacion offline, renovacion, acceso ReadAndExportOnly tras vencimiento y migracion.
sidebar:
  label: Licenciamiento
---

El licenciamiento de Decode BI se implementa en `Libraries/Licensing` (`inricate-licensing`), integrado mediante `crates/bi-project/src/licensing.rs` y `apps/macos/Sources/Prisma/Core/LicensingModel.swift`. El sistema requiere **cero llamadas de red, cero telemetria y cero claves privadas incrustadas**, garantizando al mismo tiempo que el usuario nunca pierda acceso a sus propios proyectos `.prisma` ni a la exportacion de sus datos.

> **Aviso:** Este documento describe la arquitectura tecnica de licenciamiento y las reglas de programa implementadas en `Libraries/Licensing` y `Governance/licensing/LICENSING_PROGRAM_SPEC.md`. No establece precios comerciales ni terminos legales contractuales externos.

---

## 1. Modalidades de Licencia (`LicenseProgramKind`)

| Modalidad | Duracion | Canal de Verificacion | Politica de Asientos (`SeatPolicy`) | Post-Vencimiento / Version |
|---|---|---|---|---|
| **Comercial Perpetua** (`CommercialPerpetual`) | Adquisicion unica, perpetua para el `APP_MAJOR` (`1`) adquirido | Offline `Ed25519` (`offline-license`) | `Individual` (u `OrganizationSite` por volumen) | Sigue operativa indefinidamente en su version mayor cubierta |
| **Academica Individual** (`AcademicIndividual`) | Gratuita, temporal, renovable (`PROPOSED_ACADEMIC_TERM_DAYS = 365` valor por defecto de ingenieria; no es compromiso comercial definitivo) | Offline `Ed25519` con `not_before_unix`, `expires_at_unix` y `eligibility_hash` SHA-256 (sin PII en claro) | `Individual` (uso academico no comercial) | Transicion automatica a `ReadAndExportOnly` |
| **Institucional** (`Institutional`) | Plazo temporal con `expires_at_unix` | Offline `Ed25519` con `organization_id` y `seat_policy` | `TeachingLab { max_seats }`, `Department { max_seats }` u `OrganizationSite { max_seats }` | Transicion automatica a `ReadAndExportOnly` |
| **Mac App Store** (`MacAppStore`) | Regida por recibo de transaccion de App Store | Apple **StoreKit 2** (`mas-storekit`) en shell Swift | App Store / Apple Business o School Manager | Reglas de StoreKit 2 + acceso local de lectura y exportacion |

---

## 2. Canales de Distribucion: `offline-license` frente a `mas-storekit`

`inricate-licensing` aplica una separacion estricta en tiempo de compilacion entre compilaciones directas/empresariales y compilaciones de Mac App Store (`Libraries/Licensing/src/lib.rs`, `Cargo.toml`):

- **Compilaciones Directas y Empresariales (`--features offline-license`, por defecto):**
  - Verifican cargas JSON de licencia localmente mediante **Ed25519** (`ed25519-dalek`) contra claves publicas embebidas (`PublicKeyEntry` / `key_id`).
  - Aceptan `DistributionChannel::DirectOffline` y `DistributionChannel::EnterpriseVolume`.
  - Rechazan cargas de `DistributionChannel::MacAppStore` (`channel_allows_offline_verification` devuelve `false`).
- **Compilaciones Mac App Store (`--features mas-storekit`):**
  - Deshabilitan la verificacion offline Ed25519 en tiempo de compilacion: llamar a `verify_offline_license` devuelve `LicenseError::DisabledInStoreKit`.
  - Delegan la verificacion criptografica de recibos JWS exclusivamente al framework **StoreKit 2** de Apple en la shell nativa Swift (`LicensingModel.swift`).
  - `evaluate_storekit_state` mapea estados de StoreKit 2 (`Verified`, `Restored`, `OfflineCached`, `Unverified`, `Revoked`, `Refunded`) a `StoreKitEntitlementDecision`.

---

## 3. Activacion y Modo Offline

### Verificacion Offline Ed25519 (`ExtendedProductLicense`, v3)

- **Firma canonica determinista:** La firma Ed25519 cubre un mensaje canonico con prefijos de longitud (`canonical_message()`) que vincula `format_version` (`3`), `product_id` (`"prisma"`), `license_id`, `customer_hash` (hash SHA-256, sin PII en claro), `program`, `edition`, `entitlements`, `channel`, `max_major_version`, `issued_at`, `not_before_unix`, `expires_at_unix`, `eligibility_hash`, `organization_id`, `seat_policy`, `clock_skew_tolerance_secs` y `key_id`.
- **Guardia de tamano:** Las entradas que superan `MAX_LICENSE_JSON_BYTES` se rechazan antes de analizar JSON.
- **Tolerancia de desfase de reloj:** Las licencias temporales aplican `DEFAULT_CLOCK_SKEW_TOLERANCE_SECS = 300` (5 minutos) en `not_before_unix` y `expires_at_unix` para evitar rechazos falsos por deriva menor del reloj local.
- **Cero requisito de Internet:** Una vez presente el archivo JSON de licencia firmado en el equipo, la verificacion funciona indefinidamente en entornos aislados o sin conexion.

### Cache Offline de StoreKit 2

En compilaciones `mas-storekit`, las transacciones verificadas previamente pueden evaluarse mediante `StoreKitTransactionState::OfflineCached` (`offline_cached: true`), permitiendo el inicio sin conexion hasta una revocacion o reembolso.

---

## 4. Vencimiento, Renovacion y Modo `ReadAndExportOnly` (`LIC-03`)

Decode BI garantiza de forma invariante el **acceso permanente a los datos propios tras el vencimiento**:

> **Nunca Pierde Acceso a sus Datos:** Cuando expira una licencia temporal academica o institucional —o cuando una licencia perpetua se usa con una version mayor `APP_MAJOR` superior a `max_major_version`—, `evaluate_license_access` transiciona la sesion a `LicenseAccessMode::ReadAndExportOnly`.

En modo `ReadAndExportOnly` (`LicenseAccessEvaluation`):

| Indicador de Capacidad | Valor | Impacto para el Usuario |
|---|---|---|
| `can_open_projects` | `true` (siempre) | Abrir cualquier directorio o archivo `.prisma` existente |
| `can_view` | `true` (siempre) | Visualizar todas las tablas, rejillas de datos, modelos semanticos y paginas de informes |
| `can_export_user_data` | `true` (siempre) | Exportar tablas e informes a CSV, XLSX, PNG, PDF, PDF vectorial, PPTX, OBID, PBIP o TMDL |
| `can_author_commercial` / `can_author_academic` | `false` | Se restringe la autoria comercial o academica hasta renovar o actualizar la licencia |
| `can_renew` | `true` en Academica/Institucional | Indica si el programa admite renovacion |

---

## 5. Migracion de Licencia y Recuperacion de Acceso

### Migracion Sin Friccion (`AcademicIndividual -> CommercialPerpetual`)

Los directorios y contenedores `.prisma` **no incrustan bloqueos de licencia ni marcas de agua academicas**. `validate_license_migration` (`Libraries/Licensing/src/program.rs`) valida transiciones limpias (como de `AcademicIndividual` a `CommercialPerpetual`) sin convertir ni modificar los archivos de proyecto del usuario.

### Recuperacion de Acceso

- **Compilaciones directas / offline:** Vuelva a importar su artefacto JSON de licencia firmado; no requiere comunicacion con ningun servidor de activacion.
- **Compilaciones Mac App Store:** Utilice la restauracion de transacciones de StoreKit 2 (`AppStore.sync()` -> `StoreKitTransactionState::Restored`). Los estados `Revoked` o `Refunded` retiran los permisos de autoria de StoreKit mientras los proyectos locales permanecen legibles en disco.

---

## 6. Derechos de Software y Atribuciones de Terceros

- **Codigo propio:** Propietario (`LicenseRef-Prisma-Commercial` / `LicenseRef-Inricate-Commercial` en `Cargo.toml` y `Standards/licences.md`), con `publish = false`.
- **Dependencias de terceros:** Regidas por la lista blanca SPDX en `Standards/licences.md` (`MIT`, `Apache-2.0`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC`, `Zlib`, `Unicode-3.0`, `OFL-1.1` y `MPL-2.0` sin modificar).
- **Privacidad:** Las licencias almacenan unicamente hashes SHA-256 (`customer_hash`, `eligibility_hash`) y metadatos de capacidad, nunca nombres personales en claro ni documentos de identidad.
