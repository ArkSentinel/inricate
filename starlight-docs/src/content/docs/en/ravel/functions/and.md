---
title: AND
description: "Checks whether both arguments are TRUE and returns TRUE or FALSE."
sidebar:
  label: AND
---

<p class="fn-lead">Checks whether both arguments are TRUE and returns TRUE or FALSE.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Logical</span>
  <span class="fn-badge"><strong>Returns:</strong> Boolean</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
AND(Logical1, Logical2)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>Logical1, Logical2</td></tr>
  <tr><th>Optional</th><td>None</td></tr>
  <tr><th>Input types</th><td>Boolean / Numeric</td></tr>
  <tr><th>Return type</th><td>Boolean</td></tr>
  <tr><th>Status</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Basic example

```dax
AND(TRUE(), FALSE())
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>Logical1=TRUE, Logical2=FALSE</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>FALSE</code></div>
</div>

### Practical example

```dax
AND(Sales[Quantity] > 0, Sales[Amount] > 100)
```

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>BLANK coerces to FALSE.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>Eagerly evaluates both arguments in Ravel.</td></tr>
</tbody></table>

## Related functions

[`OR`](../or/), [`NOT`](../not/)

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:532, src/runtime/logic.rs:58`
- Tests: `tests/suite/coercion_semantics.rs`

</details>
