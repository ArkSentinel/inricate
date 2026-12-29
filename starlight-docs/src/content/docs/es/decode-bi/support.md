---
title: Soporte y preguntas frecuentes
description: Obtén ayuda con Decode BI — paquete de soporte, contacto, preguntas frecuentes sobre la instalación desde Mac App Store o Microsoft Store, credenciales por plataforma, abrir y guardar proyectos, exportaciones, privacidad y actualizaciones.
sidebar:
  label: Soporte y preguntas frecuentes
  order: 17
---

## Obtener ayuda

| Necesidad | Dónde acudir |
|---|---|
| Soluciones paso a paso para un error | [Solución de problemas](../troubleshooting/) |
| Primeros pasos con la app | [Primeros pasos](../getting-started/) |
| Requisitos de plataforma, instalación en Windows y atajos | [Plataformas e instalación en Windows](../platforms/) |
| Referencia integrada | En macOS: **Ayuda > Ayuda y docs** abre el centro de ayuda local; **Ayuda > Atajos de teclado…** lista los atajos; **Visualización > Paleta de comandos…** (`Cmd+K`) encuentra cualquier comando. En Windows usa el menú de la app o la paleta de comandos (`Ctrl+K`) |
| Contactar con el equipo | Escribe a [inricate@gmail.com](mailto:inricate@gmail.com) |
| Informar de un error con diagnóstico | **Ayuda > Crear paquete de soporte…** y adjunta el `.zip` a tu mensaje |

![Ventana principal de Decode BI con el menú Ayuda y el espacio de trabajo desde donde se crea un paquete de soporte](/docs/bi/images/docs/workspace-es.webp)

## Antes de escribir

Incluye:

1. Tu plataforma (macOS o Windows), versión del sistema y modelo del equipo (Mac Apple Silicon o PC Windows 10/11 x64).
2. La versión de Decode BI — consulta **Decode BI > Acerca de Decode BI** en macOS, o la versión mostrada en la app/instalador de Windows.
3. Qué estabas haciendo, qué esperabas y qué ocurrió.
4. El mensaje exacto que aparece en pantalla, si lo hay.
5. El zip del **Paquete de soporte**, creado desde **Ayuda > Crear paquete de soporte…** con un proyecto abierto (macOS). En Windows incluye los mismos datos y cualquier paquete de diagnóstico que ofrezca la app mientras la publicación en Microsoft Store esté pendiente.

Las capturas y rutas de menú anteriores describen la app de macOS; consulta [Plataformas e instalación en Windows](../platforms/) para los detalles de Windows.

### Qué contiene el paquete de soporte

El paquete de soporte es un `.zip` pequeño (como máximo 1 MiB) diseñado para compartirse con seguridad. Incluye:

| Entrada | Contenido |
|---|---|
| `versions.json` | Versión y compilación de la app, versión del esquema del proyecto, versión del motor, versión del sistema y arquitectura (se muestra la de la compilación de macOS) |
| `manifest.json` | Forma estructural redactada del proyecto abierto (sin valores de datos) |
| `log.txt` | Las 200 líneas de registro más recientes, ya redactadas |
| `pilot.json` | Resumen local de tareas y rendimiento |
| `summary.txt` | Recuentos de tablas y filas, orígenes ilegibles y última clase de error |
| `README.txt` | Explicación de lo que se incluye y lo que no |

Nunca incluye valores de celdas, fórmulas DAX, valores de filtros, nombres reales de tablas ni rutas absolutas sin redactar. Revisa cualquier archivo antes de enviarlo si tienes dudas.

## Preguntas frecuentes

### ¿Decode BI está disponible ahora?

Decode BI está próximamente en Mac App Store y Microsoft Store a **USD 19.99**, pago único en cualquiera de las dos tiendas. No hay enlace de descarga público (DMG, ZIP ni MSIX) hasta que se publique cada versión de tienda. La app no ofrece suscripción, compras integradas, prueba ni restauración de licencia dentro de la app.

### ¿Necesito una cuenta o conexión a Internet?

No. Decode BI no tiene cuenta, ni almacenamiento en la nube, ni telemetría. Todo se ejecuta localmente. El acceso a la red solo se usa para los orígenes que configures (Web/API, PostgreSQL, MySQL, SQL Server) o si activas tu propio proveedor de IA en **Ajustes > Proveedor de IA**.

### ¿Cómo se instala cuando esté disponible?

**macOS:** desde Mac App Store en un Mac con macOS 14.0 o posterior y Apple Silicon. Abre App Store, busca Decode BI, cómprala a USD 19.99 y ábrela desde Aplicaciones o Launchpad. Las actualizaciones se instalan desde App Store.

**Windows (próximamente):** desde Microsoft Store en Windows 10 versión 2004 (compilación 19041) o posterior / Windows 11 x64. Abre Microsoft Store, busca Decode BI, cómprala a USD 19.99 e instala el paquete MSIX. Las actualizaciones se instalan desde Microsoft Store.

Consulta [Primeros pasos](../getting-started/), [Plataformas e instalación en Windows](../platforms/) y [Licenciamiento](../licensing/).

### ¿Por qué el sistema pide acceso a archivos o credenciales?

En macOS la app está aislada (sandbox): los archivos solo se leen o escriben donde los eliges en los paneles de apertura y guardado, y las contraseñas de bases de datos y claves API se guardan en tu Llavero de macOS. En Windows la compilación de Microsoft Store es un paquete de escritorio MSIX; las credenciales se guardan en el Administrador de credenciales de Windows. Decode BI no necesita Acceso completo al disco en macOS.

### ¿Dónde se guardan mis proyectos?

Los proyectos son carpetas en tu dispositivo (Mac o PC Windows), en la ubicación que eliges al crearlos o guardarlos. Contienen el informe, el modelo, las consultas, los datos en caché y el historial. Respalda la carpeta para conservar una copia. Los proyectos recientes se guardan solo en local en este dispositivo (contenedor sandbox en macOS; `%APPDATA%\DecodeBI` en Windows).

### ¿Cómo abro un proyecto guardado antes?

Usa **Archivo > Abrir…** (`Cmd+O` en macOS; `Ctrl+O` en el shell de Windows) y elige la carpeta del proyecto, o selecciónalo en **Proyectos recientes** en la ventana de bienvenida. Si un proyecto lo creó una versión más nueva de Decode BI, actualiza la app para abrirlo. Si un archivo de origen externo se movió, el proyecto se abre igualmente con sus datos en caché; actualiza el origen más tarde desde **Datos > Configuración de fuentes…**.

### ¿Puedo exportar a PDF, Excel o PowerPoint?

Sí. **Archivo > Exportar página como PDF…** crea un PDF raster de una página, **Exportar página como PDF vectorial…** mantiene el texto seleccionable, y **Exportar página como PNG…** y **Exportar página como SVG…** producen imágenes. **Exportar libro (XLSX)…** y **Exportar presentación (PPTX)…** exportan el informe completo. Consulta [Exportar e imprimir](../exporting/) para pasos y límites.

### ¿Por qué el texto de mi PDF exportado no es seleccionable?

Porque el PDF raster incrusta cada página como imagen. Elige **Archivo > Exportar página como PDF vectorial…**. Para páginas con caracteres fuera del conjunto admitido, usa PNG o PDF raster.

### ¿Puedo abrir archivos `.pbix` de Power BI?

No. La importación de `.pbix` y de Power Query M no está implementada. Puedes importar **Importar carpeta PBIP…**, **Importar carpeta TMDL…**, **Importar Model BIM (.bim)…**, plantillas `.pbit` (solo modelo), OBID y CSV/Excel/Parquet. Consulta [Interoperabilidad y formatos](../interoperability/).

### ¿Puedo compartir un proyecto con otra persona?

Sí. Comparte la carpeta del proyecto o usa **Archivo > Guardar como…** para una copia. Las carpetas de proyecto no están cifradas por defecto; usa **Archivo > Seguridad y firmas del documento…** para crear un contenedor sellado y protegido con contraseña. Consulta [Seguridad y privacidad](../security/).

### ¿Se envían mis datos a algún sitio?

No, salvo que configures explícitamente un origen de red o actives tu propio proveedor de IA. Cuando el proveedor de IA está activado, solo se envían a tu endpoint el texto de la pregunta (sin literales entrecomillados) y los nombres de campo del esquema, nunca valores de filas. El proveedor de IA está desactivado por defecto.

### ¿Dónde informo de un error o pido una función?

Escribe a [inricate@gmail.com](mailto:inricate@gmail.com) con los datos de la lista [Antes de escribir](#antes-de-escribir). Los informes con paquete de soporte se diagnostican mucho más rápido.

### ¿Hay tutoriales y datos de ejemplo?

Sí. Consulta [Tutoriales](../../tutorials/) y la galería de plantillas (**Datos > Galería de Plantillas...**).

## Limitaciones conocidas en esta versión

- Ni la compilación de Mac App Store ni la prevista para Microsoft Store incluyen controladores ODBC.
- Las capturas específicas de Windows y algunos detalles de la ficha de Store están pendientes de publicación en Microsoft Store; macOS usa App Sandbox y el Llavero, mientras el shell de Windows usa empaquetado MSIX, Administrador de credenciales de Windows y atajos `Ctrl`.
- Linux no está anunciado; los canales de descarga directa están diferidos.
- Los archivos `.pbix` y de Power Query M no se importan.
- La cardinalidad `*:1` (varios a uno) es la única que se ofrece en esta versión; uno a uno y varios a varios no.
- La vista de definición del modelo (TMDL) es de solo lectura.
- El PDF vectorial y algunos recursos exportados tienen límites de cobertura de caracteres para texto no latino.
- Las herramientas de gobernanza son locales al proyecto; no ofrecen un servidor multiusuario.

## Contacto

**Correo:** [inricate@gmail.com](mailto:inricate@gmail.com)

Leemos todos los mensajes. No incluyas contraseñas, claves API ni datos confidenciales de clientes en correos ni en paquetes de soporte.
