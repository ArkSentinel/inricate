---
title: DIVIDE
description: "Safe division returning BLANK or AlternateResult when Denominator is zero or BLANK."
sidebar:
  label: DIVIDE
---

<p class="fn-lead">Safe division returning BLANK or AlternateResult when Denominator is zero or BLANK.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Math</span>
  <span class="fn-badge"><strong>Returns:</strong> Number / Decimal / BLANK</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
DIVIDE(Numerator, Denominator[, AlternateResult])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>Numerator, Denominator</td></tr>
  <tr><th>Optional</th><td>AlternateResult</td></tr>
  <tr><th>Input types</th><td>Number / Decimal</td></tr>
  <tr><th>Return type</th><td>Number / Decimal / BLANK</td></tr>
  <tr><th>Status</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Safe ratio without divide-by-zero errors

```dax
Gross Margin % =
DIVIDE([Gross Profit], [Revenue], 0)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>Gross Profit = 240, Revenue = 800</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>0.30</code></div>
</div>

Returns the alternate result (0) instead of throwing an error when Revenue is 0 or BLANK.

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>BLANK numerator returns BLANK even if denominator is 0; BLANK denominator returns BLANK or AlternateResult.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.</td></tr>
</tbody></table>

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:557`
- Tests: `tests/suite/divide.rs`

</details>
