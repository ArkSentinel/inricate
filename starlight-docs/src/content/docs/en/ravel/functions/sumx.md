---
title: SUMX
description: "Sums expression over table rows."
sidebar:
  label: SUMX
---

<p class="fn-lead">Sums expression over table rows.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Aggregation &amp; Statistical</span>
  <span class="fn-badge"><strong>Returns:</strong> Number / Decimal / BLANK</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
SUMX(Table, Expression)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>Table, Expression</td></tr>
  <tr><th>Optional</th><td>None</td></tr>
  <tr><th>Input types</th><td>Table + Scalar Expr</td></tr>
  <tr><th>Return type</th><td>Number / Decimal / BLANK</td></tr>
  <tr><th>Status</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Row-by-row extended revenue

```dax
Total Revenue =
SUMX(FactSales, FactSales[Quantity] * FactSales[UnitPrice])
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>FactSales (Quantity, UnitPrice)</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>Sum of Quantity * UnitPrice across visible rows</code></div>
</div>

Evaluates the expression in row context for every row of FactSales, then sums the results.

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>Ignores BLANK results (except MEDIANX treats BLANK as 0).</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.</td></tr>
</tbody></table>

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/model/eval_scoped/iterators.rs`
- Tests: `tests/suite/statistical_iterators.rs`

</details>
