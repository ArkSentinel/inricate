---
title: COMBINEVALUES
description: "Joins two or more expressions using a literal Delimiter."
sidebar:
  label: COMBINEVALUES
---

<p class="fn-lead">Joins two or more expressions using a literal Delimiter.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Text</span>
  <span class="fn-badge"><strong>Returns:</strong> Text</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
COMBINEVALUES(Delimiter, Expr1, Expr2[, ...])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>Delimiter, Expr1, Expr2</td></tr>
  <tr><th>Optional</th><td>...</td></tr>
  <tr><th>Input types</th><td>Text + Any (&gt;=3 args)</td></tr>
  <tr><th>Return type</th><td>Text</td></tr>
  <tr><th>Status</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Basic example

```dax
COMBINEVALUES("-", "2025", "01", "15")
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>&quot;-&quot;, &quot;2025&quot;, &quot;01&quot;, &quot;15&quot;</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>&quot;2025-01-15&quot;</code></div>
</div>

### Practical example

```dax
COMBINEVALUES(" / ", [Segment], [Country])
```

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>BLANK expressions become empty text.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.</td></tr>
</tbody></table>

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:473, src/runtime/text.rs:429`
- Tests: `tests/suite/combinevalues.rs`

</details>
