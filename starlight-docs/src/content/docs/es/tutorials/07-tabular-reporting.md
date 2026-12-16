---
title: "07. Informes Tabulares y Matriz Financiera (P&L y Mayor)"
description: "Construye paso a paso un informe tabular y matriz contable en Decode BI con formato de página, totales por centro de costo y exportación a PDF vectorial y Excel."
---

Los **Informes Tabulares** (similares a *Paginated Reports* / estados financieros en Power BI) priorizan la precisión numérica fila por fila, encabezados repetibles, matrices por centro de costo y exportación fiel a **PDF vectorial** o **Excel**.

En este tutorial construirás un estado contable de 3 tablas (`FactLedger`, `DimAccount` y `DimCostCenter`) en **Decode BI**.

---

## 1. Conjunto de datos contable (3 tablas)

Guarda estos tres archivos CSV:

### `DimAccount.csv`
```csv
AccountID,AccountName,Category
4000,Product Revenue,Revenue
4100,Services Revenue,Revenue
5000,Cost of Goods Sold,COGS
6100,Cloud Infrastructure,OpEx
6200,Payroll & Benefits,OpEx
6300,Sales & Marketing,OpEx
```

### `DimCostCenter.csv`
```csv
CostCenterID,CostCenter,Region
CC1,North America,AMER
CC2,Europe West,EMEA
CC3,Latin America,LATAM
```

### `FactLedger.csv`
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

---

## 2. Importación y relaciones en Vista Modelo

1. Crea el proyecto `TabularReporting` (`⌘N`) e importa los 3 CSV desde **Inicio > Obtener datos**.
2. En la vista **Modelo**, arrastra `FactLedger[AccountID]` hacia `DimAccount[AccountID]` y `FactLedger[CostCenterID]` hacia `DimCostCenter[CostCenterID]` para crear ambas relaciones `*:1`.

---

## 3. Medidas financieras en DAX

En **Modelado > Nueva medida**, agrega:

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

---

## 4. Diseño del informe tabular y exportación paginada

1. **Encabezado KPI:** Coloca 3 tarjetas KPI con `Actual ($)` (junto a `Budget ($)` como objetivo delta `↑`), `Budget ($)` y `Variance ($)`.
2. **Matriz por Centro de Costo:** Inserta una **Matriz** con `DimCostCenter[CostCenter]` y las medidas `Actual ($)`, `Budget ($)` y `Var %`.
3. **Tabla detallada de Mayor:** Inserta una **Tabla** con `DimAccount[AccountName]` y las cuatro medidas financieras.
4. **Configuración de página paginada:** En el panel **Formato > Página**, selecciona tamaño **A4 / Carta**, orientación **Horizontal**, márgenes, **Repetir encabezados**, encabezado y pie de página.
5. **Exportar:** Pulsa **Inicio > PDF** o **Inicio > Excel** para generar el documento contable listo para distribución.
