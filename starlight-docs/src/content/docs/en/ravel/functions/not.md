---
title: NOT
description: "Inverts a logical value from TRUE to FALSE or FALSE to TRUE."
sidebar:
  label: NOT
---

<p class="fn-lead">Inverts a logical value from TRUE to FALSE or FALSE to TRUE.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Logical</span>
  <span class="fn-badge"><strong>Returns:</strong> Boolean</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
NOT(Logical)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>Logical</td></tr>
  <tr><th>Optional</th><td>None</td></tr>
  <tr><th>Input types</th><td>Boolean / Numeric</td></tr>
  <tr><th>Return type</th><td>Boolean</td></tr>
  <tr><th>Status</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Basic example

```dax
NOT(FALSE())
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>Logical=FALSE</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>TRUE</code></div>
</div>

### Practical example

```dax
NOT(ISBLANK(Sales[Discount]))
```

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>BLANK coerces to FALSE, so NOT(BLANK()) returns TRUE.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.</td></tr>
</tbody></table>

## Related functions

[`AND`](../and/), [`OR`](../or/)

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:534, src/runtime/logic.rs:70`
- Tests: `tests/suite/coercion_semantics.rs`

</details>
