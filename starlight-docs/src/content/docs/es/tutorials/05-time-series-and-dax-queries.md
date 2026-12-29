---
title: "05. Series de tiempo con DAX"
description: Marca una tabla de fechas, crea medidas TOTALYTD y SAMEPERIODLASTYEAR, y evalúa consultas DAX mensuales en la vista Consulta de Decode BI.
sidebar:
  label: "05. Tiempo y DAX (30 min)"
---

| Nivel | Tiempo estimado | Requisitos | Resultado final |
|---|---|---|---|
| Avanzado | 30 min | Decode BI abierto; `financial_sample.csv` descargado | Medidas de YTD, comparación interanual y margen, más consultas DAX verificadas en la vista Consulta |

**Requisitos previos:** manejas medidas y `CALCULATE` (consulta [02. Modelo en estrella de ventas](../02-sales-star-schema/)).

**Lo que vas a construir:** un modelo pequeño de inteligencia de tiempo sobre seis meses de datos financieros de 2025. Marcarás una tabla de fechas, escribirás medidas `TOTALYTD`, `SAMEPERIODLASTYEAR` y `DIVIDE`, y ejecutarás consultas `EVALUATE` desde la vista **Consulta** de la app.

## Conjunto de datos

Descarga [`financial_sample.csv`](/docs/bi/datasets/financial_sample.csv) (12 filas, fechas mensuales del `2025-01-01` al `2025-06-01`, datos sintéticos).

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

> **Límite de los datos:** la muestra cubre solo de enero a junio de 2025. Por eso `SAMEPERIODLASTYEAR` devuelve vacío: no hay fechas de 2024. El tutorial explica cómo comprobar la medida cuando existan filas del año anterior.

## Pasos

1. [Crear el proyecto e importar los datos](#paso-1)
2. [Marcar la tabla de fechas](#paso-2)
3. [Crear medidas base y de inteligencia de tiempo](#paso-3)
4. [Evaluar las medidas en la vista Consulta](#paso-4)
5. [Añadir una página de informe con tarjetas y tabla por segmento](#paso-5)

<a id="paso-1"></a>
### Paso 1: Crear el proyecto e importar los datos

**Objetivo:** cargar la muestra financiera en un proyecto nuevo.

1. Elige **Archivo > Nuevo proyecto…** (`⌘N`), nómbralo `Time Intelligence` y pulsa **Crear**.
2. Usa **Inicio > Obtener datos > CSV** para importar `financial_sample.csv` como `Financials`.
3. Confirma en **Modelo** que `Financials` tiene 12 filas y 8 columnas.

![Vista Modelo con la tabla Financials y la columna Date](/docs/bi/images/docs/model-es.webp)

*Figura 1. La tabla `Financials` está cargada y lista para marcarla como tabla de fechas.*

**Resultado esperado:** una tabla, `Financials`, con una columna `Date`.

**Error común / deshacer:** si la columna `Date` llega como texto, abre **Datos** para revisarla y vuelve a importar; las funciones de fecha DAX necesitan una columna de fecha real.

<a id="paso-2"></a>
### Paso 2: Marcar la tabla de fechas

**Objetivo:** habilitar la inteligencia de tiempo sobre la columna `Date`.

1. En **Modelo**, haz clic derecho en `Financials[Date]` y elige **Marcar como tabla de fechas**.
2. Confirma el aviso «Marcado Financials[Date] como la tabla de fechas.» (o el mensaje equivalente de la app).

**Resultado esperado:** `Financials[Date]` es la tabla de fechas activa para las funciones de inteligencia de tiempo.

**Error común / deshacer:** si `TOTALYTD` o `SAMEPERIODLASTYEAR` falla más adelante con un mensaje sobre la tabla de fechas, repite este paso. Marcar otra columna de fecha sustituye la marca.

> **Buena práctica:** en producción usa una tabla de calendario continua dedicada (una fila por día). El tutorial marca la columna `Date` existente porque es la ruta verificada más rápida con esta muestra.

<a id="paso-3"></a>
### Paso 3: Crear medidas base y de inteligencia de tiempo

**Objetivo:** definir las medidas que usarás en consultas e informes.

En **Modelo**, crea cada medida con **Nueva medida** y valídala:

```dax
Total Sales = SUM('Financials'[GrossSales])
```

```dax
Total Profit = SUM('Financials'[Profit])
```

```dax
Profit Margin % = DIVIDE([Total Profit], [Total Sales])
```

```dax
YTD Sales = TOTALYTD([Total Sales], 'Financials'[Date])
```

```dax
Prior Year Sales = CALCULATE([Total Sales], SAMEPERIODLASTYEAR('Financials'[Date]))
```

```dax
YoY Growth % = DIVIDE([Total Sales] - [Prior Year Sales], [Prior Year Sales])
```

Formatos: `#,##0.00` para importes y `0.0%` para porcentajes.

![Hoja de medida con YTD Sales validada](/docs/bi/images/docs/measure-es.webp)

*Figura 2. Valida cada medida de inteligencia de tiempo antes de usarla en una consulta o visual.*

**Resultado esperado:** `Total Sales` = 45.000,00; `Total Profit` = 13.600,00; `Profit Margin %` = 30,2%; y `YTD Sales` = 45.000,00 al cierre de junio. `Prior Year Sales` y `YoY Growth %` quedan vacías porque la muestra no tiene filas de 2024.

**Error común / deshacer:** si `YTD Sales` devuelve un error sobre la tabla de fechas, vuelve al paso 2. Si `Prior Year Sales` está vacía, ese es el resultado esperado con estos datos: no la «arregles» cambiando el DAX.

<a id="paso-4"></a>
### Paso 4: Evaluar las medidas en la vista Consulta

**Objetivo:** ejecutar consultas DAX directamente en la app.

1. Abre **Consulta** en la barra lateral izquierda.
2. En el editor de consulta DAX, sustituye el marcador de posición por:

   ```dax
   EVALUATE
   SUMMARIZECOLUMNS(
     'Financials'[Segment],
     "Total Sales", [Total Sales],
     "YTD Sales", [YTD Sales],
     "Profit Margin %", [Profit Margin %],
     "Prior Year Sales", [Prior Year Sales]
   )
   ```

3. Pulsa **Ejecutar**. La cuadrícula de resultados muestra una fila por segmento con las columnas de medidas.
4. Ejecuta una segunda consulta para comprobar totales generales:

   ```dax
   EVALUATE
   ROW(
     "Total Sales", [Total Sales],
     "YTD Sales", [YTD Sales],
     "Profit Margin %", [Profit Margin %],
     "YoY Growth %", [YoY Growth %]
   )
   ```

![Vista Consulta con resultados de SUMMARIZECOLUMNS por segmento](/docs/bi/images/docs/workspace-es.webp)

*Figura 3. La vista Consulta ejecuta expresiones EVALUATE contra el modelo local y muestra una cuadrícula de resultados.*

**Resultado esperado:** la consulta por segmento devuelve cuatro filas; la fila de totales muestra `Total Sales` 45.000 y `YTD Sales` 45.000. `Prior Year Sales` y `YoY Growth %` quedan vacías, como se explicó.

**Error común / deshacer:** un error DAX suele indicar una medida sin guardar o un nombre mal escrito; las referencias a medidas usan `[Nombre de medida]` sin prefijo de tabla. Vacía el editor y pega la consulta de nuevo si hace falta.

<a id="paso-5"></a>
### Paso 5: Añadir una página de informe con tarjetas y tabla por segmento

**Objetivo:** presentar las medidas validadas en un informe.

1. Cambia a **Informe** y añade tres **Tarjetas**: `Total Sales`, `YTD Sales` y `Profit Margin %`.
2. Añade una **Tabla** con `Financials[Segment]` y las medidas `Total Sales`, `YTD Sales` y `Profit Margin %`.
3. Guarda el proyecto con **Archivo > Guardar** (`⌘S`).

![Página de informe con tarjetas de ventas, ventas YTD, margen y tabla por segmento](/docs/bi/images/docs/report-es.webp)

*Figura 4. Las tarjetas resumen las medidas; la tabla las desglosa por segmento.*

**Resultado esperado:** las tarjetas muestran 45.000,00 / 45.000,00 / 30,2%; la tabla tiene una fila por segmento con las mismas medidas.

**Error común / deshacer:** la columna `Date` no se ofrece como categoría de gráfico porque la agrupación de visuales trabaja con columnas de texto. Usa la vista **Consulta** (paso 4) o añade una columna de periodo de texto en DataPrep si necesitas un eje mensual. Quita una tarjeta con Suprimir o Deshacer si colocaste la medida equivocada.

## Lista de comprobación: lo lograste

- [ ] `Financials[Date]` está marcada como tabla de fechas.
- [ ] Hay seis medidas guardadas, incluidas `YTD Sales`, `Prior Year Sales` y `YoY Growth %`.
- [ ] La vista Consulta ejecuta `SUMMARIZECOLUMNS` y devuelve cuatro filas de segmento.
- [ ] El informe muestra tarjetas y una tabla por segmento.
- [ ] Sabes explicar por qué `Prior Year Sales` queda vacía con estos datos.

## Reto opcional

Añade una versión 2024 del archivo con las mismas columnas (por ejemplo, seis filas mensuales con fechas de 2024), impórtala como `Financials2024` y actualiza la medida `Total Sales` para agregar ambas tablas; vuelve a ejecutar la vista Consulta. `Prior Year Sales` y `YoY Growth %` deberían devolver valores para los meses en común. Si prefieres un visual, crea una columna de texto `Month Name` en DataPrep con **Extraer fecha** y úsala en un **Gráfico de líneas**.

## Siguiente tutorial

[06. Panel operativo (Call Center y SLA)](../06-operational-reporting-dashboard/): construye un panel operativo multitabla con medidas de SLA y tasa de abandono.
