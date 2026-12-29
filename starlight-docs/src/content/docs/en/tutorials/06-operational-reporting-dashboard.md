---
title: "06. Operational Reporting Dashboard (Call Center & SLA)"
description: Build an operational control dashboard in Decode BI with a three-table star schema, SLA and abandon-rate DAX measures, KPI cards, a column chart, an agent table, and a donut chart.
sidebar:
  label: "06. Operational Dashboard (35 min)"
---

| Level | Estimated time | Requirements | Final result |
|---|---|---|---|
| Intermediate | 35–40 min | Decode BI open; three CSV files created from the data below | A one-page operational dashboard with four KPI cards, SLA by hour, agent performance, and CSAT distribution |

**Prerequisites:** you are comfortable with relationships and `DIVIDE` (see [02. Sales Star Schema](../02-sales-star-schema/)).

**What you will build:** a contact-center control panel that answers: how many calls were answered, how long agents took, how many callers abandoned, whether we met the SLA, which agents perform best, and how customers felt.

## Dataset

Create a folder for the practice files and save these three synthetic CSVs with a text editor (use the names shown):

**`DimAgent.csv`**

```csv
AgentID,AgentName,Availability,Shift
A1,Agent A1,Available,Morning
A2,Agent A2,Available,Morning
A3,Agent A3,On Call,Afternoon
A4,Agent A4,Available,Afternoon
A5,Agent A5,Wrap-Up,Night
A6,Agent A6,Available,Night
```

**`DimQueue.csv`**

```csv
QueueID,QueueName,Priority
Q1,Enterprise Support,P1
Q2,Billing & Renewals,P2
Q3,Technical Onboarding,P2
Q4,Incident Escalations,P1
```

**`FactCalls.csv`**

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

| Table | Column | Type | Example |
|---|---|---|---|
| `FactCalls` | `CallID`, `AgentID`, `QueueID`, `HourSlot` | Text | `C01`, `A1`, `Q1`, `08:00` |
| `FactCalls` | `CallsAnswered`, `AbandonedCalls`, `HandleTimeSec`, `WaitTimeSec`, `SLAMet` | Number | `14`, `1`, `192`, `88`, `13` |
| `FactCalls` | `Sentiment` | Text | `Very Happy` |
| `DimAgent` | `AgentID`, `AgentName`, `Availability`, `Shift` | Text | `A1`, `Agent A1`, `Available`, `Morning` |
| `DimQueue` | `QueueID`, `QueueName`, `Priority` | Text | `Q1`, `Enterprise Support`, `P1` |

```mermaid
erDiagram
    DIMAGENT ||--o{ FACTCALLS : "1:N on AgentID"
    DIMQUEUE ||--o{ FACTCALLS : "1:N on QueueID"
```

## Steps

1. [Create the project and import the three tables](#step-1)
2. [Create the star-schema relationships](#step-2)
3. [Create SLA and operations measures](#step-3)
4. [Build the KPI cards and charts](#step-4)
5. [Review in Read mode and export](#step-5)

<a id="step-1"></a>
### Step 1: Create the project and import the three tables

**Goal:** load the fact and dimension tables into one project.

1. Choose **File > New Project…** (`⌘N`), name it `OperationalControl`, and click **Create**.
2. Use **Home > Get data > CSV** to import `FactCalls.csv` as `FactCalls`.
3. Repeat for `DimAgent.csv` as `DimAgent` and `DimQueue.csv` as `DimQueue`.

![Model view with three imported tables](/docs/bi/images/docs/import-data-en.webp)

*Figure 1. Import all three files with the exact table names used in the formulas below.*

**Expected result:** `FactCalls` has 12 rows; `DimAgent` has 6; `DimQueue` has 4.

**Common error / undo:** if a table is imported with the file name in lowercase, either rename/import it again or update the DAX table names to match. Remove a wrong table from **Model** before re-importing.

<a id="step-2"></a>
### Step 2: Create the star-schema relationships

**Goal:** connect calls to their agent and queue.

1. Switch to **Model** and click **Auto-detect**; verify two relationships appear. If any is missing, add it with **+ Add relationship…**.
2. Create `FactCalls[AgentID] *:1 DimAgent[AgentID]` (`Many table` `FactCalls`, `One table` `DimAgent`, column `AgentID` on both sides).
3. Create `FactCalls[QueueID] *:1 DimQueue[QueueID]` the same way.
4. If the diagram is cluttered, click **Auto layout**.

![Model diagram with FactCalls related to DimAgent and DimQueue](/docs/bi/images/docs/model-en.webp)

*Figure 2. Both relationships are active and single-direction (`*:1 (single)`).*

**Expected result:** the summary reads 3 tables, 2 relationships. Clicking either edge shows cardinality `*:1`.

**Common error / undo:** “Choose two different tables” means you selected the same table twice. Remove a duplicate edge from its Properties pane and add it again.

<a id="step-3"></a>
### Step 3: Create SLA and operations measures

**Goal:** define the five operational metrics.

In **Model**, use **New measure** for each formula (validate and save):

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

![Measure editor with the SLA Compliance % formula](/docs/bi/images/docs/measure-en.webp)

*Figure 3. `DIVIDE` protects the percentages if a filter leaves no calls in context.*

**Expected result:** with no filters: `Answered Calls` = 161, `Avg Handling (sec)` = 201.8, `Avg Wait (sec)` = 101.8, `Abandon Rate %` = 5.3, `SLA Compliance %` = 93.2.

**Common error / undo:** percentages in these formulas are multiplied by 100 so they display as 5.3 or 93.2. If your format string is `0.0%`, the visual will show 530.0%; use `0.0` for these two measures or remove the `* 100` from the formula.

<a id="step-4"></a>
### Step 4: Build the KPI cards and charts

**Goal:** lay out the control dashboard.

1. Switch to **Report** and rename the page to `Operational Control`.
2. Add four **Card** visuals: `Answered Calls`, `Avg Handling (sec)`, `Avg Wait (sec)`, and `Abandon Rate %`. Arrange them in a row at the top.
3. Add a **Clustered column chart** with **Category** `FactCalls[HourSlot]` and **Measure** `SLA Compliance %`.
4. Add a **Table** with `DimAgent[AgentName]` and the measures `Answered Calls`, `Avg Handling (sec)`, and `SLA Compliance %`.
5. Add a **Donut chart** with **Category** `FactCalls[Sentiment]` and **Measure** `Answered Calls`.
6. Click each visual and adjust its title or size from the Properties/Format controls so nothing overlaps.

![Operational dashboard with KPI cards, SLA columns, agent table, and CSAT donut](/docs/bi/images/docs/visuals-en.webp)

*Figure 4. The finished page combines top-line KPIs, hourly SLA, agent performance, and sentiment distribution.*

**Expected result:** cards show 161 / 201.8 / 101.8 / 5.3; clicking an agent row filters the SLA chart; the donut shows the split of answered calls by sentiment.

**Common error / undo:** if `Sentiment` is not offered as a category, confirm it was imported as text. If a visual shows “Not configured yet,” open its configuration from the visual menu and pick the fields again. Use **Undo** or Delete to remove a misplaced visual.

<a id="step-5"></a>
### Step 5: Review in Read mode and export

**Goal:** check the dashboard as a reader and share it.

1. Use the **Read** / **✎ Edit** toggle on the canvas toolbar to switch to **Read** mode. Click a card, bar, or table row to test cross-filtering; click empty canvas space to clear it.
2. Choose **File > Save** (`⌘S`).
3. Choose **File > Export Page as PDF…** (or **Export Page as Vector PDF…** for selectable text) and export the page. If you need the numbers in a spreadsheet, use **File > Export Workbook (XLSX)…**.

![Exported dashboard PDF preview](/docs/bi/images/docs/export-en.webp)

*Figure 5. Export the page to PDF or XLSX for sharing.*

**Expected result:** the exported PDF shows the same cards and charts; the reader view filters without editing.

**Common error / undo:** if export is disabled, make sure no inline editor has focus and that you are in Report view with a page selected. Return to **✎ Edit** to keep editing.

## Checklist: you made it

- [ ] `FactCalls` (12 rows), `DimAgent` (6 rows), and `DimQueue` (4 rows) are imported.
- [ ] Two active `*:1` relationships connect facts to dimensions.
- [ ] The five measures show 161 / 201.8 / 101.8 / 5.3 / 93.2.
- [ ] The page has four cards, an SLA column chart, an agent table, and a sentiment donut.
- [ ] The dashboard opens in Read mode and exports to PDF.

## Optional challenge

Add a **Slicer** for `DimQueue[QueueName]` and another for `DimAgent[Shift]`. Then configure interactions with **Edit interactions** so the agent table cross-filters the SLA chart. Save the layout as a second page and export a multi-page PDF.

## Next tutorial

[07. Tabular & Matrix Reporting (P&L and General Ledger)](../07-tabular-reporting/) — build a financial statement with a matrix and export vector PDF and Excel.
