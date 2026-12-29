---
title: Manual de Usuario de Decode BI
description: Guía de usuario de Decode BI en macOS y Windows (Microsoft Store próximamente) — qué es la app, para quién sirve, por dónde empezar, requisitos, disponibilidad, diferencias entre plataformas e índice de tareas frecuentes.
sidebar:
  label: Manual de usuario
  order: 1
---

**Decode BI** es la aplicación de inteligencia de negocio local-first de Inricate para macOS y Windows. Importas datos desde archivos o bases de datos, los preparas con DataPrep y DTL, relacionas tablas en un modelo semántico, escribes medidas DAX, construyes páginas interactivas y exportas el resultado — todo en tu dispositivo, sin cuenta, sin servicios en la nube y sin telemetría.

> **Disponibilidad:** Decode BI **próximamente en Mac App Store y Microsoft Store a USD 19.99**, pago único, sin suscripción, sin compras integradas y sin prueba. Mientras cada publicación en tienda no esté disponible no hay enlace de descarga; los pasos de instalación de [Primeros pasos](getting-started/) y [Plataformas e instalación en Windows](platforms/) aplican en cuanto cada versión esté disponible. Consulta [Licenciamiento](licensing/) para más detalles.

## Para quién es

- Analistas, controladores y consultores que quieren informes de escritorio al estilo Power BI sin enviar datos a una cuenta en la nube.
- Equipos pequeños que trabajan con CSV, Excel, Parquet, SQLite o bases SQL locales y necesitan un camino repetible desde la tabla bruta hasta el informe.
- Cualquier persona que necesite un informe imprimible, compartible en PDF o PNG, o entregable en archivos Excel, PowerPoint o TMDL/PBIP.

## Requisitos de un vistazo

| Elemento | Detalle |
|---|---|
| Sistema operativo | macOS 14.0 (Sonoma) o posterior en Apple Silicon (arm64); Windows 10 versión 2004 (compilación 19041) o posterior / Windows 11 x64 (Microsoft Store, próximamente) |
| Equipo | Cualquier Mac compatible con macOS 14.0 (Sonoma) o posterior; en Windows, un PC x64 |
| Cuenta | No se necesita cuenta para la app; solo una cuenta de Apple para comprarla en Mac App Store, o una cuenta de Microsoft para comprarla en Microsoft Store |
| Red | No es necesaria. Solo se usa para los orígenes que configures (HTTP/API, PostgreSQL, MySQL, SQL Server) o si activas tu propio proveedor de IA en Ajustes |
| Idiomas | Interfaz en inglés y español; formatos de número y fecha para Sistema, Inglés (Estados Unidos), Inglés (Reino Unido) y Español (España) |
| Almacenamiento | Los proyectos son carpetas en tu dispositivo; guárdalos en una ubicación que respaldes |

## Empieza aquí

| Si quieres… | Lee |
|---|---|
| Instalar la app y crear tu primer informe paso a paso | [Primeros pasos](getting-started/) |
| Comparar plataformas e instalar en Windows cuando esté disponible | [Plataformas e instalación en Windows](platforms/) |
| Seguir un ejercicio guiado más largo | [Tutoriales](../tutorials/) |
| Crear, abrir, guardar y recuperar proyectos | [Proyectos y archivos](projects/) |
| Importar CSV, Excel, Parquet, SQLite o bases de datos | [Importar datos y conectores](connectors/) |
| Limpiar, filtrar, combinar y remodelar tablas | [Preparar datos con DataPrep y DTL](etl-editor/) |
| Relacionar tablas y escribir medidas DAX | [Modelo semántico y medidas DAX](semantic-modeling/) |
| Elegir y dar formato al visual adecuado | [Visualizaciones](visualizations/) |
| Filtrar, segmentar y resaltar de forma cruzada | [Filtros e interacciones](filtering-interactions/) |
| Exportar o imprimir una página | [Exportar e imprimir](exporting/) |
| Intercambiar archivos TMDL, PBIP, OBID, Excel o CSV | [Interoperabilidad y formatos](interoperability/) |
| Cambiar tema, idioma, guardado automático o el proveedor de IA | [Ajustes](settings/) |
| Proteger datos, credenciales y exportaciones | [Seguridad y privacidad](security/) |
| Gestionar roles, RLS, DLP, alertas, pronóstico o auditoría | [Gobernanza para usuarios](governance/) |
| Deshacer, restaurar una instantánea o crear una rama | [Versiones e historial](versioning/) |
| Conocer los atajos de teclado | [Atajos de teclado](shortcuts/) |
| Resolver un mensaje de error | [Solución de problemas](troubleshooting/) |
| Contactar con soporte o leer las preguntas frecuentes | [Soporte y preguntas frecuentes](support/) |
| Entender la compra, las actualizaciones y la licencia | [Licenciamiento](licensing/) |

## Cómo está organizado este manual

- Cada página empieza por para qué sirve la función y cuándo usarla, y después da pasos numerados con las etiquetas exactas que ves en la app.
- Las capturas usan un proyecto de ejemplo sintético de macOS; tus datos y nombres de proyecto serán distintos. La compilación de Windows llegará próximamente a Microsoft Store; consulta [Plataformas e instalación en Windows](platforms/) para requisitos, atajos y diferencias entre plataformas.
- La mayoría de rutas de menú y atajos de este manual describen la app de macOS. En Windows el shell de escritorio usa atajos con `Ctrl`, el Administrador de credenciales de Windows y empaquetado MSIX; consulta [Plataformas e instalación en Windows](platforms/). La app se llama **Decode BI** en todo el texto. Puedes ver “Prisma” en la referencia técnica para nombres internos de motores o formatos de archivo (por ejemplo, el formato de proyecto `.prisma`), nunca como nombre de la app.
- La referencia vive fuera de este manual: [funciones DAX de Ravel](../ravel/functions/), [funciones ETL](../etl/functions/), [operaciones de transformación](../etl/operations/) y [documentación para desarrolladores](../developers/).

## Un flujo típico

1. **Crear un proyecto** — [Proyectos y archivos](projects/).
2. **Importar datos** — [Importar datos y conectores](connectors/).
3. **Prepararlos** — [Preparar datos con DataPrep y DTL](etl-editor/) si las tablas brutas necesitan limpieza o combinación.
4. **Modelarlos** — añade relaciones, una tabla de fechas y medidas en [Modelo semántico y medidas DAX](semantic-modeling/).
5. **Construir páginas** — visuales en [Visualizaciones](visualizations/); filtros e interacciones en [Filtros e interacciones](filtering-interactions/).
6. **Compartirlo** — [Exportar e imprimir](exporting/) o [Interoperabilidad y formatos](interoperability/).
