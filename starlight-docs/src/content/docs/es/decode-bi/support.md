---
title: Soporte y preguntas frecuentes
description: Obtén ayuda con Decode BI — paquete de soporte, contacto, preguntas frecuentes sobre la instalación desde Mac App Store, permisos, abrir y guardar proyectos, exportaciones, privacidad y actualizaciones.
sidebar:
  label: Soporte y preguntas frecuentes
  order: 17
---

## Obtener ayuda

| Necesidad | Dónde acudir |
|---|---|
| Soluciones paso a paso para un error | [Solución de problemas](../troubleshooting/) |
| Primeros pasos con la app | [Primeros pasos](../getting-started/) |
| Referencia integrada | **Ayuda > Ayuda y docs** abre el centro de ayuda local; **Ayuda > Atajos de teclado…** lista los atajos; **Visualización > Paleta de comandos…** (`Cmd+K`) encuentra cualquier comando |
| Contactar con el equipo | Escribe a [inricate@gmail.com](mailto:inricate@gmail.com) |
| Informar de un error con diagnóstico | **Ayuda > Crear paquete de soporte…** y adjunta el `.zip` a tu mensaje |

![Ventana principal de Decode BI con el menú Ayuda y el espacio de trabajo desde donde se crea un paquete de soporte](/docs/bi/images/docs/workspace-es.webp)

## Antes de escribir

Incluye:

1. Tu versión de macOS y el modelo de Mac.
2. La versión de Decode BI — consulta **Decode BI > Acerca de Decode BI**.
3. Qué estabas haciendo, qué esperabas y qué ocurrió.
4. El mensaje exacto que aparece en pantalla, si lo hay.
5. El zip del **Paquete de soporte**, creado desde **Ayuda > Crear paquete de soporte…** con un proyecto abierto.

### Qué contiene el paquete de soporte

El paquete de soporte es un `.zip` pequeño (como máximo 1 MiB) diseñado para compartirse con seguridad. Incluye:

| Entrada | Contenido |
|---|---|
| `versions.json` | Versión y compilación de la app, versión del esquema del proyecto, versión del motor, versión de macOS y arquitectura |
| `manifest.json` | Forma estructural redactada del proyecto abierto (sin valores de datos) |
| `log.txt` | Las 200 líneas de registro más recientes, ya redactadas |
| `pilot.json` | Resumen local de tareas y rendimiento |
| `summary.txt` | Recuentos de tablas y filas, orígenes ilegibles y última clase de error |
| `README.txt` | Explicación de lo que se incluye y lo que no |

Nunca incluye valores de celdas, fórmulas DAX, valores de filtros, nombres reales de tablas ni rutas absolutas sin redactar. Revisa cualquier archivo antes de enviarlo si tienes dudas.

## Preguntas frecuentes

### ¿Decode BI está disponible ahora?

Decode BI está próximamente en Mac App Store a **USD 19.99**, pago único. No hay enlace de descarga público hasta que se publique. La app no ofrece suscripción, compras integradas, prueba ni restauración de licencia dentro de la app.

### ¿Necesito una cuenta o conexión a Internet?

No. Decode BI no tiene cuenta, ni almacenamiento en la nube, ni telemetría. Todo se ejecuta localmente. El acceso a la red solo se usa para los orígenes que configures (Web/API, PostgreSQL, MySQL, SQL Server) o si activas tu propio proveedor de IA en **Ajustes > Proveedor de IA**.

### ¿Cómo se instala cuando esté disponible?

Desde Mac App Store en un Mac con macOS 14.0 o posterior. Abre App Store, busca Decode BI, cómprala a USD 19.99 y ábrela desde Aplicaciones o Launchpad. Las actualizaciones se instalan desde App Store. Consulta [Primeros pasos](../getting-started/) y [Licenciamiento](../licensing/).

### ¿Por qué macOS pide acceso a archivos o al Llavero?

La app está aislada (sandbox). Los archivos solo se leen o escriben donde los eliges en los paneles de apertura y guardado. Las contraseñas de bases de datos y las claves API se guardan en tu Llavero de macOS; macOS puede pedir permiso para usar un elemento guardado del Llavero. Decode BI no necesita Acceso completo al disco.

### ¿Dónde se guardan mis proyectos?

Los proyectos son carpetas en tu Mac, en la ubicación que eliges al crearlos o guardarlos. Contienen el informe, el modelo, las consultas, los datos en caché y el historial. Respalda la carpeta para conservar una copia. Los proyectos recientes se guardan solo en este Mac.

### ¿Cómo abro un proyecto guardado antes?

Usa **Archivo > Abrir…** (`Cmd+O`) y elige la carpeta del proyecto, o selecciónalo en **Proyectos recientes** en la ventana de bienvenida. Si un proyecto lo creó una versión más nueva de Decode BI, actualiza la app para abrirlo. Si un archivo de origen externo se movió, el proyecto se abre igualmente con sus datos en caché; actualiza el origen más tarde desde **Datos > Configuración de fuentes…**.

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

- La compilación de Mac App Store no incluye controladores ODBC.
- Los archivos `.pbix` y de Power Query M no se importan.
- La cardinalidad `*:1` (varios a uno) es la única que se ofrece en esta versión; uno a uno y varios a varios no.
- La vista de definición del modelo (TMDL) es de solo lectura.
- El PDF vectorial y algunos recursos exportados tienen límites de cobertura de caracteres para texto no latino.
- Las herramientas de gobernanza son locales al proyecto; no ofrecen un servidor multiusuario.

## Contacto

**Correo:** [inricate@gmail.com](mailto:inricate@gmail.com)

Leemos todos los mensajes. No incluyas contraseñas, claves API ni datos confidenciales de clientes en correos ni en paquetes de soporte.
