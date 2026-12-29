---
title: "07. Informes tabulares y matriz (P&L y Mayor)"
description: Construye un estado financiero y una matriz por centro de costo en Decode BI con medidas de Real, Presupuesto y Variación, detalle por cuenta y exportación a PDF vectorial y Excel.
sidebar:
  label: "07. Informes tabulares (25 min)"
---

| Nivel | Tiempo estimado | Requisitos | Resultado final |
|---|---|---|---|
| Intermedio | 25–30 min | Decode BI abierto; tres archivos CSV creados con los datos de abajo | Una página financiera con tarjetas de Real/Presupuesto, matriz por centro de costo, tabla detallada por cuenta y exportación a PDF vectorial y XLSX |

**Requisitos previos:** relaciones y medidas DAX básicas (consulta [02. Modelo en estrella de ventas](../02-sales-star-schema/)).

**Lo que vas a construir:** un resumen contable del primer trimestre de 2026 que compara real con presupuesto por centro de costo, detalla cada cuenta con su variación y se exporta limpio para revisión financiera.

## Conjunto de datos

Guarda estos tres CSV sintéticos en una misma carpeta:

**`DimAccount.csv`**

```csv
AccountID,AccountName,Category
4000,Product Revenue,Revenue
4100,Services Revenue,Revenue
5000,Cost of Goods Sold,COGS
6100,Cloud Infrastructure,OpEx
6200,Payroll & Benefits,OpEx
6300,Sales & Marketing,OpEx
```

**`DimCostCenter.csv`**

```csv
CostCenterID,CostCenter,Region
CC1,North America,AMER
CC2,Europe West,EMEA
CC3,Latin America,LATAM
```

**`FactLedger.csv`**

```csv
EntryID,AccountID,CostCenterID,Period,ActualUSD,BudgetUSD
E01,4000,CC1,2026-Q1,420000,400000
E02,4100,CC1,2026-Q1,185000,175000
E03,5000,CC1,2026-Q1,195000,190000
E04,6100,CC1,2026-Q1,48000,50000
E05,6200,CC1,2026-Q1,112000,110000
E06,6300,CC1,2026-Q1,64000,60000
E07,4000,CC2,2026-Q1,310000,300000
E08,4100,CC2,2026-Q1,140000,135000
E09,5000,CC2,2026-Q1,150000,145000
E10,6100,CC2,2026-Q1,36000,38000
E11,6200,CC2,2026-Q1,88000,85000
E12,6300,CC2,2026-Q1,49000,50000
E13,4000,CC3,2026-Q1,190000,180000
E14,4100,CC3,2026-Q1,92000,85000
E15,5000,CC3,2026-Q1,98000,95000
E16,6100,CC3,2026-Q1,22000,24000
E17,6200,CC3,2026-Q1,54000,52000
E18,6300,CC3,2026-Q1,31000,30000
```

| Tabla | Columna | Tipo | Ejemplo |
|---|---|---|---|
| `FactLedger` | `EntryID`, `AccountID`, `CostCenterID`, `Period` | Texto | `E01`, `4000`, `CC1`, `2026-Q1` |
| `FactLedger` | `ActualUSD`, `BudgetUSD` | Número | `420000`, `400000` |
| `DimAccount` | `AccountID`, `AccountName`, `Category` | Texto | `4000`, `Product Revenue`, `Revenue` |
| `DimCostCenter` | `CostCenterID`, `CostCenter`, `Region` | Texto | `CC1`, `North America`, `AMER` |

## Pasos

1. [Crear el proyecto e importar las tres tablas](#paso-1)
2. [Relacionar el mayor con sus dimensiones](#paso-2)
3. [Crear medidas financieras](#paso-3)
4. [Construir la matriz por centro de costo y la tabla de detalle](#paso-4)
5. [Exportar el estado a PDF vectorial y Excel](#paso-5)

<a id="paso-1"></a>
### Paso 1: Crear el proyecto e importar las tres tablas

**Objetivo:** cargar el libro mayor y sus tablas de referencia.

1. Elige **Archivo > Nuevo proyecto…** (`⌘N`), nómbralo `TabularReporting` y pulsa **Crear**.
2. Usa **Inicio > Obtener datos > CSV** para importar `FactLedger.csv` como `FactLedger`, `DimAccount.csv` como `DimAccount` y `DimCostCenter.csv` como `DimCostCenter`.

![Vista previa de importación del CSV del mayor](/docs/bi/images/docs/import-data-es.webp)

*Figura 1. Importa cada archivo con el nombre exacto de tabla usado en las fórmulas.*

**Resultado esperado:** `FactLedger` tiene 18 filas, `DimAccount` 6 y `DimCostCenter` 3.

**Error común / deshacer:** las columnas numéricas `ActualUSD` y `BudgetUSD` deben ser números, no texto. Revísalas en **Datos**; si se leyeron mal, vuelve a importar desde el CSV.

<a id="paso-2"></a>
### Paso 2: Relacionar el mayor con sus dimensiones

**Objetivo:** crear dos relaciones `*:1`.

1. Abre **Modelo**. Pulsa **Autodetectar** y revisa las dos relaciones, o créalas manualmente con **+ Añadir relación…**:
   - `FactLedger[AccountID]` (varios) → `DimAccount[AccountID]` (uno).
   - `FactLedger[CostCenterID]` (varios) → `DimCostCenter[CostCenterID]` (uno).
2. Selecciona cada relación y confirma que Propiedades muestra `Cardinality: *:1` y estado activo.

![Diagrama del modelo con FactLedger conectada a DimAccount y DimCostCenter](/docs/bi/images/docs/model-es.webp)

*Figura 2. Ambas tablas de referencia filtran el mayor mediante relaciones `*:1` activas.*

**Resultado esperado:** 3 tablas, 2 relaciones activas, 0 medidas.

**Error común / deshacer:** si las tablas se conectaron por la columna equivocada, pulsa la línea de relación, usa **Eliminar relación** y vuelve a crearla. Deshacer (`⌘Z`) también revierte la última relación.

<a id="paso-3"></a>
### Paso 3: Crear medidas financieras

**Objetivo:** comparar gasto real con presupuesto.

En **Modelo**, crea estas medidas con **Nueva medida**:

```dax
Actual ($) = SUM('FactLedger'[ActualUSD])
```

```dax
Budget ($) = SUM('FactLedger'[BudgetUSD])
```

```dax
Variance ($) = SUM('FactLedger'[ActualUSD]) - SUM('FactLedger'[BudgetUSD])
```

```dax
Var % = ROUND(DIVIDE(SUM('FactLedger'[ActualUSD]) - SUM('FactLedger'[BudgetUSD]), SUM('FactLedger'[BudgetUSD])) * 100, 1)
```

Aplica formato `#,##0.00` a las tres primeras y `0.0` a `Var %`.

**Resultado esperado:** en total, `Actual ($)` = 2.284.000,00; `Budget ($)` = 2.204.000,00; `Variance ($)` = 80.000,00; y `Var %` = 3,6.

**Error común / deshacer:** si `Var %` muestra 0,0, comprueba que `BudgetUSD` es numérica y que la relación de `FactLedger` con `DimAccount` está activa. Cuidado con las comillas dobles dentro del campo de fórmula DAX.

<a id="paso-4"></a>
### Paso 4: Construir la matriz por centro de costo y la tabla de detalle

**Objetivo:** componer una página de estado financiero.

1. Cambia a **Informe** y renombra la página a `Financial Statement`.
2. Añade tres **Tarjetas** para `Actual ($)`, `Budget ($)` y `Variance ($)` en la parte superior.
3. Añade una **Matriz** con `DimCostCenter[CostCenter]` en **Filas** y `Actual ($)`, `Budget ($)`, `Variance ($)` y `Var %` en **Valores**.
4. Añade una **Tabla** con `DimAccount[AccountName]` y las cuatro medidas `Actual ($)`, `Budget ($)`, `Variance ($)` y `Var %`.
5. Abre la pestaña **Formato** del panel derecho para la tabla y configura formato condicional en `Variance ($)` si está disponible (umbral o escala de color) para resaltar filas por encima del presupuesto.

![Página de estado financiero con tarjetas, matriz por centro de costo y tabla de detalle](/docs/bi/images/docs/visuals-es.webp)

*Figura 3. La matriz resume los centros de costo; la tabla detalla cada cuenta.*

**Resultado esperado:** la matriz muestra North America 1.024.000 real / 985.000 presupuesto, Europe West 773.000 / 753.000 y Latin America 487.000 / 466.000; el total general es 2.284.000 frente a 2.204.000. La tabla muestra las seis cuentas con su variación.

**Error común / deshacer:** si la tabla repite filas por cuenta, quita columnas de texto sobrantes o deja solo `DimAccount[AccountName]` como campo de fila. Si los totales aparecen duplicados, comprueba que solo existan las relaciones `*:1 → 1` y que no se haya creado una segunda relación accidental.

<a id="paso-5"></a>
### Paso 5: Exportar el estado a PDF vectorial y Excel

**Objetivo:** generar archivos listos para finanzas.

1. Guarda el proyecto con **Archivo > Guardar** (`⌘S`).
2. Elige **Archivo > Exportar página como PDF vectorial…** (conserva el texto seleccionable; **Exportar página como PDF…** genera una imagen).
3. Elige una ruta y pulsa **Exportar**.
4. Para la versión de hoja de cálculo, elige **Archivo > Exportar libro (XLSX)…** y exporta `TabularReporting.xlsx`. Cada visual consultable se escribe en una hoja separada con sus valores numéricos reales.
5. Abre ambos archivos para confirmar números y formato.

![Diálogo de exportación con formato PDF vectorial o XLSX](/docs/bi/images/docs/export-es.webp)

*Figura 4. Prefiere PDF vectorial cuando el informe deba ser buscable; usa XLSX para análisis posterior.*

**Resultado esperado:** el PDF vectorial contiene números legibles y seleccionables; el XLSX contiene los valores de la matriz y la tabla.

**Error común / deshacer:** si la exportación dice que no hay página, vuelve a **Informe** y pulsa el lienzo del informe. Si el PDF se ve borroso, exportaste el PDF ráster; repite con **Exportar página como PDF vectorial…**.

## Lista de comprobación: lo lograste

- [ ] `FactLedger` (18 filas), `DimAccount` (6) y `DimCostCenter` (3) están importadas.
- [ ] Dos relaciones `*:1` activas conectan el mayor con ambas dimensiones.
- [ ] Las cuatro medidas devuelven 2.284.000 / 2.204.000 / 80.000 / 3,6.
- [ ] La página tiene tarjetas, matriz por centro de costo y tabla de detalle de seis cuentas.
- [ ] Exportaste un PDF vectorial y un libro XLSX.

## Reto opcional

Añade un **Segmentador** sobre `DimAccount[Category]` con la presentación «Desplegable con búsqueda» para que quien revise se centre en Revenue, COGS u OpEx. Después añade `Category` como nivel de fila por encima de `AccountName` en la matriz y comprueba que los subtotales cambian al cambiar de categoría.

## Siguiente tutorial

[08. Finanzas ejecutivas y variación](../08-executive-finance-bi/): construye una vista ejecutiva con variación presupuestaria, cascada y tendencia.
