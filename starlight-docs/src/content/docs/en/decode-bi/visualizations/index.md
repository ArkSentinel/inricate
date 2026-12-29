---
title: Visualizations
description: How to add, bind, format and interact with visuals in Decode BI — field wells, formatting, analytics overlays, and a table of the 27 visual types with the question each answers and its minimum fields.
sidebar:
  label: Visualizations
  order: 7
---

Visuals are the building blocks of a report page. Each one answers a specific question about your data. This page explains how to place a visual, bind fields, format it, and choose the right type; each visual has its own reference page linked from the table at the end.

## Add a visual

1. Open the **Report** view (`Cmd+1`).
2. Click **Add Visual** in the toolbar, choose **Add > Add Visual** (`Option+Cmd+N`), or click **New visual** in the ribbon. The **Add visual** sheet opens.
3. Pick a **category** on the left — **Comparison**, **Trend & Combo**, **Composition**, **Distribution**, **KPI & Tables**, or **Advanced & Map** — then click a visual in the gallery. Below it you see a description of the visual.
4. In **Fields**, choose the required data:
   - **Category** (or **Stage** for a funnel, **Along** for a sparkline) — the column that groups the values.
   - **Values** — one or more measures (some visuals use **Value 1**, **Value 2**, **Target**, **Second measure** or **Rows** / **Columns** for a matrix).
   - **Legend** — optionally split a measure by a second column. Not every visual supports a legend; you cannot combine a legend with several measures.
5. Click **Place visual**. Drag it on the page to move it, drag its edges to resize it, and use **Canvas > Align**, **Distribute** and **Order** to arrange it.

You can also change an existing visual: select it and edit its fields in the **Visualizations** pane under the **Build visual** tab, or right-click it for **Duplicate Visual**, **Delete Visual**, **Group**, **Ungroup** and sorting options on tables and matrices.

![Visualizations pane with the Build visual tab and the field wells X-axis / Category, Y-axis / Values and Legend / Series](/docs/bi/images/docs/visuals-en.webp)

## Field wells

| Well | Also shown as | What to put there |
|---|---|---|
| **X-axis / Category** | **Category**, **Stage**, **Group by** | A text or date column that defines the groups on the axis or rows |
| **Y-axis / Values** | **Values**, **Value 1**, **Value 2**, **Measure** | One or more measures to plot or summarise |
| **Legend / Series** | **Legend** | Optional second grouping column that splits a measure into series |

If a visual needs two measures (for example **Scatter chart**, **Combo (dual axis)** or **Gauge** with a target), the sheet shows **Value 2**, **Second measure** or **Target**. A **Slicer** needs one column and no measure. Static elements (**Text**, **Shape**, **Image**, **Button**, **Page navigator**) need no fields.

## Format a visual

Select a visual and open the **Visualizations** pane on the right:

- **Format** tab — title, legend, data labels, axes, series colours, conditional formatting, card background, border, number and date formats, and more. Use **Filter properties** to find a setting. Some sections only appear for compatible visuals.
- **Analytics** tab — overlays for **Line chart** and **Scatter chart**: **Forecast** (horizon 1–12, confidence band 90/95/99%), **Anomalies** (threshold), **Measure line** and statistical summaries. Other visual types show a hint that overlays are only available on line and scatter visuals.
- **Data labels** — toggle with **Show data labels**; choose **Label content** (Value, Percentage of total, Category, Series) and position where available.
- **Conditional formatting** — add rules (threshold, colour scale or icon set) for a target measure with **Add rule**; remove them with **Clear rules**.
- **Drill hierarchy** — enable drill on a categorical visual, configure two or more ordered columns in **Configure Drill Hierarchy…**, then use drill down, drill up and reset.
- **Custom tooltip** — add a title and extra fields, then **Apply tooltip**.
- **Table and matrix options** — **Table layout**, column widths, **Wrap text**, **Frozen header**, **Values on rows (P&L)**, **Accounting negatives** and IBCS presets.
- **Report theme** — choose a preset in **View > Report Theme** (for example **Decode BI Default**, **Editorial Light (Aurora)**, **Deep Executive (Indigo)**) or **Import Theme…** / **Export Theme…** for Power BI-compatible theme files. Theme scope can be the whole report, one page or one visual.

## Choose the right visual

Use this table to pick a visual by the question you want to answer. The 27 documented types are listed; the **Add visual** gallery also offers variants such as clustered and 100% stacked bars and columns, 100% stacked area, multi-row card, ribbon chart, decomposition tree and key influencers.

| Visual (EN / ES) | Question it answers | Minimum fields | Reference |
|---|---|---|---|
| Table / Tabla | What are the exact rows and values? | 1 column + 1+ measures | [Table](table/) |
| Card / Tarjeta | What is the single headline number? | 0 columns + 1 measure (first shown) | [Card (KPI)](kpi/) |
| Bar chart / Gráfico de barras | How do categories compare? | 1–2 columns + 1+ measures | [Bar chart](bar/) |
| Line chart / Gráfico de líneas | How does a value change over an ordered axis? | 1 column + 1+ measures | [Line chart](line/) |
| Area chart / Gráfico de área | What is the trend and the volume behind it? | 1 column + 1+ measures | [Area chart](area/) |
| Matrix / Matriz | How do values break down by rows and columns? | 1–2 columns + 1+ measures (1 with two keys) | [Matrix](matrix/) |
| Scatter chart / Gráfico de dispersión | Do two measures correlate? | 1 column + exactly 2 measures | [Scatter chart](scatter/) |
| Slicer / Segmentador | Which values should filter the page? | 1 column + 0 measures | [Slicer](slicer/) |
| Histogram / Histograma | How are values distributed across bins? | 1 column + 1+ measures (first binned) | [Histogram](histogram/) |
| Boxplot / Diagrama de caja | What are the quartiles, median and spread? | 1 column + 1+ measures (first summarised) | [Boxplot](boxplot/) |
| Waterfall chart / Gráfico de cascada | Which positive and negative contributions build the total? | 1 column + 1+ measures | [Waterfall chart](waterfall/) |
| Treemap / Mapa de árbol | How does a total split into nested categories? | 1–2 columns + 1+ measures | [Treemap](treemap/) |
| Stacked bar chart / Gráfico de barras apiladas | What are the part-to-whole totals horizontally? | 1–2 columns + 1+ measures | [Stacked bar chart](stacked-bar/) |
| Stacked column chart / Gráfico de columnas apiladas | What are the part-to-whole totals vertically? | 1–2 columns + 1+ measures | [Stacked column chart](stacked-column/) |
| Combo (dual axis) / Combinado (doble eje) | How do two measures with different scales move together? | 1 column + 1+ measures (2 recommended) | [Combo (dual axis)](combo-dual-axis/) |
| Pie chart / Gráfico circular | How does one total divide into slices? | 1 column + 1+ measures | [Pie chart](pie/) |
| Donut chart / Gráfico de dona | How does one total divide into ring slices? | 1 column + 1+ measures | [Donut chart](donut/) |
| Gauge / Indicador | How close is a value to its target? | 0 columns + 1+ measures (up to 2 used) | [Gauge](gauge/) |
| Funnel chart / Gráfico de embudo | How do sequential stages drop off? | 1 column + 1+ measures | [Funnel chart](funnel/) |
| Sparkline / Minigráfico | What is the compact trend for each category? | exactly 2 columns + 1 measure | [Sparkline](sparkline/) |
| Small multiples / Múltiplos pequeños | How does the trend compare across groups? | 2 columns + 1 measure | [Small multiples](small-multiples/) |
| Map / Mapa | Where are the values geographically? | 1 column + 1 measure | [Map](map/) |
| Text / Texto | What static heading or note should the page show? | none | [Text](text/) |
| Shape / Forma | What static visual element should decorate the page? | none | [Shape](shape/) |
| Image / Imagen | What static image should the page show? | none | [Image](image/) |
| Button / Botón | What static action control should the page show? | none | [Button](button/) |
| Page navigator / Navegador de páginas | How does the reader move between pages? | none | [Page navigator](page-navigator/) |

## Special visuals

- **Map** — choose a drawing mode (**Choropleth**, **Outline** or **Bubble (latitude/longitude)**). For a choropleth, import a local GeoJSON **Geometry asset** with **Import GeoJSON…** and name the **Feature property** that matches your grouping column. For bubbles, choose latitude and longitude columns; place names are not geocoded offline. A world map is embedded for offline use.
- **Slicer** — bind one column and click values to filter the page; see [Filters and Interactions](../filtering-interactions/).
- **Analytics overlays** — only on **Line chart** and **Scatter chart**; see the [Line chart](line/) and [Scatter chart](scatter/) pages.
- **Declarative visuals** — **Data > Declarative Visual Editor...** and the **Vega-Lite** / **Map 110m** tiles in the Visualizations pane offer declarative Vega-Lite specs and the embedded 110m world map.

## Common messages

| Message | Cause | What to do |
|---|---|---|
| “Choose a measure first.” | A visual needs a measure | Create one in the sidebar and select it |
| “Choose a grouping column for a categorical visual.” | Category is empty | Pick a column for **Category** |
| “A scatter chart needs two measures.” | Scatter with fewer than two values | Add two measures |
| “The legend column must differ from the category.” | Same column used for legend and category | Choose a different legend column |
| “Use one measure or a legend column, not both.” | Several measures combined with a legend | Use one measure with a legend, or several measures without it |
| “Choose at most N measures for this visual.” | Too many values for the visual type | Remove extra measures or change the visual type |
| “There is no page to place on.” | No page exists | Add a page with **File > New Page…** |
| “Visuals can only be pasted onto the page they were copied from.” | Pasting a visual on another page | Duplicate or add the visual on the target page instead |
| “Select at least two visuals to group them.” | Group with fewer than two selected | Select two or more visuals |
| “An analytics overlay is only available on line and scatter visuals.” | Analytics applied to another kind | Use a line or scatter chart |

## Next steps

- [Filters and Interactions](../filtering-interactions/)
- [Semantic Model and DAX Measures](../semantic-modeling/)
- [Exporting and Printing](../exporting/)
- [Tutorials](../../tutorials/)
