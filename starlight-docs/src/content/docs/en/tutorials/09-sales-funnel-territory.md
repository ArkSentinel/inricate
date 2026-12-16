---
title: "09. Sales Pipeline, Funnel & Territory Analytics"
description: "Build a 4-table Sales Pipeline & Territory Dashboard in Decode BI with a conversion Funnel, product Treemap, and regional Bar chart."
---

**Sales Pipeline & Territory Analytics** helps commercial teams track stage-by-stage conversion from Lead to Closed Won, compare product lines, and evaluate regional territories.

---

## 1. Commercial Star Schema (4 tables)

1. `DimStage.csv` (`StageID,StageName,StageOrder`)
2. `DimRegion.csv` (`RegionID,RegionName,Manager`)
3. `DimProduct.csv` (`ProductID,ProductLine`)
4. `FactDeals.csv` (`DealID,StageID,RegionID,ProductID,PipelineUSD,DealCount`)

Link `FactDeals` to `DimStage`, `DimRegion`, and `DimProduct` (`*:1`) in **Model** view.

---

## 2. DAX Measures

```dax
Pipeline ($) = SUM('FactDeals'[PipelineUSD])
Deals = SUM('FactDeals'[DealCount])
Avg Deal ($) = ROUND(DIVIDE(SUM('FactDeals'[PipelineUSD]), SUM('FactDeals'[DealCount])), 0)
```

---

## 3. Commercial Dashboard Layout

1. **Top KPIs:** `Pipeline ($)`, `Deals`, and `Avg Deal ($)`.
2. **Conversion Funnel:** `DimStage[StageName]` with `Pipeline ($)`.
3. **Product Treemap:** `DimProduct[ProductLine]` with `Pipeline ($)`.
4. **Territory Bar Chart:** `DimRegion[RegionName]` with `Pipeline ($)` and interactive cross-filtering across all visuals.
