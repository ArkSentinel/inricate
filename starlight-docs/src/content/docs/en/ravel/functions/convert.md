---
title: CONVERT
description: "Converts Expression to BOOLEAN/LOGICAL, DOUBLE, INTEGER/INT64, STRING/TEXT, CURRENCY/DECIMAL, or DATETIME."
sidebar:
  label: CONVERT
---

<p class="fn-lead">Converts Expression to BOOLEAN/LOGICAL, DOUBLE, INTEGER/INT64, STRING/TEXT, CURRENCY/DECIMAL, or DATETIME.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Conversion</span>
  <span class="fn-badge"><strong>Returns:</strong> Target Datatype</span>
  <span class="fn-badge fn-badge--warn">KNOWN_DIVERGENCE</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
CONVERT(Expression, Datatype)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>Expression, Datatype</td></tr>
  <tr><th>Optional</th><td>None</td></tr>
  <tr><th>Input types</th><td>Any + unquoted Datatype token</td></tr>
  <tr><th>Return type</th><td>Target Datatype</td></tr>
  <tr><th>Status</th><td><code>KNOWN_DIVERGENCE</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Basic example

```dax
CONVERT("42.5", DOUBLE)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>&quot;42.5&quot;, DOUBLE</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>42.5</code></div>
</div>

### Practical example

```dax
CONVERT("12.3456", CURRENCY)
```

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>BLANK converts to BLANK for INTEGER/CURRENCY/DECIMAL/DATETIME and &quot;&quot; for STRING; refused for BOOLEAN and DOUBLE.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>VARIANT is refused (ADR 0026); uses invariant en-US formatting.</td></tr>
</tbody></table>

## Related functions

[`VALUE`](../value/), [`CURRENCY`](../currency/)

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:523, src/runtime/convert.rs:42`
- Tests: `tests/suite/convert_matrix.rs`

</details>
