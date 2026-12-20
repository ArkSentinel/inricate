---
title: TIMEVALUE
description: "Parses a 24-hour ISO time string into a DateTime fraction."
sidebar:
  label: TIMEVALUE
---

<p class="fn-lead">Parses a 24-hour ISO time string into a DateTime fraction.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Date &amp; Time</span>
  <span class="fn-badge"><strong>Returns:</strong> DateTime</span>
  <span class="fn-badge fn-badge--warn">KNOWN_DIVERGENCE</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
TIMEVALUE(TimeText)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>TimeText</td></tr>
  <tr><th>Optional</th><td>None</td></tr>
  <tr><th>Input types</th><td>ISO Time Text</td></tr>
  <tr><th>Return type</th><td>DateTime</td></tr>
  <tr><th>Status</th><td><code>KNOWN_DIVERGENCE</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Basic example

```dax
HOUR(TIMEVALUE("14:30:00"))
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>&quot;14:30:00&quot;</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>14:30:00</code></div>
</div>

### Practical example

```dax
TIMEVALUE("14:30:00")
```

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>BLANK returns BLANK.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>ISO 24h time only.</td></tr>
</tbody></table>

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:493`
- Tests: `tests/suite/timevalue.rs`

</details>
