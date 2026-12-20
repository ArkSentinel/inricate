---
title: CORREL
description: "Pearson correlation coefficient (Ravel extension, ADR 0012)."
sidebar:
  label: CORREL
---

<p class="fn-lead">Pearson correlation coefficient (Ravel extension, ADR 0012).</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Aggregation &amp; Statistical</span>
  <span class="fn-badge"><strong>Returns:</strong> Number</span>
  <span class="fn-badge fn-badge--local">RAVEL_EXTENSION</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
CORREL(Table[X], Table[Y])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>Table[X], Table[Y]</td></tr>
  <tr><th>Optional</th><td>None</td></tr>
  <tr><th>Input types</th><td>Two numeric columns of same table</td></tr>
  <tr><th>Return type</th><td>Number</td></tr>
  <tr><th>Status</th><td><code>RAVEL_EXTENSION</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Basic example

```dax
CORREL(Sales[Quantity], Sales[Amount])
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>Same-table X, Y</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>Number in [-1, 1]</code></div>
</div>

### Practical example

```dax
CORREL(Financial[UnitsSold], Financial[Profit])
```

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>Drops pairs with BLANK on either side.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>Ravel-specific extension; not a standard DAX function.</td></tr>
</tbody></table>

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/model/eval_scoped/aggregates.rs:25,361`
- Tests: `tests/suite/correl.rs`

</details>
