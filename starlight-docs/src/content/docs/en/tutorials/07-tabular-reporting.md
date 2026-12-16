---
title: "07. Tabular & Matrix Reporting (P&L and General Ledger)"
description: "Build a tabular financial statement and cost-center matrix in Decode BI with paginated layout settings and vector PDF / Excel export."
---

**Tabular & Paginated Reports** focus on row-by-row numeric accuracy, repeatable headers, cost-center matrices, and clean distribution as **vector PDF** or **Excel** workbooks.

In this tutorial you will build a 3-table accounting statement (`FactLedger`, `DimAccount`, `DimCostCenter`) in **Decode BI**.

---

## 1. Accounting dataset (3 tables)

Save these three CSV files:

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

## 2. Import and Model Relationships

1. Create a new project `TabularReporting` (`⌘N`) and import all 3 CSVs via **Home > Get data**.
2. In **Model** view, drag `FactLedger[AccountID]` to `DimAccount[AccountID]` and `FactLedger[CostCenterID]` to `DimCostCenter[CostCenterID]` to create `*:1` relationships.

---

## 3. Financial DAX Measures

In **Modeling > New measure**, add:

```dax
Actual ($) = SUM('FactLedger'[ActualUSD])
Budget ($) = SUM('FactLedger'[BudgetUSD])
Variance ($) = SUM('FactLedger'[ActualUSD]) - SUM('FactLedger'[BudgetUSD])
Var % = ROUND(DIVIDE(SUM('FactLedger'[ActualUSD]) - SUM('FactLedger'[BudgetUSD]), SUM('FactLedger'[BudgetUSD])) * 100, 1)
```

---

## 4. Tabular Layout & Paginated Export

1. **KPI Header:** Place 3 KPI cards for `Actual ($)` (with `Budget ($)` as target delta `↑`), `Budget ($)`, and `Variance ($)`.
2. **Cost Center Matrix:** Place a **Matrix** with `DimCostCenter[CostCenter]` and measures `Actual ($)`, `Budget ($)`, and `Var %`.
3. **Detailed Ledger Table:** Place a **Table** with `DimAccount[AccountName]` and all four financial measures.
4. **Paginated Page Setup:** In **Format > Page**, configure **A4 / Letter** paper, orientation, margins, **Repeat Headers**, header, and footer.
5. **Export:** Click **Home > PDF** or **Home > Excel** to export the formatted accounting schedule.
