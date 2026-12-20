---
title: DATE
description: "Constructs a native Date value (1900-03-01..9999-12-31) with DAX short-year mapping (0-49 -> 2000s, 50-99 -> 1900s) and positive overflow normalization."
sidebar:
  label: DATE
---

<p class="fn-lead">Constructs a native Date value (1900-03-01..9999-12-31) with DAX short-year mapping (0-49 -&gt; 2000s, 50-99 -&gt; 1900s) and positive overflow normalization.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Date &amp; Time</span>
  <span class="fn-badge"><strong>Returns:</strong> Date</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
DATE(Year, Month, Day)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>Year, Month, Day</td></tr>
  <tr><th>Optional</th><td>None</td></tr>
  <tr><th>Input types</th><td>Number</td></tr>
  <tr><th>Return type</th><td>Date</td></tr>
  <tr><th>Status</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Basic example

```dax
YEAR(DATE(2025, 3, 15))
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>2025, 3, 15</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>2025-03-15</code></div>
</div>

### Practical example

```dax
DATE(2025, 13, 1)
```

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>BLANK components coerce to 0.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.</td></tr>
</tbody></table>

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:498, src/runtime/datetime/calls.rs:148`
- Tests: `tests/suite/date_function.rs`

</details>
