---
title: Primeros pasos
description: Instala Decode BI desde Mac App Store o Microsoft Store cuando esté disponible (macOS y Windows), crea un proyecto, importa un CSV, escribe tu primera medida, construye un visual, guarda y exporta — paso a paso.
sidebar:
  label: Primeros pasos
  order: 2
---

Esta guía te lleva desde el primer inicio hasta una página exportada en unos minutos. No necesitas terminal, cuenta ni conexión a Internet para trabajar en local.

> **Aún no publicada:** Decode BI está próximamente en Mac App Store y Microsoft Store a USD 19.99 (pago único). Los pasos de instalación de abajo aplican cuando cada publicación en tienda esté disponible. Hasta entonces no hay enlace de descarga, DMG, ZIP ni MSIX. Los detalles de plataforma están en [Plataformas e instalación en Windows](../platforms/).

Los pasos numerados, las etiquetas de menú y las capturas de esta guía describen la app de macOS. El shell de escritorio de Windows comparte el formato de proyecto y el flujo principal, pero usa `Ctrl` en lugar de `Cmd` para sus atajos verificados (por ejemplo `Ctrl+N`, `Ctrl+O`, `Ctrl+S`, `Ctrl+1` a `Ctrl+5`) y algunas etiquetas cambian; consulta [Plataformas e instalación en Windows](../platforms/) para la lista verificada de atajos y diferencias de Windows.

## 1. Qué necesitas

| Requisito | Notas |
|---|---|
| Mac con macOS 14.0 (Sonoma) o posterior, Apple Silicon (arm64) | Canal Mac App Store; app nativa de macOS |
| Windows 10 versión 2004 (compilación 19041) o posterior / Windows 11 x64 | Canal Microsoft Store (próximamente); paquete de escritorio MSIX |
| Mac App Store o Microsoft Store | Para la compra, la instalación y las actualizaciones cuando estén publicadas |
| Datos para analizar | Un archivo CSV basta para esta guía; también se admiten Excel, Parquet, JSON, SQLite y bases de datos |
| Sin cuenta | Decode BI no tiene inicio de sesión, almacenamiento en la nube ni telemetría |

## 2. Instalar desde tu tienda (próximamente)

### macOS: instalar desde Mac App Store

Cuando Decode BI esté disponible en Mac App Store:

1. Abre **App Store** en tu Mac.
2. Busca **Decode BI** y abre su ficha.
3. Comprueba el precio: **USD 19.99**, pago único. No hay compras integradas, ni suscripción, ni prueba.
4. Haz clic en el botón del precio y confirma con tu cuenta de Apple.
5. Haz clic en **Abrir** cuando termine la instalación, o inicia **Decode BI** más tarde desde **Aplicaciones** o Launchpad.

Las actualizaciones se entregan a través de Mac App Store, en **App Store > Actualizaciones** o automáticamente según tus ajustes de App Store. Consulta [Licenciamiento](../licensing/) para la compra y el recibo.

### Windows: instalar desde Microsoft Store (próximamente)

Cuando Decode BI esté disponible en Microsoft Store:

1. En un PC con Windows 10 versión 2004 (compilación 19041) o posterior, o Windows 11 x64, abre **Microsoft Store**.
2. Busca **Decode BI** y abre su ficha (usa el enlace oficial que aparecerá en el sitio web cuando la app esté publicada).
3. Comprueba el precio: **USD 19.99**, pago único. No hay compras integradas, ni suscripción, ni prueba.
4. Confirma con tu cuenta de Microsoft y haz clic en **Instalar** (u **Obtener**).
5. Abre **Decode BI** desde **Inicio** cuando termine la instalación.

Las actualizaciones se entregan a través de Microsoft Store; la compilación de tienda no incluye actualizador propio ni controladores ODBC. Las credenciales de origen se guardan en el Administrador de credenciales de Windows y la configuración local vive en `%APPDATA%\DecodeBI`. Consulta [Plataformas e instalación en Windows](../platforms/) y [Licenciamiento](../licensing/) para más detalles.

## 3. Crear un proyecto

Un proyecto es una carpeta en tu Mac que contiene el informe, el modelo, las consultas y los datos en caché.

1. En el primer inicio se abre la ventana de bienvenida. Haz clic en **Proyecto nuevo…** (también puedes usar **Archivo > Nuevo proyecto…** o `Cmd+N`).
2. En el panel de guardado, elige la carpeta y escribe un nombre para el proyecto.
3. Haz clic en **Crear**. Decode BI crea la carpeta del proyecto y abre un informe vacío con **Página 1**.

Tus proyectos recientes aparecen en la ventana de bienvenida en **Proyectos recientes**. Para abrir uno más tarde, haz clic en la lista, usa **Archivo > Abrir…** (`Cmd+O`) o **Archivo > Abrir reciente**.

![Ventana de bienvenida de Decode BI con Proyecto nuevo, Abrir proyecto, Importar datos y la lista de Proyectos recientes](/docs/bi/images/docs/launcher-es.webp)

## 4. Importar un archivo CSV

1. Con el proyecto abierto, elige **Archivo > Importar datos…** (`Shift+Cmd+I`) o haz clic en **Obtener datos** en la cinta. Se abre la galería **Obtener datos**.
2. En **Archivos**, elige **CSV / TSV**. Para configurar la importación directamente sin el flujo guiado, elige **Usar importación rápida**.
3. Haz clic en **Elegir…** y selecciona tu archivo CSV.
4. Revisa las opciones: **Delimitador**, **Codificación** y **La primera fila tiene cabeceras**. Escribe el **Nombre de la tabla**, por ejemplo `Ventas`.
5. Haz clic en **Previsualizar** para revisar las columnas inferidas y las primeras filas, y después en **Importar**.
6. Espera a que termine la importación. La tabla aparece en la barra lateral y en la vista **Datos**; la barra de estado muestra el recuento de tablas actualizado.

![Diálogo Importar datos con el tipo de origen, la ruta del archivo, la vista previa y el nombre de la tabla](/docs/bi/images/docs/import-data-es.webp)

Repite la importación para cada tabla que necesites. Si una tabla no es lo bastante tabular o necesita limpieza, usa [Preparar datos con DataPrep y DTL](../etl-editor/). Para todos los tipos de origen y sus límites, consulta [Importar datos y conectores](../connectors/).

## 5. Revisar los datos y crear la primera medida

1. Cambia a la vista **Datos** desde la barra lateral izquierda (`Cmd+2`) para explorar las filas importadas y los tipos de columna.
2. Cambia a la vista **Informe** o **Modelo** (`Cmd+1` o `Cmd+3`). En la barra lateral, haz clic derecho en **Medidas** y elige **Nueva medida…** (también puedes usar **Nueva medida** en la cinta).
3. En la hoja **Nueva medida**, escribe un **Nombre**, por ejemplo `Ventas totales`.
4. En **Fórmula**, escribe una expresión DAX como:

   ```dax
   SUM(Ventas[Importe])
   ```

   Sustituye `Ventas` e `Importe` por los nombres de tu tabla y de tu columna numérica.
5. Opcionalmente elige una plantilla de **Medida rápida** (por ejemplo **Suma de una columna** o **Recuento de filas**) para generar una fórmula inicial editable.
6. Haz clic en **Validar** para comprobar la fórmula contra el modelo y después en **Guardar**.

La medida ya aparece en **Medidas** en la barra lateral. Consulta [Modelo semántico y medidas DAX](../semantic-modeling/) para relaciones, tablas de fechas y más ejemplos.

## 6. Construir tu primer visual

1. Abre la vista **Informe** (`Cmd+1`).
2. Haz clic en **Añadir visual** en la barra de herramientas o elige **Añadir > Añadir visual** (`Option+Cmd+N`). Se abre la hoja **Añadir visual**.
3. Elige una categoría a la izquierda (por ejemplo **KPI y tablas** o **Comparación**) y selecciona un visual como **Tarjeta** o **Gráfico de columnas agrupadas**.
4. En **Campos**, elige la columna para **Categoría** (por ejemplo `Productos[Categoría]` o `Ventas[Región]`) y la medida para **Valores** (por ejemplo `Ventas totales`). Algunos visuales aceptan una columna de **Leyenda** o una segunda medida.
5. Haz clic en **Colocar visual**. El visual aparece en la página.
6. Arrastra el visual para moverlo y arrastra sus bordes para redimensionarlo. Selecciónalo para editar su título y formato en el panel **Visualizaciones** de la derecha, en **Formato**.

![Panel Visualizaciones con la pestaña Compilar objeto visual y los campos Eje X / Categoría, Eje Y / Valores y Leyenda / Serie](/docs/bi/images/docs/visuals-es.webp)

La ventana principal reúne estas piezas: la barra de vistas a la izquierda, la barra lateral con tablas y páginas, el lienzo central y los paneles **Filtros**, **Visualizaciones** y **Datos** a la derecha.

![Ventana principal de Decode BI con la barra de vistas, la barra lateral, el lienzo del informe y el panel Visualizaciones](/docs/bi/images/docs/workspace-es.webp)

Para añadir una segunda página, elige **Archivo > Nueva página…** (`Shift+Cmd+N`) o usa la tira de páginas en la parte inferior del lienzo. Para hacer las páginas interactivas, consulta [Filtros e interacciones](../filtering-interactions/).

## 7. Guardar y exportar

1. Decode BI guarda automáticamente un par de segundos después de que dejas de editar (puedes cambiarlo o desactivarlo en [Ajustes](../settings/)). Pulsa `Cmd+S` en cualquier momento para guardar de inmediato.
2. Para exportar la página actual, elige **Archivo > Exportar página como PDF…** (`Option+Cmd+E`), **Exportar página como PDF vectorial…** (`Option+Shift+Cmd+E`) o **Exportar página como PNG…** (`Shift+Cmd+E`).
3. Elige un destino en el panel de guardado y haz clic en **Exportar**. PNG y el PDF raster permiten elegir la **Resolución** (1x, 2x o 3x); PNG también ofrece **Fondo transparente**.
4. Para un libro o una presentación compartible, usa **Archivo > Exportar libro (XLSX)…** o **Archivo > Exportar presentación (PPTX)…**.

![Menú Archivo de Decode BI con las opciones de exportación de página, libro, presentación, CSV e impresión](/docs/bi/images/docs/export-es.webp)

Consulta [Exportar e imprimir](../exporting/) para todos los formatos y sus límites.

## 8. Probar plantillas y demos

- **Nuevo proyecto…** y **Datos > Galería de Plantillas...** ofrecen plantillas de negocio para empezar un proyecto con una estructura lista.
- La ventana de bienvenida lista **Plantillas comerciales** cuando están disponibles en tu instalación.
- La sección [Tutoriales](../../tutorials/) incluye ejercicios guiados y conjuntos de datos de ejemplo.

## Mensajes frecuentes del primer inicio

| Mensaje | Qué significa | Qué hacer |
|---|---|---|
| “Elige un archivo primero.” | Hiciste clic en Previsualizar o Importar sin seleccionar un archivo | Haz clic en **Elegir…** y elige el archivo |
| “Escribe el nombre de la tabla con el que se importa el archivo.” | El campo de nombre de tabla está vacío | Escribe un nombre de tabla como `Ventas` |
| “Introduce primero una cadena de conexión.” | Se eligió una base de datos sin cadena de conexión | Escribe la cadena de conexión sin contraseña incrustada |
| “Marca una tabla de fechas para usar inteligencia temporal.” | Una medida rápida de inteligencia temporal necesita una tabla de fechas | Marca tu tabla de fechas como se explica en [Modelo semántico y medidas DAX](../semantic-modeling/) |
| “Ya existe una medida llamada ….” | Los nombres de medidas son únicos, sin distinguir mayúsculas ni acentos | Elige otro nombre |

Encontrarás más soluciones en [Solución de problemas](../troubleshooting/).

## Siguientes pasos

- [Plataformas e instalación en Windows](../platforms/) — requisitos, instalación, atajos y diferencias de macOS y Windows.
- [Proyectos y archivos](../projects/) — guardado automático, proyectos recientes y recuperación.
- [Importar datos y conectores](../connectors/) — todos los tipos de origen y límites.
- [Preparar datos con DataPrep y DTL](../etl-editor/) — limpia y combina tablas.
- [Modelo semántico y medidas DAX](../semantic-modeling/) — relaciones y DAX.
- [Visualizaciones](../visualizations/) — elige el visual adecuado.
- [Exportar e imprimir](../exporting/) — comparte tu informe.
