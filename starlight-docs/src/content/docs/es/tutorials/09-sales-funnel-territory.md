---
title: "09. Analítica Comercial: Embudo de Ventas, Treemap y Territorio"
description: "Construye un Sales Pipeline & Territory Dashboard en Decode BI con esquema estrella de 4 tablas, gráfico de embudo (Funnel), Treemap por producto y barras por región."
---

La **Analítica Comercial y de Pipeline** permite a equipos de ventas medir la conversión etapa por etapa (desde *Lead* hasta *Closed Won*), identificar líneas de producto líderes y comparar territorios.

---

## 1. Esquema en estrella comercial (4 tablas)

1. `DimStage.csv` (`StageID,StageName,StageOrder`): 5 etapas del embudo (`Qualified Leads`, `Discovery Call`, `Technical Demo`, `Proposal Sent`, `Closed Won`).
2. `DimRegion.csv` (`RegionID,RegionName,Manager`): `North America`, `Europe (EMEA)`, `Latin America`, `Asia Pacific`.
3. `DimProduct.csv` (`ProductID,ProductLine`): `Decode BI Enterprise`, `Ravel Engine SDK`, `ETL DataFusion Pro`.
4. `FactDeals.csv` (`DealID,StageID,RegionID,ProductID,PipelineUSD,DealCount`): 20 registros cruzando etapa, territorio y línea de producto.

---

## 2. Relaciones y medidas DAX

1. En **Modelo**, conecta `FactDeals` con `DimStage`, `DimRegion` y `DimProduct` (`*:1`).
2. Crea las medidas:

```dax
Pipeline ($) = SUM('FactDeals'[PipelineUSD])
Deals = SUM('FactDeals'[DealCount])
Avg Deal ($) = ROUND(DIVIDE(SUM('FactDeals'[PipelineUSD]), SUM('FactDeals'[DealCount])), 0)
```

---

## 3. Visuales del tablero comercial

1. **KPIs superiores:** `Pipeline ($)`, `Deals` y `Avg Deal ($)`.
2. **Embudo de conversión (Funnel):** `DimStage[StageName]` con `Pipeline ($)` para visualizar la caída entre etapas.
3. **Treemap por producto:** `DimProduct[ProductLine]` con `Pipeline ($)` para comparar el peso de cada línea.
4. **Barras por territorio:** `DimRegion[RegionName]` con `Pipeline ($)` para comparar regiones con filtrado cruzado interactivo al hacer clic en cualquier barra o etapa.
