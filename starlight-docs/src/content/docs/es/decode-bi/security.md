---
title: Seguridad y privacidad
description: Cómo protege Decode BI tus datos — privacidad local-first, credenciales en el Llavero de macOS o en el Administrador de credenciales de Windows, contenedores de proyecto cifrados y firmados, exportaciones restringidas, registro de auditoría y límites honestos en macOS y Windows.
sidebar:
  label: Seguridad y privacidad
  order: 12
---

Decode BI está diseñado para mantener tus datos en tu dispositivo (Mac o PC Windows). No hay cuenta, ni backend en la nube, ni telemetría, ni rastreo. Esta página explica qué se guarda y dónde, cómo proteger un proyecto con contraseña y firma, y contra qué no protege la app. La mayoría de etiquetas de menú y capturas describen la app de macOS; las diferencias de Windows se indican abajo y en [Plataformas e instalación en Windows](../platforms/).

## Privacidad por diseño

| Pregunta | Respuesta |
|---|---|
| ¿Decode BI recopila datos de uso o telemetría? | No |
| ¿Requiere cuenta o inicio de sesión? | No |
| ¿Sube mis datos? | No. Los datos salen de tu dispositivo solo si configuras un origen de red (HTTP/API, PostgreSQL, MySQL, SQL Server) o activas tu propio proveedor de IA en **Ajustes > Proveedor de IA** |
| ¿Qué envía el proveedor de IA? | Solo cuando está activado: el texto de la pregunta sin respuesta (sin literales entrecomillados) y los nombres de campo del esquema, nunca valores de filas |
| ¿Comprueba actualizaciones por su cuenta? | Las compilaciones de tienda no tienen actualizador ni comprobador de actualizaciones propio; las actualizaciones llegan por Mac App Store o Microsoft Store respectivamente |
| ¿Usa cookies o identificadores de publicidad? | No |
| ¿Dónde están mis proyectos? | En las carpetas que eliges en tu dispositivo |
| ¿Dónde se guardan los ajustes? | Localmente en este dispositivo, separados de los proyectos (contenedor sandbox y `NSUserDefaults` en macOS; `%APPDATA%\DecodeBI` en Windows) |

Cuando usas una base de datos remota o un origen web, la consulta o petición se envía al servidor que configuraste, con las credenciales que guardaste. Esa conexión es entre tu dispositivo y tu servidor.

## Credenciales y almacenes de la plataforma

- Las contraseñas de bases de datos, las claves API y las contraseñas de contenedores guardadas se almacenan en el almacén de credenciales de la plataforma: el **Llavero de macOS** en macOS y el **Administrador de credenciales de Windows** en Windows (servicio `com.inricate.decode-bi`). Nunca se almacenan en `prisma.json`, `transforms.json`, registros ni archivos de conexión exportados.
- Gestiona las credenciales de orígenes en **Datos > Configuración de fuentes…**: **Establecer o reemplazar credencial**, **Quitar credencial**. El estado muestra **Credencial guardada**, **Sin credencial** o **Falta la credencial**.
- Las cadenas de conexión no deben contener contraseñas incrustadas; Decode BI las rechaza para que los secretos no se filtren a los archivos del proyecto.
- Al exportar un archivo de conexión (**Exportar conexión…**), eliges **Exportar con referencia** o **Exportar sin referencia**; un archivo de conexión nunca contiene el secreto.
- Las conexiones a bases de datos remotas requieren TLS.

## Cifrar y firmar un proyecto

Elige **Archivo > Seguridad y firmas del documento…** para abrir la ventana de seguridad con tres pestañas: **Cifrar y sellar**, **Cambiar contraseña** y **Firmas**.

### Sellar un contenedor cifrado

1. Abre el proyecto que quieres proteger y elige **Archivo > Seguridad y firmas del documento…**.
2. En la pestaña **Cifrar y sellar**, escribe una **Contraseña** y **Confirmar contraseña**. Opcionalmente marca **Guardar contraseña en Llavero de macOS** (macOS).
3. Haz clic en **Sellar proyecto cifrado…** y elige dónde guardar el contenedor cifrado.
4. Para reabrirlo más tarde, usa **Archivo > Abrir proyecto cifrado…** e introduce la contraseña (o deja que la proporcione el Llavero).

El contenedor está protegido con cifrado autenticado AES-256-GCM; la clave se deriva de tu contraseña con Argon2id. Guarda la contraseña en un lugar seguro: no hay puerta trasera de recuperación ni custodia en la nube.

### Cambiar la contraseña

En la pestaña **Cambiar contraseña**, escribe la **Contraseña actual** y la **Contraseña nueva**, confirma y haz clic en **Rotar contraseña**. El contenido no se vuelve a cifrar; solo se sustituye la clave que envuelve la clave del documento.

### Firmar y verificar

En la pestaña **Firmas** puedes añadir una firma Ed25519 separada sobre el contenedor sellado:

1. Rellena **ID de firmante**, **Nombre visible**, **Rol** y la **Clave Ed25519 (hex)** (clave privada, que solo se mantiene en memoria durante la operación).
2. Haz clic en **Firmar contenedor**.
3. Para comprobar un contenedor, proporciona la clave pública y haz clic en **Verificar firmas**. El resultado lista cada firmante y si su firma es válida.

Las firmas demuestran que los bytes del archivo no han cambiado desde la firma y que el firmante posee la clave privada. **No** son firmas electrónicas cualificadas legalmente ni tienen certificación legal.

### Contraseña perdida

Si olvidas la contraseña del contenedor y no se guardó en tu almacén de credenciales, **el contenedor cifrado no se puede recuperar**. Conserva una copia sin cifrar de los proyectos importantes si crees que puedes olvidar la contraseña. El formato de cifrado y firma es independiente de la plataforma; las etiquetas del diálogo de macOS y la opción del Llavero mostradas arriba describen la app de macOS, y la paridad de diálogos en Windows está pendiente de la publicación en Microsoft Store.

## Exportaciones restringidas y sensibilidad

- **Etiquetas de sensibilidad** — etiqueta tablas, columnas o recursos como **Público**, **Interno**, **Confidencial** o **Altamente confidencial** en **Propiedades de columnas** o en **Gobernanza > DLP / Sensibilidad**.
- **Confirmación de exportación** — exportar un proyecto que contiene contenido **Confidencial** o superior abre un diálogo **Exportación sensible**. Confirmar con **Exportar de todos modos** registra la confirmación en la auditoría; las copias exportadas dejan de estar controladas por la app.
- **Exportaciones restringidas** — una política de seguridad de exportación puede ocultar tablas y columnas (OLS) y filtrar filas por rol (RLS) al exportar datos tabulares o carpetas TMDL/PBIP restringidas. Las exportaciones restringidas permitidas y denegadas se añaden al registro de auditoría del proyecto.
- **Roles locales y vista previa de RLS** — consulta [Gobernanza para usuarios](../governance/) para roles locales, vista previa de política de tenants y **Ver como rol**.

## Integridad y recuperación

- Los proyectos se guardan de forma transaccional con un manifiesto de sumas SHA-256. Un guardado interrumpido se revierte al estado consistente anterior en la siguiente apertura.
- Se conservan las últimas copias válidas del documento del proyecto y se usan automáticamente si el documento principal no se puede leer.
- Un proyecto guardado por una versión más nueva de Decode BI se rechaza en lugar de abrirse con posible pérdida de datos.
- Las importaciones de archivos validan rutas y rechazan enlaces simbólicos, entradas demasiado grandes y bombas de descompresión.

## Qué no está protegido

| Protegido | No protegido |
|---|---|
| Lectura o manipulación sin conexión de archivos de proyecto sellados | Malware, acceso de administrador/root o administrador local, o inspección de memoria en un dispositivo desbloqueado |
| Filtración de credenciales a archivos de proyecto, plantilla o exportación | Una sesión del almacén de credenciales de la plataforma comprometida o desbloqueada (Llavero de macOS o Administrador de credenciales de Windows) |
| Trozos cifrados reordenados, truncados o falsificados | Contraseñas débiles adivinadas sin conexión por un atacante |
| Cambios o manipulación de un contenedor firmado | No repudio legal o firmas electrónicas cualificadas |
| Columnas o filas no autorizadas en exportaciones restringidas | Seguridad multiusuario en tiempo de consulta dentro de un proyecto sin sellar (los roles locales son una vista previa) |

## Nota técnica (para desarrolladores)

Los contenedores sellados usan AES-256-GCM por trozos con datos autenticados canónicos que vinculan cada trozo al documento, al hash del manifiesto y al índice; las contraseñas derivan una clave de cifrado de claves con Argon2id (64 MiB, 3 pasadas, sal aleatoria de 16 bytes); la clave del documento se envuelve con la clave derivada de la contraseña o con el almacén de credenciales de la plataforma (Llavero de macOS en macOS; Administrador de credenciales de Windows en Windows). Los manifiestos registran resúmenes SHA-256 y firmas Ed25519 opcionales de varios firmantes. Los archivos de proyecto aplican protecciones contra traversal de rutas, enlaces simbólicos, entradas de 8 GiB en total / 2 GiB por entrada y una ratio de compresión de 100:1. Las credenciales viven en el almacén de credenciales de la plataforma y nunca se escriben en archivos de proyecto.

## Siguientes pasos

- [Gobernanza para usuarios](../governance/)
- [Proyectos y archivos](../projects/)
- [Versiones e historial](../versioning/)
- [Ajustes](../settings/)
- [Plataformas e instalación en Windows](../platforms/)
