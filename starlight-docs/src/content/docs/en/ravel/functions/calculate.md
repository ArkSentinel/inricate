---
title: CALCULATE
description: "Evaluates Expression in a modified filter context and transitions row context."
sidebar:
  label: CALCULATE
---

<p class="fn-lead">Evaluates Expression in a modified filter context and transitions row context.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Filter &amp; Context</span>
  <span class="fn-badge"><strong>Returns:</strong> Scalar or Table</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
CALCULATE(Expression[, Filter1, ...])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>Expression, Filter1, ...</td></tr>
  <tr><th>Optional</th><td>None</td></tr>
  <tr><th>Input types</th><td>Model / Table / Column</td></tr>
  <tr><th>Return type</th><td>Scalar or Table</td></tr>
  <tr><th>Status</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Filter override on a single measure

```dax
West Region Sales =
CALCULATE(
    SUM(FactSales[Amount]),
    DimStore[Region] = "West"
)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>FactSales filtered by any active slicer</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>Sum of Amount restricted to West region</code></div>
</div>

Replaces any existing filter on DimStore[Region] while preserving other active filters.

### Share of total revenue

```dax
Revenue Share % =
DIVIDE(
    SUM(FactSales[Amount]),
    CALCULATE(SUM(FactSales[Amount]), ALL(DimProduct))
)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>Active filter on DimProduct[Category]</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>Category revenue / all-product revenue</code></div>
</div>

ALL(DimProduct) removes product filters inside CALCULATE to compute the denominator.

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>See Ravel evaluation model semantics for BLANK handling.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.</td></tr>
</tbody></table>

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/model/eval_scoped.rs:547`
- Tests: `tests/suite/dax_scenarios.rs`

</details>
