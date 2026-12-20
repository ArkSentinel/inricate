---
title: COALESCE
description: "Returns the first expression that does not evaluate to BLANK, or BLANK if all are BLANK."
sidebar:
  label: COALESCE
---

<p class="fn-lead">Returns the first expression that does not evaluate to BLANK, or BLANK if all are BLANK.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Logical</span>
  <span class="fn-badge"><strong>Returns:</strong> Any</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
COALESCE(Expr1, Expr2[, ...])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>Expr1, Expr2</td></tr>
  <tr><th>Optional</th><td>...</td></tr>
  <tr><th>Input types</th><td>Any (&gt;=2 args)</td></tr>
  <tr><th>Return type</th><td>Any</td></tr>
  <tr><th>Status</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Fallback to zero when BLANK

```dax
Orders Safe =
COALESCE([Total Orders], 0)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>Total Orders = BLANK()</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>0</code></div>
</div>

Returns the first non-BLANK expression from left to right.

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>Skips BLANK values until a non-BLANK value is found.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.</td></tr>
</tbody></table>

## Related functions

[`BLANK`](../blank/), [`IF`](../if/)

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:465, src/runtime/logic.rs:146`
- Tests: `tests/suite/coalesce.rs`

</details>
