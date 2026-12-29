---
title: Interoperabilidad y formatos
description: Formatos de importación y exportación en Decode BI — archivos de proyecto, plantillas, TMDL, model.bim, PBIP/PBIR, PBIT, OBID, CSV, Excel, Parquet, PNG, PDF, SVG, PPTX y HTML — con estado honesto y límites.
sidebar:
  label: Interoperabilidad y formatos
  order: 10
---

Decode BI lee y escribe su propio formato de proyecto y un conjunto de formatos de intercambio para que puedas traer modelos de otras herramientas o entregar tu trabajo a otras aplicaciones. Esta página dice con claridad qué puede hacer cada formato, qué está limitado y cómo ejecutar la importación o exportación desde la app.

> **Estado honesto:** Los archivos de intercambio los produce y valida el propio Decode BI. La compatibilidad con productos de terceros como Power BI Desktop o SQL Server Analysis Services **no está certificada**, salvo para formatos estándar que leen visores habituales (CSV, XLSX, Parquet, PNG, PDF, SVG, PPTX). No se afirma paridad con Power BI.

## Dónde están los comandos

| Propósito | Menú |
|---|---|
| Importar un formato de intercambio | **Archivo > Importar formato**, después elige el formato |
| Exportar un formato de intercambio | **Archivo > Exportar formato**, después elige el formato |
| Exportar una página, libro, presentación, CSV o HTML | Menú **Archivo** (consulta [Exportar e imprimir](../exporting/)) |
| Guardar una copia del modelo como TMDL | **Visualización > Definición del modelo** (`Cmd+5`), después **Guardar TMDL…** |
| Tema del informe | **Visualización > Tema del informe > Importar tema…** / **Exportar tema…** |

Los formatos basados en carpeta (PBIP, TMDL) piden elegir o crear una carpeta; los formatos de archivo usan un panel de guardado.

## Matriz de compatibilidad

| Formato | Importar | Exportar | Estado | Notas y límites |
|---|---|---|---|---|
| **Carpeta de proyecto / archivo `.prisma`** | Sí | Sí | Nativo, sin pérdida | Proyecto completo: informe, modelo, consultas, datos en caché, historial. Los contenedores cifrados se abren con **Archivo > Abrir proyecto cifrado…** |
| **Plantilla `.prismat`** | Sí | Sí | Nativo | Esquema, medidas, relaciones, diseño del informe y consultas **sin filas de datos**; los visuales necesitan datos actualizados tras abrir. Usa **Archivo > Nuevo desde plantilla (.prismat)…** / **Exportar plantilla (.prismat)…** |
| **`.obid` (borrador)** | Sí | Sí | Formato borrador local | Open Business Intelligence Document `0.1.0-draft`. Ida y vuelta completa mediante la instantánea de proyecto incrustada; los archivos OBID independientes reconstruyen tablas, medidas, relaciones, páginas y visuales mapeados. Los tipos de visual desconocidos pasan a ser una tabla con un aviso |
| **Carpeta TMDL** | Sí | Sí | Admitido; solo lectura en la app | Importa `database.tmdl`, modelo y tablas, relaciones y medidas; exporta una carpeta determinista. Los tipos se reducen a double, string, boolean o variant; las extensiones de cardinalidad y filtro cruzado no se exportan. La vista **Definición del modelo** es de solo lectura: edita en la vista Modelo o en la hoja de medida |
| **`model.bim`** | Sí | Sí | Admitido | JSON tabular (nivel de compatibilidad 1604) con tablas, columnas, medidas y relaciones; particiones, roles, perspectivas y grupos de cálculo no se escriben |
| **Carpeta PBIP (+ páginas PBIR)** | Sí | Sí | Parcial | Importa el modelo semántico (subconjunto TMDL) y las páginas; los visuales PBIR importados se mapean a **Tabla** con un tamaño predeterminado, así que los tipos de visual, vínculos y filtros no se conservan al importar. La exportación escribe una carpeta determinista PBIP + PBIR + TMDL |
| **PBIR** | Sí (dentro de PBIP) | Sí | Importación parcial / con pérdida | Se conservan nombres e ID de páginas; los visuales importados pasan a **Tabla** |
| **Plantilla `.pbit`** | Sí | Sí | Importación parcial | La importación lee solo la definición del modelo; el diseño del informe y las consultas Power Query M se ignoran. La exportación escribe una plantilla con modelo y resumen del informe |
| **`.pbix`** | **No** | No | No admitido | Leer o escribir archivos `.pbix` no está implementado. En otra herramienta, guarda el modelo como PBIP/TMDL, `model.bim` o exporta CSV/Parquet e importa esos archivos |
| **Scripts Power Query M** | **No** | No | No admitido | Los scripts M no se traducen automáticamente a consultas de Decode BI. Reconstruye los pasos en [DataPrep](../etl-editor/) o escríbelos en el editor DTL |
| **CSV / TSV** | Sí | Sí (tablas) | Admitido | Opciones de importación: delimitador, codificación, cabeceras. Aplican límites de memoria y filas; las columnas con tipos mezclados se rechazan. Exporta desde la vista Datos con **Exportar tabla completa como CSV…** |
| **Excel (`.xlsx`)** | Sí | Sí | Admitido | La importación requiere un nombre de hoja; las fórmulas sin valor en caché se importan vacías. La exportación escribe una hoja por visual consultable con valores numéricos |
| **Parquet** | Sí | No (exportación de interfaz) | Importación admitida | El mejor formato para archivos grandes; los tipos anidados no admitidos por el modelo se rechazan |
| **JSON / NDJSON** | Sí | No | Importación admitida | Solo registros planos; las estructuras anidadas se rechazan |
| **XML / PDF / Carpeta** | Sí | No | Importación admitida | La extracción tabular depende de la estructura; revisa la vista previa de importación |
| **PNG, PDF raster, PDF vectorial, SVG** | No | Sí | Solo exportación | Imágenes de página; el PDF vectorial mantiene texto seleccionable con límites de cobertura de caracteres |
| **PPTX** | No | Sí | Solo exportación | Una diapositiva por página, cada una como imagen (no editable en PowerPoint) |
| **Página web HTML / paquete de código web** | No | Sí | Solo exportación | Salida avanzada para la web; revísala antes de compartir |

## Importar un modelo o una plantilla

1. Abre o crea un proyecto.
2. Elige **Archivo > Importar formato** y selecciona el formato:
   - **Importar OBID (.obid)…**
   - **Importar carpeta PBIP…**
   - **Importar plantilla PBIT…**
   - **Importar archivo PBIX (solo esquema)…** (aparece en el menú; la compatibilidad con `.pbix` no está implementada en esta versión, así que no cuentes con ella)
   - **Importar carpeta TMDL…**
   - **Importar Model BIM (.bim)…**
3. Selecciona el archivo o la carpeta. Cuando termina la importación, una hoja de informe lista las partes importadas, las extensiones conservadas y los avisos de compatibilidad.
4. Para **plantillas** (`.prismat`), usa **Archivo > Nuevo desde plantilla (.prismat)…** y elige dónde crear el proyecto nuevo. No se incluyen filas de datos; importa o actualiza los orígenes.
5. Revisa el modelo en la vista **Modelo** y los avisos antes de construir visuales.

## Exportar un modelo o una plantilla

1. Abre el proyecto y elige **Archivo > Exportar formato**:
   - **Exportar plantilla (.prismat)…**
   - **Exportar OBID (.obid)…**
   - **Exportar PBIP + PBIR…**
   - **Exportar plantilla PBIT…**
   - **Exportar carpeta TMDL…**
   - **Exportar Model BIM (.bim)…**
2. Elige el archivo o la carpeta de destino en el panel.
3. Revisa el informe de exportación con el número de partes exportadas y los avisos. Algunas exportaciones piden guardar antes el proyecto para que se escriba el estado más reciente.

Para guardar una copia solo del texto del modelo, abre **Visualización > Definición del modelo** (`Cmd+5`) y haz clic en **Guardar TMDL…**.

## Qué no está admitido intencionadamente

- Archivos **`.pbix`** — no implementado.
- Importación de scripts **Power Query M** — no implementado; reconstruye las consultas con DataPrep/DTL.
- **Importación completa de informes de Power BI** — las páginas y visuales PBIR no se recrean; los visuales importados pasan a ser tablas simples.
- **Escritura TMDL desde la vista de código** — la vista TMDL es de solo lectura; edita desde la vista Modelo, la hoja de modelado y la hoja de medida.
- **Columnas calculadas, tablas calculadas, grupos de cálculo, perspectivas, particiones y roles en la exportación TMDL/`model.bim`** — solo se escriben tablas, columnas, medidas y relaciones.

## Nota técnica (para desarrolladores)

Las carpetas de trabajo `.prisma` usan el esquema versión 4 con un manifiesto SHA-256 y archivos Parquet incrustados; los contenedores ZIP `.prisma` guardan Parquet sin comprimir y JSON/texto deflactado con protecciones contra traversal de rutas, enlaces simbólicos y ratios de descompresión. La exportación TMDL escribe `database.tmdl`, `model.tmdl`, `tables/*.tmdl` (medidas sin tabla en `_measures.tmdl`) y `relationships.tmdl`. La exportación PBIP escribe `<name>.pbip`, `<name>.SemanticModel/definition` y `<name>.Report/definition/pages`. La exportación OBID escribe `extensions/prisma/project.json`, `semantic/model.json`, `reports/report.json` y `data/*.parquet`. La fuente legible por máquina es `Documentation/catalogs/format-compatibility.json`.

## Siguientes pasos

- [Exportar e imprimir](../exporting/)
- [Importar datos y conectores](../connectors/)
- [Preparar datos con DataPrep y DTL](../etl-editor/)
- [Solución de problemas](../troubleshooting/)
