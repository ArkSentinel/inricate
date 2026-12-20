---
title: DATEVALUE
description: "Parses an ISO YYYY-MM-DD[THH:MM:SS] date string to a Date at midnight."
sidebar:
  label: DATEVALUE
---

<p class="fn-lead">Parses an ISO YYYY-MM-DD[THH:MM:SS] date string to a Date at midnight.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Date &amp; Time</span>
  <span class="fn-badge"><strong>Returns:</strong> Date</span>
  <span class="fn-badge fn-badge--warn">KNOWN_DIVERGENCE</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
DATEVALUE(DateText)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>DateText</td></tr>
  <tr><th>Optional</th><td>None</td></tr>
  <tr><th>Input types</th><td>ISO Text</td></tr>
  <tr><th>Return type</th><td>Date</td></tr>
  <tr><th>Status</th><td><code>KNOWN_DIVERGENCE</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Basic example

```dax
YEAR(DATEVALUE("2025-04-10"))
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>&quot;2025-04-10&quot;</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>2025-04-10</code></div>
</div>

### Practical example

```dax
DATEVALUE("2025-04-10")
```

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>BLANK returns BLANK.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>ISO format only; no regional date strings.</td></tr>
</tbody></table>

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:492`
- Tests: `tests/suite/datevalue.rs`

</details>
