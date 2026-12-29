---
title: Proyectos y archivos
description: Crear, abrir, guardar y recuperar proyectos de Decode BI en macOS y Windows — guardado automático, proyectos recientes, contenido de la carpeta del proyecto, versiones y atajos.
sidebar:
  label: Proyectos y archivos
  order: 3
---

Un **proyecto** en Decode BI es una carpeta en tu Mac o PC Windows. Contiene las páginas del informe, el modelo semántico, las consultas de preparación de datos, los datos en caché de las tablas y los diarios de recuperación. Nada se sube a ningún sitio; el proyecto vive donde lo guardas. Los proyectos usan el mismo formato `.prisma` en ambas plataformas.

## Crear un proyecto

1. En la ventana de bienvenida haz clic en **Proyecto nuevo…**, o elige **Archivo > Nuevo proyecto…** (`Cmd+N`).
2. Elige la carpeta de destino y escribe un nombre de proyecto. El nombre predeterminado es `Proyecto sin título`.
3. Haz clic en **Crear**. Decode BI crea la carpeta del proyecto y abre un informe vacío con una página.

También puedes empezar desde una plantilla: elige **Datos > Galería de Plantillas...**, o selecciona una plantilla comercial en la ventana de bienvenida o en el panel de nuevo proyecto.

> Un proyecto nuevo se crea en una carpeta que tú eliges. Dos proyectos no pueden compartir la misma carpeta; el panel de guardado avisa si ya existe algo en la ruta elegida.

## Abrir y guardar

| Acción | Cómo |
|---|---|
| Abrir un proyecto | **Archivo > Abrir…** (`Cmd+O`), elige la carpeta del proyecto; o haz clic en un proyecto en **Proyectos recientes** en la ventana de bienvenida |
| Abrir un proyecto reciente | **Archivo > Abrir reciente**, o **Archivo > Abrir…** muestra la lista reciente en la ventana de bienvenida |
| Abrir un proyecto cifrado | **Archivo > Abrir proyecto cifrado…**, introduce la contraseña |
| Guardar | **Archivo > Guardar** (`Cmd+S`) |
| Guardar una copia | **Archivo > Guardar como…** (`Shift+Cmd+S`) |
| Cerrar | **Archivo > Cerrar** (`Cmd+W`) |
| Actualizar datos desde los orígenes | **Archivo > Actualizar datos** (`Cmd+R`) |

### Proyectos recientes

La ventana de bienvenida lista hasta diez proyectos recientes en **Proyectos recientes**. Usa **Filtrar recientes** para buscar en la lista, haz clic derecho en un proyecto para **Quitar de recientes**, o usa **Quitar proyectos no encontrados** para eliminar entradas cuya carpeta se movió o se borró. Los proyectos abiertos recientemente también aparecen en **Archivo > Abrir reciente** y se pueden limpiar con **Vaciar menú**. La lista reciente se guarda solo en local en este dispositivo (contenedor sandbox en macOS; `%APPDATA%\DecodeBI` para el shell de escritorio de Windows) y nunca se escribe dentro de un proyecto.

## Qué contiene la carpeta de un proyecto

Normalmente no necesitas editar estos archivos a mano, pero saber qué son ayuda al respaldar o resolver problemas.

| Elemento | Para qué sirve |
|---|---|
| `prisma.json` | El documento del proyecto: tablas, modelo, medidas, páginas y visuales |
| `manifest.json` | Manifiesto transaccional con sumas de verificación para detectar guardados incompletos |
| `transforms.json` | Consultas y pasos de preparación de datos |
| `data/`, `sources/` | Datos en caché de las tablas guardados dentro del proyecto como archivos Parquet |
| `journal/` | Copias de recuperación, actividad y metadatos del historial |
| `history/` | Instantáneas con nombre, ramas y objetos de revisión deduplicados |

> **Consejo:** Respalda la carpeta completa del proyecto con Decode BI cerrado, o cópiala con **Archivo > Guardar como…**. Los datos en caché permiten abrir un proyecto aunque más tarde se mueva un archivo CSV o Excel externo.

## Guardado automático y recuperación

- **Guardado automático:** un proyecto con cambios sin guardar se escribe automáticamente tras un breve periodo de silencio (2 segundos por defecto). Cambia el retardo o desactívalo en **Ajustes > Datos y guardado**.
- **Cambios sin guardar:** si cierras un proyecto con el guardado automático desactivado y cambios pendientes, Decode BI pregunta si quieres guardarlos o descartarlos. La barra de estado muestra **Guardado** o **Cambios sin guardar**.
- **Guardados interrumpidos:** los guardados son transaccionales. Si la app se cierra durante un guardado, al abrir de nuevo se restaura automáticamente el último estado consistente en lugar de dejar un proyecto a medio escribir.
- **Archivo de proyecto dañado:** Decode BI conserva las últimas copias válidas y recurre a ellas cuando el documento principal no se puede leer. Se usa la copia válida más reciente.
- **El proyecto cambió en disco:** si otra app o persona cambia el proyecto mientras está abierto, un diálogo permite **Recargar**, **Guardar una copia**, **Comparar** o **Cancelar**.
- **Proyecto abierto en otra ventana:** una carpeta de proyecto solo puede editarla una ventana a la vez. Cierra la otra ventana antes de volver a abrirla.
- **Formato de proyecto más reciente:** un proyecto guardado con una versión más nueva de Decode BI se rechaza en lugar de abrirse con posible pérdida de datos. Actualiza la app para abrirlo.

Para instantáneas con nombre, ramas, diferencias y restauración no destructiva, consulta [Versiones e historial](../versioning/).

## Datos ocultos y orígenes ausentes

Al volver a abrir un proyecto, Decode BI usa primero los datos en caché del proyecto. Si un archivo de origen externo se movió o se borró, el resto del proyecto sigue abriéndose y la tabla afectada se informa como ilegible. Para resolverlo:

1. Elige **Datos > Configuración de fuentes…**.
2. Revisa la **Ubicación** y el estado de la **Credencial** del origen.
3. Restaura el archivo o actualiza el origen y elige **Archivo > Actualizar datos** (`Cmd+R`).

## Atajos de teclado para archivos

La tabla de abajo usa atajos de macOS. En Windows el shell de escritorio usa `Ctrl` y un conjunto verificado más pequeño — Nuevo `Ctrl+N`, Abrir `Ctrl+O`, Guardar `Ctrl+S`, Guardar como `Ctrl+Shift+S`, Actualizar `Ctrl+R`, Deshacer `Ctrl+Z`, Rehacer `Ctrl+Y` o `Ctrl+Shift+Z` — y algunos comandos exclusivos de macOS como `Cmd+W` Cerrar no tienen atajo en el shell de Windows; usa los menús o botones allí. Consulta [Plataformas e instalación en Windows](../platforms/).

| Comando | Atajo |
|---|---|
| Nuevo proyecto… | `Cmd+N` |
| Abrir… | `Cmd+O` |
| Guardar | `Cmd+S` |
| Guardar como… | `Shift+Cmd+S` |
| Cerrar | `Cmd+W` |
| Importar datos… | `Shift+Cmd+I` |
| Guardar automáticamente | activado por defecto, periodo de silencio de 2 s |
| Búsqueda en proyectos recientes | escribe en **Filtrar recientes** |
| Seleccionar todo | `Cmd+A` |
| Deshacer | `Cmd+Z` |
| Rehacer | `Shift+Cmd+Z` |

La lista completa está en [Atajos de teclado](../shortcuts/).

## Siguientes pasos

- [Importar datos y conectores](../connectors/)
- [Versiones e historial](../versioning/)
- [Ajustes](../settings/)
- [Plataformas e instalación en Windows](../platforms/)
- [Solución de problemas](../troubleshooting/)
