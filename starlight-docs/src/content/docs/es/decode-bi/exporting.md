---
title: Exportar e imprimir
description: Exporta páginas y datos desde Decode BI — PNG, PDF raster y vectorial, SVG, PDF paginado, impresión, libro Excel, presentación PowerPoint y CSV, con pasos, límites, notas de plataforma y confirmación de contenido sensible.
sidebar:
  label: Exportar e imprimir
  order: 9
---

Las exportaciones escriben una copia de tu informe en un archivo de tu dispositivo (Mac o PC Windows). Decode BI exporta la página actual como imagen o PDF, el informe completo como libro o presentación, y la tabla actual como CSV. Una comprobación de contenido sensible pide confirmación antes de exportar datos etiquetados.

> **Nota de plataforma:** Las capturas y rutas de menú de esta página describen la app de macOS. Los formatos de exportación los produce el motor local compartido. En el shell de escritorio de Windows, usa los comandos de exportación del menú Archivo/backstage o la paleta de comandos, con atajos `Ctrl` cuando estén verificados (por ejemplo `Ctrl+E` para Exportar página actual). Los diálogos de impresión específicos de Windows y las diferencias restantes de menú se documentarán cuando se publique la versión de Microsoft Store. Consulta [Plataformas e instalación en Windows](../platforms/).

![Menú Archivo de Decode BI con las opciones de exportación de página, libro, presentación, CSV e impresión](/docs/bi/images/docs/export-es.webp)

## Formatos de exportación

| Formato | Dónde encontrarlo | Qué obtienes | Notas y límites |
|---|---|---|---|
| **PNG** | **Archivo > Exportar página como PNG…** (`Shift+Cmd+E`) | La página actual como imagen raster | Elige **Resolución** 1x, 2x o 3x (3x por defecto); **Fondo transparente** opcional; máximo 64.000.000 píxeles |
| **PDF** (raster) | **Archivo > Exportar página como PDF…** (`Option+Cmd+E`) | PDF de una página con la página incrustada como imagen | El texto no es seleccionable. Usa PDF vectorial cuando necesites texto seleccionable. Elige 1x, 2x o 3x |
| **PDF vectorial** | **Archivo > Exportar página como PDF vectorial…** (`Option+Shift+Cmd+E`) | PDF de una página con formas vectoriales y texto seleccionable | El texto usa codificación WinAnsi con mapa Unicode; algunos glifos no latinos pueden no representarse como se espera |
| **SVG** | **Archivo > Exportar página como SVG…** (cinta **SVG**) | La página actual como imagen vectorial escalable | Sin resolución fija; apto para flujos web e impresión |
| **Reporte paginado (PDF)** | **Archivo > Exportar Reporte Paginado (PDF)...** | PDF de varias páginas con encabezados repetidos y pies de página | En el diálogo indica **Título:**, **Encabezados (CSV):** y **Filas por página:** (25 por defecto); pulsa **Exportar PDF** |
| **Imprimir** | **Archivo > Imprimir página…** (`Cmd+P`, macOS) | La página enviada a una impresora de macOS o guardada como PDF desde el diálogo de impresión | Usa los ajustes de **Papel**, **Orientación**, **Margen (pt)**, **Encabezado** y **Pie de página** de la página si están definidos; horizontal por defecto |
| **Libro de Excel** | **Archivo > Exportar libro (XLSX)…** | `.xlsx` con una hoja por visual consultable y sus valores numéricos reales | Nombre de archivo predeterminado `Report.xlsx`; los visuales estáticos no se incluyen |
| **Presentación de PowerPoint** | **Archivo > Exportar presentación (PPTX)…** | `.pptx` con una diapositiva por página del informe | Cada diapositiva es una imagen de la página, así que el texto y los gráficos no son editables en PowerPoint. Nombre predeterminado `Report.pptx` |
| **CSV** | **Archivo > Exportar tabla completa como CSV…** (en la vista **Datos**) | La tabla actual como valores separados por comas | También disponible en un visual de matriz con **Exportar CSV...**; usa la exportación a Excel para todos los visuales a la vez |
| **Página web** | **Archivo > Exportar página web (.html)…** | Una página HTML independiente del informe | Salida avanzada; revísala en un navegador antes de compartirla |
| **Paquete de código web** | **Archivo > Exportar paquete de código web…** | Archivos para incrustar o alojar el informe en un sitio web | Salida avanzada; contiene código y recursos |
| **Matriz XLSX / CSV** | Selecciona un visual de matriz; **Exportar XLSX...** / **Exportar CSV...** en Formato | Los valores de esa matriz | Disponible solo para visuales de matriz |
| **Tema** | **Visualización > Tema del informe > Exportar tema…** | JSON de tema compatible con Power BI | Los tokens nativos no incluidos se omiten; un aviso los lista |
| **Formatos para otras herramientas** | **Archivo > Exportar formato** | Carpeta TMDL, `model.bim`, PBIP + PBIR, plantilla PBIT, OBID, plantilla `.prismat` | Consulta [Interoperabilidad y formatos](../interoperability/) |

## Exportar la página actual

1. Abre la vista **Informe** (`Cmd+1`) y selecciona la página que quieres exportar.
2. Elige el comando de exportación en el menú **Archivo**, o pulsa su atajo:
   - **Exportar página como PNG…** (`Shift+Cmd+E`)
   - **Exportar página como PDF…** (`Option+Cmd+E`)
   - **Exportar página como PDF vectorial…** (`Option+Shift+Cmd+E`)
   - **Exportar página como SVG…**
3. En el panel de guardado, elige la carpeta y el nombre del archivo.
   - Para PNG y PDF raster, elige la **Resolución** (1x, 2x o 3x).
   - Para PNG, marca **Fondo transparente** si necesitas un lienzo transparente.
4. Haz clic en **Exportar**. Un mensaje de estado confirma **Se exportó nombre** cuando se escribe el archivo. La exportación aparece en el panel **Actividad** mientras se ejecuta.

> En las exportaciones a PDF, lee la nota que aparece en el panel de guardado: el PDF raster incrusta la página como imagen, mientras que el PDF vectorial mantiene el texto seleccionable. Para informes con texto legible y copiable, prefiere PDF vectorial.

## Exportar un informe de varias páginas o una presentación

- **Reporte paginado (PDF):** Elige **Archivo > Exportar Reporte Paginado (PDF)...**, indica **Título:**, **Encabezados (CSV):** y **Filas por página:**, y pulsa **Exportar PDF**. El resultado es un PDF de varias páginas con encabezados repetidos y números de página en el pie.
- **Libro (XLSX):** Elige **Archivo > Exportar libro (XLSX)…** y elige un destino. Cada visual consultable se convierte en una hoja con sus valores numéricos; el nombre predeterminado es `Report.xlsx`.
- **Presentación (PPTX):** Elige **Archivo > Exportar presentación (PPTX)…**. Cada página del informe se convierte en una diapositiva como imagen; el nombre predeterminado es `Report.pptx`. El texto y los gráficos no son editables en PowerPoint.

## Imprimir una página

1. Selecciona la página y elige **Archivo > Imprimir página…** (`Cmd+P`).
2. En macOS, en el diálogo de impresión de macOS, elige la impresora o **Guardar como PDF** y confirma. El comportamiento de impresión en Windows no se documenta hasta que se publique la versión de Microsoft Store.

Los ajustes de impresión de la página están en el panel **Visualizaciones** de la derecha, en **Formato** (sin ningún visual seleccionado): **Lienzo de página**, **Papel**, **Orientación**, **Margen (pt)**, **Encabezado**, **Pie de página** (marcadores como `&Page of &Pages`) y una vista previa de **Lienzo de teléfono** para organizar un diseño móvil sin tocar el diseño de escritorio.

## Exportar datos desde la vista Datos o una matriz

- **Tabla completa como CSV:** Abre la vista **Datos** (`Cmd+2`), selecciona la tabla y elige **Archivo > Exportar tabla completa como CSV…**. La tabla actual se escribe como CSV.
- **Valores de matriz:** Selecciona un visual de matriz, abre **Formato** y usa **Exportar XLSX...** o **Exportar CSV...** para exportar los valores de esa matriz.

## Confirmación de contenido sensible

Si el proyecto tiene objetos etiquetados como **Confidencial** o superior, la exportación pide confirmación en un diálogo **Exportación sensible**. Al pulsar **Exportar de todos modos** se realiza la exportación; la confirmación se registra en la auditoría. Las copias exportadas dejan de estar controladas por Decode BI. Consulta [Seguridad y privacidad](../security/) y [Gobernanza para usuarios](../governance/).

## Resolver problemas de exportación

| Mensaje | Causa | Qué hacer |
|---|---|---|
| “Abre un proyecto antes de exportar una página.” | No hay ningún proyecto abierto | Abre o crea un proyecto |
| “No hay ninguna página que exportar.” | El informe no tiene páginas | Añade una página con **Archivo > Nueva página…** |
| “No hay visuales consultables para exportar.” | La página solo tiene elementos estáticos (texto, formas) | Añade un visual con datos o exporta una imagen de la página |
| “No se puede exportar la página: el visual … no está listo.” | Un visual aún no tiene resultado (consulta fallida o actualización pendiente) | Corrige el visual o actualiza los datos y vuelve a exportar |
| “Elige una ruta de archivo para la exportación.” | La ruta de destino está vacía | Elige una carpeta y un nombre en el panel de guardado |
| El botón Exportar no hace nada o la exportación se rechaza | Se canceló la confirmación de contenido sensible o hay un error de consulta | Confirma el diálogo de contenido sensible o revisa el banner de error |
| El PDF vectorial muestra glifos ausentes | Texto fuera del conjunto de caracteres admitido | Usa PDF raster o PNG para esos caracteres |

## Siguientes pasos

- [Interoperabilidad y formatos](../interoperability/)
- [Filtros e interacciones](../filtering-interactions/)
- [Seguridad y privacidad](../security/)
- [Plataformas e instalación en Windows](../platforms/)
- [Solución de problemas](../troubleshooting/)
