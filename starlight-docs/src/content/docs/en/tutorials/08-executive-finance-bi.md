---
title: "08. Executive Finance & Variance BI (Waterfall & Trend)"
description: "Build an Executive Finance BI Dashboard in Decode BI with Actual vs Budget comparison, EBITDA Waterfall bridge, and monthly trend."
---

An **Executive Finance Dashboard** pairs top-line metrics (Revenue, Budget, EBITDA, Margin) with business-unit variance, monthly trends, and a **Waterfall bridge** explaining net operating performance.

---

## 1. Financial Dataset (3 tables)

Import `DimDepartment.csv`, `DimBridge.csv`, and `FactFinance.csv`, then link `FactFinance[DeptID] *:1 DimDepartment[DeptID]` and `FactFinance[BridgeItem] *:1 DimBridge[BridgeItem]`.

---

## 2. DAX Measures

```dax
Revenue = SUM('FactFinance'[Revenue])
Budget = SUM('FactFinance'[Budget])
EBITDA = SUM('FactFinance'[EBITDA])
EBITDA Margin % = ROUND(DIVIDE(SUM('FactFinance'[EBITDA]), SUM('FactFinance'[Revenue])) * 100, 1)
Bridge Impact = SUM('FactFinance'[BridgeDelta])
```

---

## 3. Executive Dashboard Layout

1. **Top KPIs:** `Revenue` (with `Budget` target showing `↑` variance), `EBITDA`, and `EBITDA Margin %`.
2. **Clustered Column:** `DimDepartment[Department]` with `Revenue` and `Budget`.
3. **Line Trend:** `FactFinance[Month]` with `Revenue` and `EBITDA`.
4. **P&L Waterfall Bridge:** `DimBridge[BridgeItem]` with `Bridge Impact`.
