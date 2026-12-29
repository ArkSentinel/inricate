---
title: "01. Tu primer informe en 15 minutos"
description: Crea un proyecto de Decode BI, importa financial_sample.csv, añade tres medidas DAX, arma una tarjeta y un gráfico de columnas, guarda el proyecto y exporta un PDF.
sidebar:
  label: "01. Primer informe (15 min)"
---

| Nivel | Tiempo estimado | Requisitos | Resultado final |
|---|---|---|---|
| Principiante | 15 min | macOS 14+ (Mac App Store, próximamente) o Windows 10 compilación 19041+ / Windows 11 x64 (Microsoft Store, próximamente) con Decode BI instalado | Un proyecto guardado con una tarjeta, un gráfico de columnas y una exportación a PDF |

**Nota de plataforma:** los pasos y capturas usan la app de macOS (incluidos atajos `Cmd` y etiquetas de menú de macOS). En Windows el shell de escritorio usa `Ctrl` y su propio conjunto de atajos; consulta [Plataformas e instalación en Windows](../../decode-bi/platforms/).

**Requisitos previos:** no necesitas experiencia en BI. Descarga primero el conjunto de datos y guárdalo en una carpeta que encuentres fácilmente, por ejemplo `Documentos/Decode BI práctica/`.

**Lo que vas a construir:** una página financiera con ventas brutas totales, beneficio total y margen de beneficio, desglosados por segmento de negocio.

## Conjunto de datos

Descarga [`financial_sample.csv`](/docs/bi/datasets/financial_sample.csv) (12 filas, datos sintéticos, enero–junio de 2025).

| Columna | Tipo | Ejemplo |
|---|---|---|
| `Segment` | Texto | `Government` |
| `Country` | Texto | `Canada` |
| `Product` | Texto | `Velo` |
| `Date` | Fecha | `2025-01-01` |
| `UnitsSold` | Número | `100` |
| `GrossSales` | Número | `2000.00` |
| `COGS` | Número | `1000.00` |
| `Profit` | Número | `1000.00` |

## Pasos

1. [Crear el proyecto](#paso-1)
2. [Importar el CSV](#paso-2)
3. [Crear tres medidas DAX](#paso-3)
4. [Armar la página del informe](#paso-4)
5. [Guardar el proyecto](#paso-5)
6. [Exportar a PDF](#paso-6)

<a id="paso-1"></a>
### Paso 1: Crear el proyecto

**Objetivo:** iniciar un proyecto local nuevo.

1. Abre Decode BI. Si aparece la ventana de bienvenida, elige **Proyecto nuevo…**; si no, elige **Archivo > Nuevo proyecto…** (`⌘N`).
2. En el panel de guardado, elige una carpeta tuya y escribe el nombre `Financial Intro`.
3. Pulsa **Crear**.

![Diálogo de proyecto nuevo con el campo de nombre](/docs/bi/images/docs/launcher-es.webp)

*Figura 1. El panel de proyecto nuevo pide una carpeta y un nombre. Nada sale de tu Mac.*

**Resultado esperado:** se abre la ventana principal con una página de informe vacía y el proyecto `Financial Intro`.

**Error común / deshacer:** si el nombre está vacío verás «Escribe un nombre para el proyecto.». Escribe uno y pulsa **Crear** de nuevo. Si eliges una carpeta de proyecto existente, vuelve atrás y elige otro nombre.

<a id="paso-2"></a>
### Paso 2: Importar el CSV

**Objetivo:** cargar `financial_sample.csv` como la tabla `Financials`.

1. En la cinta **Inicio**, pulsa **Obtener datos**. Si se abre la galería de conectores, elige **CSV** (o pulsa **Usar importación rápida**).
2. Pulsa **Elegir…** y selecciona `financial_sample.csv`.
3. Escribe `Financials` en **Nombre de la tabla**.
4. Pulsa **Previsualizar** para revisar columnas y filas y luego **Importar**.

![Hoja de importación con la vista previa de financial_sample.csv](/docs/bi/images/docs/import-data-es.webp)

*Figura 2. Revisa las 12 filas y 8 columnas antes de importar. La tabla se llama `Financials`.*

**Resultado esperado:** un aviso confirma «Se importó `Financials` con 12.». La tabla aparece en **Modelo** y en la lista de campos.

**Error común / deshacer:** si la fila de cabeceras se ve desplazada, comprueba que el archivo es el CSV descargado y no una copia de Excel. Si escribiste mal el nombre de la tabla, importa de nuevo con el nombre correcto o quita la tabla en **Modelo** y repite la importación.

<a id="paso-3"></a>
### Paso 3: Crear tres medidas DAX

**Objetivo:** definir cálculos reutilizables para el informe.

1. Abre la vista **Modelo** en la barra lateral izquierda.
2. Pulsa **Nueva medida** en la cinta (o haz clic derecho en el encabezado **Medidas** y elige **Nueva medida…**).
3. En la hoja **Nueva medida**, escribe **Nombre** `Total Sales`, **Formato** `#,##0.00` y esta **Fórmula**:

   ```dax
   Total Sales = SUM('Financials'[GrossSales])
   ```

4. Pulsa **Validar**. Cuando veas «La fórmula es válida.», pulsa **Guardar**.
5. Repite para una segunda medida llamada `Total Profit`, con formato `#,##0.00`:

   ```dax
   Total Profit = SUM('Financials'[Profit])
   ```

6. Repite para una tercera medida llamada `Profit Margin %`, con formato `0.0%`:

   ```dax
   Profit Margin % = DIVIDE([Total Profit], [Total Sales])
   ```

![Editor de medidas con una fórmula DAX validada](/docs/bi/images/docs/measure-es.webp)

*Figura 3. Usa Validar antes de Guardar para detectar errores de escritura en tablas o columnas.*

**Resultado esperado:** la lista **Medidas** muestra las tres medidas. `Total Sales` devuelve 45.000,00; `Total Profit`, 13.600,00; y `Profit Margin %`, 30,2%.

**Error común / deshacer:** un error de validación suele indicar que el nombre de tabla o columna no coincide exactamente con el modelo (`Financials[GrossSales]`). Edita la fórmula y valida otra vez. Para quitar una medida, haz clic derecho y elige **Eliminar**.

<a id="paso-4"></a>
### Paso 4: Armar la página del informe

**Objetivo:** añadir una tarjeta KPI y un gráfico de columnas.

1. Cambia a la vista **Informe** en la barra lateral izquierda.
2. En el panel **Visualizaciones** de la derecha, pulsa **Tarjeta** (tarjeta KPI). En la hoja de configuración elige la medida `Total Sales` y pulsa **Colocar visual**.
3. Pulsa **Nuevo visual** en la cinta y elige **Gráfico de columnas agrupadas** en la galería. Define **Categoría** como `Financials[Segment]` y **Medida** como `Total Sales`; pulsa **Colocar visual**.
4. Arrastra los visuales en el lienzo para dejar la tarjeta arriba y el gráfico debajo.

![Lienzo del informe con una tarjeta y un gráfico de columnas por segmento](/docs/bi/images/docs/report-es.webp)

*Figura 4. Página de informe con la tarjeta de ventas totales y las ventas por segmento.*

**Resultado esperado:** la tarjeta muestra 45.000,00 y el gráfico muestra cuatro barras, una por segmento (Government, Midmarket, Enterprise, Small Business).

**Error común / deshacer:** si no ves `Financials[Segment]` en la lista de categorías, estás añadiendo el visual antes de terminar la importación o en el proyecto equivocado. Usa **Deshacer** (`⌘Z`) para quitar un visual que no quieras o selecciónalo y pulsa Suprimir.

<a id="paso-5"></a>
### Paso 5: Guardar el proyecto

**Objetivo:** conservar el proyecto en disco.

1. Elige **Archivo > Guardar** (`⌘S`).
2. Confirma la carpeta del proyecto; Decode BI muestra «Guardado» en la barra de estado.

**Resultado esperado:** la barra de título ya no muestra «sin guardar» y el proyecto se puede reabrir desde **Archivo > Abrir reciente**.

**Error común / deshacer:** si falla el guardado, comprueba que la carpeta admite escritura (no es un volumen de solo lectura). Usa **Archivo > Guardar como…** (`⇧⌘S`) para guardar una copia en otra carpeta.

<a id="paso-6"></a>
### Paso 6: Exportar a PDF

**Objetivo:** generar un PDF compartible de la página.

1. Asegúrate de no tener ningún visual seleccionado y de estar en la vista **Informe**.
2. Elige **Archivo > Exportar página como PDF…** (`⌘⌥E`). Si quieres texto seleccionable, elige **Archivo > Exportar página como PDF vectorial…**.
3. En el diálogo **Exportar página**, elige la **Ruta del archivo**, mantén la resolución por defecto y pulsa **Exportar**.

![Diálogo de exportación con formato PDF y ruta del archivo](/docs/bi/images/docs/export-es.webp)

*Figura 5. Exportar página como PDF incrusta la página como imagen; el PDF vectorial conserva el texto seleccionable.*

**Resultado esperado:** aparece la confirmación «Exportado …» y el PDF se abre con la tarjeta y el gráfico.

**Error común / deshacer:** si la exportación avisa de que no hay página, vuelve a la vista **Informe** y selecciona la página del informe. El PDF normal es una imagen; vuelve a exportar con **Exportar página como PDF vectorial…** cuando necesites texto buscable.

## Lista de comprobación: lo lograste

- [ ] El proyecto `Financial Intro` existe en disco.
- [ ] La tabla `Financials` tiene 12 filas y 8 columnas.
- [ ] Las medidas `Total Sales` (45.000,00), `Total Profit` (13.600,00) y `Profit Margin %` (30,2%) están guardadas.
- [ ] La página tiene una **Tarjeta** y un **Gráfico de columnas agrupadas**.
- [ ] Exportaste el PDF.

## Reto opcional

Añade un **Gráfico de líneas** con `Financials[Date]` como categoría y `Total Sales` como medida; luego pulsa una barra de segmento para comprobar que la línea se filtra cruzadamente a ese segmento. Añade un **Segmentador** sobre `Financials[Country]` y prueba la presentación «Desplegable con búsqueda».

## Siguiente tutorial

[02. Modelo en estrella de ventas](../02-sales-star-schema/): relaciona dos tablas y escribe medidas con `CALCULATE` y `DIVIDE`.
