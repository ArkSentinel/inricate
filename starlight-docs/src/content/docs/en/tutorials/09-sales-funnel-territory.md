---
title: "09. Sales Pipeline, Funnel & Territory Analytics"
description: Build a commercial pipeline dashboard in Decode BI with a four-table star schema, a conversion funnel, a product treemap, territory bars, and cross-filtering.
sidebar:
  label: "09. Sales Funnel & Territories (25 min)"
---

| Level | Estimated time | Requirements | Final result |
|---|---|---|---|
| Intermediate | 25 min | Decode BI open; four CSV files created from the data below | A commercial dashboard with pipeline KPIs, a stage funnel, a product treemap, and territory bars that cross-filter each other |

**Prerequisites:** relationships and `DIVIDE` measures (see [02. Sales Star Schema](../02-sales-star-schema/)).

**What you will build:** a pipeline view for a sales team that shows total pipeline and deal count, how value drops through the five funnel stages, which product lines carry the most pipeline, and how regions compare.

## Dataset

Create one folder and save these four synthetic CSVs:

**`DimStage.csv`**

```csv
StageID,StageName,StageOrder
S1,Qualified Leads,1
S2,Discovery Call,2
S3,Technical Demo,3
S4,Proposal Sent,4
S5,Closed Won,5
```

**`DimRegion.csv`**

```csv
RegionID,RegionName,Manager
R1,North America,AMER
R2,Europe (EMEA),EMEA
R3,Latin America,LATAM
R4,Asia Pacific,APAC
```

**`DimProduct.csv`**

```csv
ProductID,ProductLine
P1,Decode BI Enterprise
P2,Ravel Engine SDK
P3,ETL DataFusion Pro
```

**`FactDeals.csv`**

```csv
DealID,StageID,RegionID,ProductID,PipelineUSD,DealCount
D01,S1,R1,P1,120000,4
D02,S1,R2,P2,60000,3
D03,S1,R3,P3,30000,2
D04,S2,R1,P2,85000,3
D05,S2,R2,P1,95000,3
D06,S2,R4,P3,40000,2
D07,S3,R1,P1,150000,3
D08,S3,R3,P2,55000,2
D09,S3,R2,P3,65000,2
D10,S4,R1,P3,50000,2
D11,S4,R4,P1,110000,2
D12,S4,R3,P1,45000,1
D13,S5,R1,P1,220000,3
D14,S5,R2,P2,90000,3
D15,S5,R4,P3,70000,2
```

| Table | Column | Type | Example |
|---|---|---|---|
| `FactDeals` | `DealID`, `StageID`, `RegionID`, `ProductID` | Text | `D01`, `S1`, `R1`, `P1` |
| `FactDeals` | `PipelineUSD`, `DealCount` | Number | `120000`, `4` |
| `DimStage` | `StageID`, `StageName`, `StageOrder` | Text / Number | `S1`, `Qualified Leads`, `1` |
| `DimRegion` | `RegionID`, `RegionName`, `Manager` | Text | `R1`, `North America`, `AMER` |
| `DimProduct` | `ProductID`, `ProductLine` | Text | `P1`, `Decode BI Enterprise` |

```mermaid
erDiagram
    DIMSTAGE ||--o{ FACTDEALS : "1:N on StageID"
    DIMREGION ||--o{ FACTDEALS : "1:N on RegionID"
    DIMPRODUCT ||--o{ FACTDEALS : "1:N on ProductID"
```

## Steps

1. [Create the project and import the four tables](#step-1)
2. [Create the three relationships](#step-2)
3. [Create pipeline measures](#step-3)
4. [Build the funnel, treemap, and territory bars](#step-4)
5. [Test cross-filtering and save](#step-5)

<a id="step-1"></a>
### Step 1: Create the project and import the four tables

**Goal:** load the deal fact table and its three dimensions.

1. Choose **File > New Project…** (`⌘N`), name it `SalesPipeline`, and click **Create**.
2. Use **Home > Get data > CSV** to import `FactDeals.csv` as `FactDeals`, `DimStage.csv` as `DimStage`, `DimRegion.csv` as `DimRegion`, and `DimProduct.csv` as `DimProduct`.

**Expected result:** `FactDeals` has 15 rows, `DimStage` 5, `DimRegion` 4, and `DimProduct` 3.

**Common error / undo:** do not name the dimension `Products`—it would collide with the product table from tutorial 02 if you mix projects. Keep the exact name `DimProduct`. Remove a misnamed table from **Model** and re-import.

<a id="step-2"></a>
### Step 2: Create the three relationships

**Goal:** connect every deal to its stage, region, and product line.

1. In **Model**, click **Auto-detect** and check the three relationships, or add them with **+ Add relationship…**:
   - `FactDeals[StageID] *:1 DimStage[StageID]`
   - `FactDeals[RegionID] *:1 DimRegion[RegionID]`
   - `FactDeals[ProductID] *:1 DimProduct[ProductID]`
2. Verify all three edges are active and single-direction.

![Model diagram with FactDeals related to three dimensions](/docs/bi/images/docs/model-en.webp)

*Figure 1. The star schema has one fact table and three active `*:1` relationships.*

**Expected result:** 4 tables, 3 relationships, 0 measures.

**Common error / undo:** if a relationship is created between two dimension tables by mistake, click that line and use **Remove relationship**, then add the correct edge from `FactDeals`.

<a id="step-3"></a>
### Step 3: Create pipeline measures

**Goal:** calculate pipeline value, deal volume, and average deal size.

In **Model**, create these measures with **New measure**:

```dax
Pipeline ($) = SUM('FactDeals'[PipelineUSD])
```

```dax
Deals = SUM('FactDeals'[DealCount])
```

```dax
Avg Deal ($) = ROUND(DIVIDE(SUM('FactDeals'[PipelineUSD]), SUM('FactDeals'[DealCount])), 0)
```

Use `#,##0` for all three measures.

**Expected result:** with no filters, `Pipeline ($)` = 1,285,000, `Deals` = 37, and `Avg Deal ($)` = 34,730.

**Common error / undo:** if `Avg Deal ($)` returns an error or blank, check that both `PipelineUSD` and `DealCount` are numeric. A zero or blank denominator is handled safely by `DIVIDE`.

<a id="step-4"></a>
### Step 4: Build the funnel, treemap, and territory bars

**Goal:** assemble the commercial dashboard.

1. Switch to **Report** and rename the page to `Sales Pipeline`.
2. Add three **Card** visuals at the top: `Pipeline ($)`, `Deals`, and `Avg Deal ($)`.
3. Add a **Funnel chart** with **Stage** `DimStage[StageName]` and **Measure** `Pipeline ($)`.
4. Add a **Treemap** with **Category** `DimProduct[ProductLine]` and **Measure** `Pipeline ($)`.
5. Add a **Clustered bar chart** with **Category** `DimRegion[RegionName]` and **Measure** `Pipeline ($)`.
6. Add a **Slicer** on `DimStage[StageName]` and arrange the visuals on a single canvas.

![Sales pipeline dashboard with KPIs, funnel, treemap, and region bars](/docs/bi/images/docs/visuals-en.webp)

*Figure 2. The dashboard shows the funnel on the left, product mix in the treemap, and regional comparison in the bars.*

**Expected result:** the cards show 1,285,000 / 37 / 34,730. Stage values are Qualified Leads 210,000; Discovery Call 220,000; Technical Demo 270,000; Proposal Sent 205,000; Closed Won 380,000. Product lines: Enterprise 740,000, Ravel SDK 290,000, ETL Pro 255,000. Regions: North America 620,000, Europe (EMEA) 310,000, Latin America 130,000, Asia Pacific 220,000.

**Common error / undo:** if a funnel appears empty, confirm the stage column is `DimStage[StageName]` (text) and the measure is `Pipeline ($)`. Remove and re-place a visual if it stays “Not configured yet.”

<a id="step-5"></a>
### Step 5: Test cross-filtering and save

**Goal:** verify interactivity and persist the project.

1. In **Read** mode (use the **Read** / **✎ Edit** toggle), click a region bar such as **Europe (EMEA)** and verify that the funnel, treemap, cards, and slicer recompute to that region's pipeline.
2. Use **Edit interactions** in **✎ Edit** mode if you want a visual to cross-highlight instead of cross-filter, or set it to **None**.
3. Save the project with **File > Save** (`⌘S`).
4. Export the page with **File > Export Page as Vector PDF…** for a shareable copy.

**Expected result:** clicking **Europe (EMEA)** leaves `Pipeline ($)` at 310,000 and updates the funnel and treemap. Clearing the click restores 1,285,000.

**Common error / undo:** if clicking a bar does nothing, open **Edit interactions** and check that the target visuals use **Cross-filter** or **Cross-highlight** instead of **None**. If a visual ignores the slicer, check that the slicer column is from a table related to `FactDeals`.

## Checklist: you made it

- [ ] `FactDeals`, `DimStage`, `DimRegion`, and `DimProduct` are imported with exact names.
- [ ] Three active `*:1` relationships connect the fact table to each dimension.
- [ ] The three measures return 1,285,000 / 37 / 34,730.
- [ ] The page has three cards, a funnel, a treemap, region bars, and a stage slicer.
- [ ] Cross-filtering works and the page exports to Vector PDF.

## Optional challenge

Add a `Win Rate %` measure: `DIVIDE(CALCULATE([Pipeline ($)], 'DimStage'[StageName] = "Closed Won"), [Pipeline ($)])` and display it as a card. Then create a **Matrix** with `DimRegion[RegionName]` on rows and `Pipeline ($)`, `Deals`, and `Avg Deal ($)` as values to compare territories numerically.

## Where to go next

You have completed the guided tutorial track. Return to the [Tutorials overview](../) to revisit any tutorial, or explore the [Developer Reference](../../developers/) if you want to automate projects with the CLI and MCP tools.
