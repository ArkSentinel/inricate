---
title: "06. Operational Reporting Dashboard (Call Center & SLA)"
description: "Build a complete Operational Control Dashboard step by step in Decode BI with a 3-table Star Schema, DAX SLA and abandon-rate measures, KPI cards, donut chart, and agent table."
---

An **Operational Reporting Dashboard** monitors day-to-day execution for a contact center, logistics hub, or service desk: answered volume, handling and wait times, SLA compliance, abandon rate, agent performance, and customer satisfaction (CSAT).

In this tutorial you will build this dashboard end-to-end in **Decode BI** using a **3-table Star Schema** (`FactCalls`, `DimAgent`, and `DimQueue`).

---

## 1. Operational dataset (3 tables)

Create a folder `operational_data/` and save these three CSV files:

### `DimAgent.csv` (Agent Dimension)
```csv
AgentID,AgentName,Availability,Shift
A1,Anna Cole,Available,Morning
A2,Curtis Miller,Available,Morning
A3,Karen Castillo,On Call,Afternoon
A4,Mike Novak,Available,Afternoon
A5,Elena Torres,Wrap-Up,Night
A6,David Kim,Available,Night
```

### `DimQueue.csv` (Queue Dimension)
```csv
QueueID,QueueName,Priority
Q1,Enterprise Support,P1
Q2,Billing & Renewals,P2
Q3,Technical Onboarding,P2
Q4,Incident Escalations,P1
```

### `FactCalls.csv` (Calls Fact Table)
```csv
CallID,AgentID,QueueID,HourSlot,CallsAnswered,AbandonedCalls,HandleTimeSec,WaitTimeSec,SLAMet,Sentiment
C01,A1,Q1,08:00,14,1,192,88,13,Very Happy
C02,A2,Q2,09:00,18,1,185,95,17,Happy
C03,A3,Q1,10:00,12,2,240,120,9,Neutral
C04,A4,Q3,11:00,16,0,205,102,16,Very Happy
C05,A1,Q4,12:00,11,1,210,110,10,Happy
C06,A2,Q1,13:00,15,0,178,84,15,Extremely Happy
C07,A3,Q2,14:00,13,1,225,115,11,Unhappy
C08,A4,Q4,15:00,17,1,198,98,16,Very Happy
C09,A5,Q3,16:00,9,1,215,118,8,Neutral
C10,A6,Q1,17:00,14,0,190,92,14,Happy
C11,A1,Q2,18:00,12,1,188,96,11,Extremely Happy
C12,A2,Q3,19:00,10,0,195,104,10,Very Happy
```

---

## 2. Create the project and import all 3 tables

1. Open **Decode BI** and choose **File > New Project** (`⌘N`), naming it `OperationalControl`.
2. In **Home > Get data**, choose **CSV** and import `FactCalls.csv`, `DimAgent.csv`, and `DimQueue.csv`.
3. Optionally open **Home > Transform** (`DataPrepSheet`) to verify numeric types (`CallsAnswered`, `HandleTimeSec`, `WaitTimeSec`, `SLAMet`).

---

## 3. Star Schema modeling (Model View)

1. Switch to **Model** view in the left view rail.
2. Drag directly from `FactCalls[AgentID]` onto `DimAgent[AgentID]` to create a `*:1` single-direction relationship.
3. Drag from `FactCalls[QueueID]` onto `DimQueue[QueueID]` to create the second `*:1` relationship.
4. Use the right-side **Properties** pane in Model view to configure column sorting (`Sort by Column`), data category, or storage mode (`Import`, `DirectQuery`, `Dual`).

---

## 4. Author operational DAX measures

In **Modeling > New measure**, create these five measures:

```dax
Answered Calls = SUM('FactCalls'[CallsAnswered])
```

```dax
Avg Handling (sec) = ROUND(AVERAGE('FactCalls'[HandleTimeSec]), 1)
```

```dax
Avg Wait (sec) = ROUND(AVERAGE('FactCalls'[WaitTimeSec]), 1)
```

```dax
Abandon Rate % = ROUND(DIVIDE(SUM('FactCalls'[AbandonedCalls]), SUM('FactCalls'[CallsAnswered]) + SUM('FactCalls'[AbandonedCalls])) * 100, 1)
```

```dax
SLA Compliance % = ROUND(DIVIDE(SUM('FactCalls'[SLAMet]), SUM('FactCalls'[CallsAnswered])) * 100, 1)
```

---

## 5. Assemble the Operational Reporting Dashboard

Return to **Report** view and double-click the bottom page tab to rename it `Operational Control`:

1. **Top-left KPI block (4 KPI cards):**
   - Place 4 **KPI** visuals bound to `Answered Calls` (`161`), `Avg Handling (sec)` (`201.8`), `Avg Wait (sec)` (`101.8`), and `Abandon Rate %` (`5.3`).
2. **Top-right SLA chart:**
   - Place a **Clustered Column** chart with `FactCalls[HourSlot]` on the X-axis and `SLA Compliance %` on the Y-axis.
3. **Bottom-left Agent Performance table:**
   - Place a **Table** visual with `DimAgent[AgentName]` and measures `Answered Calls`, `Avg Handling (sec)`, and `SLA Compliance %`.
4. **Bottom-right CSAT Distribution donut:**
   - Place a **Donut** chart with `FactCalls[Sentiment]` as category/legend and `Answered Calls` as value. Decode BI renders the centered **Total** inside the donut hole alongside slice percentages.

---

## 6. Operational monitoring and diagnostics

- **View / Edit toggle:** Use the **Edit / View** toggle on the canvas toolbar to switch cleanly to executive reading mode.
- **Auto Refresh (`PB-36`):** Configure periodic page refresh in **View > Auto Refresh** to keep operational counters current.
- **Performance Analyzer (`PB-86`):** Open **View > Performance Analyzer** to inspect per-visual query, cache, and render timings.
- **Export:** Export the operational report to **PDF**, **SVG**, or **Excel** from **Home > Export**.
