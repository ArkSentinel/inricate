---
title: Preparar datos con DataPrep y DTL
description: Limpia, filtra, cambia tipos, combina y remodela tablas en la ventana Preparación de datos de Decode BI — flujo paso a paso, equivalencias entre pasos de la interfaz y M/DTL, vista previa, perfilado, aplicar y límites.
sidebar:
  label: Preparar datos con DataPrep y DTL
  order: 5
---

**Preparación de datos** (a menudo llamada DataPrep) es el editor de consultas de Decode BI. Cada consulta es una lista ordenada de pasos no destructivos sobre una tabla de origen. Puedes previsualizar el resultado en cada paso y aplicar todas las consultas al modelo en una sola acción. Nada cambia en el modelo hasta que aplicas.

## Abrir Preparación de datos

- Elige **Archivo > Preparar datos…** (`Shift+Cmd+T`), o haz clic en **DataPrep** en la cinta.
- En la barra lateral, haz clic derecho en una tabla y elige la acción de Preparación de datos, o usa el menú contextual para registrar un origen CSV.
- La Preparación de datos se abre en su propia ventana con una cinta, una lista **Consulta**, una cuadrícula de vista previa, la lista **Pasos** y el constructor de pasos.

![Ventana Preparación de datos con la lista de consultas, la cuadrícula de vista previa, los pasos aplicados y el perfil de columna](/docs/bi/images/docs/dataprep-es.webp)

## La ventana de un vistazo

| Área | Qué hace |
|---|---|
| Lista **Consulta** | Todas las consultas de transformación del proyecto. Usa **Nueva consulta…**, **Agregar origen CSV…**, **Carpeta** o **Base de datos** para añadir una; haz clic derecho en una consulta para **Duplicar consulta**, **Consulta de referencia**, **Cambiar nombre de consulta…** o **Eliminar consulta** |
| Cinta | Botones rápidos para los pasos más comunes, agrupados en Inicio, Transformar y Agregar columna, además de **Editor DTL**, **Desde ejemplos**, **Base de datos**, **Carpeta**, **Agregar paso de script Python/R…** y **Editor avanzado…** |
| Cuadrícula de vista previa | Primeras filas de la consulta seleccionada tras el paso seleccionado (se muestran como máximo 200 filas) |
| Lista **Pasos** | Pasos ordenados de la consulta, con **Agregar paso**, **Editar paso seleccionado**, **Subir**, **Bajar** y **Quitar** |
| Constructor de pasos | Campos de la operación seleccionada: columna, operador, valor, claves de unión, etc. |
| **Perfil de columna** | Recuentos de nulos, valores distintos y rangos de una columna cargada; **Perfilar** ejecuta y **Cancelar** detiene |
| **Linaje y Folding** | Muestra de dónde viene cada columna y si un paso se ejecuta en el origen o localmente; se ofrece **Ver consulta nativa** cuando el origen expone la consulta plegada |
| **Cargar al modelo** | Marcado por defecto. Desmárcalo en consultas de preparación que solo alimentan uniones, para que no aparezcan como tablas del modelo |
| Barra inferior | **Vista previa**, **Deshacer**, **Rehacer**, **Cerrar y aplicar** y **Descartar y cerrar** |

## Paso a paso: limpiar y cargar una consulta

1. Abre **Preparación de datos** (`Shift+Cmd+T`).
2. Selecciona una consulta existente en la lista **Consulta**, o haz clic en **Nueva consulta…** para crear una desde una tabla, o en **Agregar origen CSV…** para añadir un origen de archivo.
3. Añade un paso de una de dos formas:
   - Haz clic en un botón de paso de la cinta (por ejemplo **Filtrar filas** o **Cambiar tipo**), o
   - Elige la operación en la lista de operaciones del constructor, rellena sus campos y haz clic en **Agregar paso**.
4. Rellena los campos del paso. Cada operación muestra solo los campos que necesita.
5. Opcionalmente haz clic en **Perfilar** en **Perfil de columna** para inspeccionar nulos, valores distintos y rango de la columna seleccionada.
6. Haz clic en **Vista previa** para ejecutar el flujo hasta el paso seleccionado. La vista previa informa de filas, columnas, tiempo de compilación y ejecución, y si hubo acierto de caché.
7. Reordena pasos con **Subir** y **Bajar**, modifica uno con **Editar paso seleccionado** y **Actualizar paso**, o elimínalo con **Quitar**.
8. Repite con cada consulta. Si quieres que una consulta de búsqueda alimente una unión sin aparecer en el modelo, desmarca **Cargar al modelo** en esa consulta.
9. Haz clic en **Cerrar y aplicar** (o **Aplicar**) para materializar en el modelo todas las consultas marcadas con **Cargar al modelo**. **Descartar y cerrar** deja el modelo intacto.

> Aplicar es transaccional: si un paso falla la validación o la ejecución, el modelo, las consultas y el historial de deshacer quedan como estaban.

## Pasos de la interfaz y su equivalente DTL / Power Query M

DataPrep escribe un flujo tipado; el **Editor DTL** muestra y acepta un subconjunto compatible con Power Query M de ese flujo. La tabla relaciona cada paso del constructor con su equivalente M y cuándo usarlo.

| Paso en la app | Equivalente DTL / Power Query M | Cuándo usarlo |
|---|---|---|
| **Seleccionar columnas** | `Table.SelectColumns` | Conservar solo las columnas necesarias |
| **Quitar columnas** | `Table.RemoveColumns` | Descartar columnas sin uso o sensibles |
| **Renombrar columna** | `Table.RenameColumns` | Dar a las columnas nombres limpios y legibles |
| **Reordenar columnas** | `Table.ReorderColumns` | Ordenar las columnas para el informe |
| **Duplicar columna** | `Table.DuplicateColumn` | Conservar el original mientras transformas una copia |
| **Cambiar tipo** | `Table.TransformColumnTypes` | Convertir texto a números o fechas; elige **En error**: fallar o nulo |
| **Dividir columna** | `Table.SplitColumn` / `Splitter.SplitTextByDelimiter` | Dividir un campo combinado como `Norte-2026` |
| **Combinar columnas** | `Table.CombineColumns` / `Combiner.CombineTextByDelimiter` | Construir una clave a partir de varias columnas |
| **Columna personalizada** | `Table.AddColumn` | Añadir una columna calculada con una expresión propia |
| **Filtrar filas** | `Table.SelectRows` | Conservar filas que cumplen una condición |
| **Ordenar filas** | `Table.Sort` | Ordenar filas para revisión o pasos posteriores |
| **Quitar duplicados** | `Table.Distinct` | Eliminar filas repetidas |
| **Conservar primeras filas** | `Table.FirstN` | Limitar a las primeras N filas |
| **Reemplazar valores** | `Table.ReplaceValue` / `Replacer.ReplaceValue` | Corregir etiquetas o valores inconsistentes |
| **Quitar filas nulas** | `Table.SelectRows` (valor no nulo) | Eliminar filas con valores faltantes en la columna elegida |
| **Rellenar nulos** | `Table.FillDown` / `Table.FillUp` (o un valor literal) | Rellenar huecos desde filas adyacentes o con una constante |
| **Transformar texto** | `Text.Trim`, `Text.Upper`, `Text.Lower`, `Text.Length`, `Text.Replace`, `Text.Range` | Normalizar texto y extraer subcadenas |
| **Extraer fecha** | `Date.Year`, `Date.QuarterOfYear`, `Date.Month`, `Date.Day` | Convertir fechas en columnas de año, trimestre, mes o día |
| **Sumar fecha** | `Date.AddDays`, `Date.AddMonths`, `Date.AddYears` | Desplazar fechas un número de días, meses o años |
| **Convertir zona horaria** | Paso de zona horaria de DataPrep (zona destino como `UTC`) | Convertir marcas de tiempo entre zonas; no forma parte del subconjunto M incluido |
| **Agrupar por** | `Table.Group` | Agregar filas por claves (`Sum`, `Count`, `Average`, `Minimum`, `Maximum`, `Distinct count`) |
| **Combinar consulta** | `Table.NestedJoin` / `Table.Join` | Emparejar filas de otra consulta por claves; uniones inner, left, right, full y semi/anti; **Coincidencia aproximada** opcional (solo Inner y Left) |
| **Anexar consultas** | `Table.Combine` | Apilar varias consultas con las mismas columnas |
| **Columna dinámica (Pivot)** | `Table.Pivot` | Convertir los valores de una columna en columnas nuevas |
| **Anular dinamización (Unpivot)** | `Table.Unpivot` | Convertir columnas anchas en filas de atributo y valor |
| **Agregar paso de script Python/R…** | Paso de script (entrada `input.csv`, salida `output.csv`) | Ejecutar un script propio; desactivado hasta habilitar scripts en Ajustes y confirmar cada paso |

## Editor DTL

El **Editor DTL** permite editar el mismo flujo como un script compatible con Power Query M y convertirlo de nuevo en pasos.

1. Selecciona una consulta y haz clic en **Editor DTL** en la cinta.
2. El editor se abre con el título **Editor DTL — consulta (compatible con Power Query M)**. Usa **Cargar desde pasos** para generar el script desde el flujo actual, o **Parámetros…** para gestionar parámetros de consulta.
3. Escribe o pega tu script y haz clic en **Validar y previsualizar**. El estado informa de un script válido con sus columnas y filas, o del motivo por el que no es válido.
4. Los scripts que usan funciones fuera del subconjunto admitido se etiquetan como **DTL parcial** o **DTL no soportado** y permanecen en el editor con tu texto conservado; nunca se reescriben en silencio.
5. Haz clic en **Aplicar a los pasos** para sustituir los pasos de la consulta por el script. Si algunos enlaces necesitan revisión, el editor indica cuántos y conserva el DTL sin procesar para que lo revises antes de cerrar.
6. Si cierras con cambios sin aplicar, el diálogo **¿Descartar cambios DTL sin aplicar?** te deja seguir editando o descartar el script.

> DTL es compatible con un subconjunto de Power Query M. La lista completa de funciones admitidas está en la [referencia de funciones ETL](../../etl/functions/); las operaciones tipadas del flujo están en la [referencia de operaciones de transformación](../../etl/operations/).

## Otras herramientas de Preparación de datos

- **Desde ejemplos** — escribe un nombre de columna, una entrada de ejemplo y la salida esperada; DataPrep infiere un paso que puedes revisar y añadir.
- **Editor avanzado…** — edita el flujo de la consulta directamente como JSON. El JSON no válido se informa con el error de análisis exacto y no se aplica nada.
- **Perfil de columna** — calcula cifras exactas o muestreadas (nulos, distintos, rango) para una columna cargada; las cifras muestreadas se etiquetan como tales.
- **Linaje y Folding** — inspecciona el linaje de columnas y el plegado de consultas. Los archivos locales siempre se ejecutan localmente; el plegado en el origen aplica a orígenes SQL compatibles. **Ver consulta nativa** muestra la sentencia plegada cuando el conector la expone.

## Límites y cosas que conviene saber

| Tema | Comportamiento |
|---|---|
| Pasos disponibles en la interfaz | 25 tipos de paso en la lista de operaciones: las operaciones de la tabla anterior (incluidas las uniones aproximadas). Los pasos de script se añaden desde la cinta |
| Tamaño de la vista previa | La vista previa muestra hasta 200 filas; la lectura completa consume toda la consulta |
| Diagnóstico de uniones | Una unión informa de claves duplicadas en ambos lados y de cuántas filas se multiplican; revisa el mensaje antes de aplicar |
| Coincidencia aproximada | Solo admite uniones **Inner** y **Left**; el **Umbral (0-1)** debe estar entre 0 y 1 |
| Desactivar un paso | No se ofrece en la ventana; quita el paso (Deshacer lo restaura) |
| Archivos locales | Nunca se pliegan al origen; todos los pasos locales se ejecutan localmente |
| Pasos de script | Desactivados por defecto. Activa **Ejecutar pasos de script Python/R en DataPrep** en **Ajustes > Datos y guardado**; cada ejecución pide confirmación |
| Consulta desmarcada | Una consulta con **Cargar al modelo** desmarcado queda como consulta de preparación |

## Mensajes frecuentes

| Mensaje | Causa | Qué hacer |
|---|---|---|
| “Aún no hay consultas de transformación…” | El proyecto no tiene consultas | Haz clic en **Agregar origen CSV…** o crea una consulta desde una tabla |
| “Selecciona una consulta primero” | Se añadió un paso sin consulta seleccionada | Selecciona una consulta en la lista **Consulta** |
| “Selecciona una consulta o paso para previsualizar filas.” | Se pulsó **Vista previa** sin consulta ni paso | Selecciona una consulta o uno de sus pasos |
| “Introduce un umbral entre 0 y 1.” | Umbral aproximado no válido | Escribe un número entre 0 y 1 |
| “La coincidencia aproximada solo admite uniones Inner y Left.” | Se eligió otro tipo de unión con **Coincidencia aproximada** | Usa **Inner** o **Left**, o desactiva la coincidencia aproximada |
| “JSON de flujo no válido: …” | Error de sintaxis en **Editor avanzado…** | Corrige el error indicado; el flujo no cambia |
| “Elige al menos dos columnas distintas.” | Una jerarquía o un paso necesita columnas distintas | Elige dos o más columnas diferentes |

## Siguientes pasos

- [Modelo semántico y medidas DAX](../semantic-modeling/)
- [Importar datos y conectores](../connectors/)
- [Referencia de funciones ETL](../../etl/functions/)
- [Referencia de operaciones de transformación](../../etl/operations/)
- [Tutoriales](../../tutorials/)
