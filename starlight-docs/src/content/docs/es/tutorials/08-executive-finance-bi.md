---
title: "08. Dashboard Ejecutivo de Finanzas y Varianza (Waterfall y Tendencia)"
description: "Construye un Executive Finance BI Dashboard en Decode BI con comparación Real vs Presupuesto, puente EBITDA tipo Waterfall y tendencia mensual."
---

Un **Dashboard Ejecutivo de Finanzas** combina métricas de alto nivel (Ingresos, Presupuesto, EBITDA y Margen) con desglose por unidad de negocio, tendencia temporal y un **gráfico de cascada (Waterfall)** que explica cómo se construye el resultado neto.

---

## 1. Conjunto de datos financiero (3 tablas)

### `DimDepartment.csv`
```csv
DeptID,Department,VP
D1,Enterprise Cloud,A. Reyes
D2,Analytics Suite,M. Chen
D3,Professional Services,L. Gomez
D4,Support & Success,J. Patel
```

### `DimBridge.csv`
```csv
StepOrder,BridgeItem
1,Gross Revenue
2,Cloud Hosting
3,R&D Engineering
4,Go-To-Market
5,G&A Overhead
```

### `FactFinance.csv`
```csv
TxnID,DeptID,Month,Revenue,Budget,EBITDA,BridgeItem,BridgeDelta
T01,D1,2026-01,240000,225000,72000,Gross Revenue,680000
T02,D2,2026-01,195000,190000,58000,Cloud Hosting,-125000
T03,D3,2026-01,135000,130000,27000,R&D Engineering,-165000
T04,D4,2026-01,110000,105000,31000,Go-To-Market,-130000
T05,D1,2026-02,265000,245000,82000,G&A Overhead,-72000
T06,D2,2026-02,210000,200000,64000,Gross Revenue,120000
T07,D3,2026-02,142000,135000,29000,Cloud Hosting,-22000
T08,D4,2026-02,118000,110000,34000,R&D Engineering,-28000
T09,D1,2026-03,295000,270000,94000,Go-To-Market,-24000
T10,D2,2026-03,228000,215000,71000,G&A Overhead,-14000
T11,D3,2026-03,155000,145000,33000,Gross Revenue,140000
T12,D4,2026-03,125000,115000,36000,Cloud Hosting,-18000
```

---

## 2. Modelado y medidas DAX

1. Importa las 3 tablas y crea las relaciones `FactFinance[DeptID] *:1 DimDepartment[DeptID]` y `FactFinance[BridgeItem] *:1 DimBridge[BridgeItem]`.
2. Crea las medidas:

```dax
Revenue = SUM('FactFinance'[Revenue])
Budget = SUM('FactFinance'[Budget])
EBITDA = SUM('FactFinance'[EBITDA])
EBITDA Margin % = ROUND(DIVIDE(SUM('FactFinance'[EBITDA]), SUM('FactFinance'[Revenue])) * 100, 1)
Bridge Impact = SUM('FactFinance'[BridgeDelta])
```

---

## 3. Composición del Dashboard Ejecutivo

1. **KPIs superiores:** `Revenue` (con `Budget` como medida objetivo para mostrar el delta `↑`), `EBITDA` y `EBITDA Margin %`.
2. **Columnas agrupadas:** `DimDepartment[Department]` con `Revenue` y `Budget`.
3. **Tendencia lineal:** `FactFinance[Month]` con `Revenue` y `EBITDA`.
4. **Puente Waterfall:** `DimBridge[BridgeItem]` con `Bridge Impact` (Decode BI ordena automáticamente los incrementos positivos, negativos y el total final).
