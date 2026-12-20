---
title: FIXED
description: "Rounds Number to Decimals (default 2) and returns formatted text."
sidebar:
  label: FIXED
---

<p class="fn-lead">Rounds Number to Decimals (default 2) and returns formatted text.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Text</span>
  <span class="fn-badge"><strong>Returns:</strong> Text</span>
  <span class="fn-badge fn-badge--warn">KNOWN_DIVERGENCE</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
FIXED(Number[, Decimals][, NoCommas])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>Number</td></tr>
  <tr><th>Optional</th><td>Decimals, NoCommas</td></tr>
  <tr><th>Input types</th><td>Number / Decimal</td></tr>
  <tr><th>Return type</th><td>Text</td></tr>
  <tr><th>Status</th><td><code>KNOWN_DIVERGENCE</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Basic example

```dax
FIXED(1234.567, 2)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>1234.567, 2</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>&quot;1,234.57&quot;</code></div>
</div>

### Practical example

```dax
FIXED(1234.5, 1, TRUE())
```

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>BLANK Number renders as &quot;0.00&quot; (with default decimals).</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>Uses fixed en-US separators.</td></tr>
</tbody></table>

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:471, src/runtime/text.rs:374`
- Tests: `tests/suite/fixed.rs`

</details>
