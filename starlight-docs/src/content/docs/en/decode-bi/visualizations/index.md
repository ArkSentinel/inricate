---
title: Visualizations
description: "Guide to the visual types available in Decode BI and when to use each one."
sidebar:
  label: Overview
---

Decode BI includes the visuals you need to build a complete report without leaving the app. They share formatting (title, colors, labels, legend, axes), cross-filtering, and export.

## Choose a visual by the question you want to answer

| I want to… | Use | Notes |
|---|---|---|
| See a key figure and its target | [KPI card](./kpi/) | Shows the main value, target comparison, and monthly trend when configured. |
| See how something changes over time | [Line](./line/) or [Area](./area/) | Ideal for months, quarters, or years. |
| Compare categories | [Bar](./bar/) or [Column](./bar/) | Can be sorted by value; colors by category. |
| See parts of a whole | [Donut](./donut/), [Pie](./pie/), [Funnel](./funnel/), or [Treemap](./treemap/) | For a few categories; avoid too many slices. |
| See numeric detail | [Table](./table/) or [Matrix](./matrix/) | Matrix supports hierarchies and subtotals. |
| See trend and comparison | [Stacked bar](./stacked-bar/), [Stacked column](./stacked-column/), or [Combo dual axis](./combo-dual-axis/) | Useful for margin, volume, and target. |
| See distribution | [Histogram](./histogram/) or [Box plot](./boxplot/) | Summarizes spread and outliers. |
| See cumulative contribution | [Waterfall](./waterfall/) | Breaks down positive and negative changes. |
| See relationship between two measures | [Scatter](./scatter/) | Two measures per point. |
| See geographic location | [Map](./map/) | Requires a GeoJSON asset in the project. |
| See compact detail | [Sparkline](./sparkline/) or [Small multiples](./small-multiples/) | Compact trends by category. |
| Filter the page | [Slicer](./slicer/) | Click on macOS; tap on iPad. Cmd/Ctrl+click for multi-select. |
| Add text, titles, or shapes | [Text](./text/), [Shape](./shape/), [Image](./image/), or [Button](./button/) | Static elements for context or navigation. |
| See a value against a range | [Gauge](./gauge/) | One value with minimum, maximum, and target. |

## Design tips

- **One idea per visual:** if it needs two titles to make sense, it is probably two visuals.
- **Few colors:** use color to highlight what matters, not to decorate. Decode BI themes apply accessible colors.
- **Clear labels:** turn data labels on when the exact value matters; turn the legend off when each bar already has its category.
- **Contextual titles:** “Monthly revenue · 2026” reads better than “Chart 1”.
- **Visible filters:** place slicers on the left and test the page with different filters before sharing it.

## Formatting and accessibility

- Choose a light or dark theme with enough contrast for text and series.
- Do not rely on color alone: pair it with labels, icons, or text (for example “+2.4%”).
- Keep labels and axes at a legible size; avoid overcrowding a page.

Each visual page describes its properties and available options.
