---
title: IFERROR
description: "Evaluates Value and returns ValueIfError if Value raises an evaluation error."
sidebar:
  label: IFERROR
---

<p class="fn-lead">Evaluates Value and returns ValueIfError if Value raises an evaluation error.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Logical</span>
  <span class="fn-badge"><strong>Returns:</strong> Any</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
IFERROR(Value, ValueIfError)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>Value, ValueIfError</td></tr>
  <tr><th>Optional</th><td>None</td></tr>
  <tr><th>Input types</th><td>Any</td></tr>
  <tr><th>Return type</th><td>Any</td></tr>
  <tr><th>Status</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Basic example

```dax
IFERROR(1 / 0, -1)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>1 / 0</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>-1</code></div>
</div>

### Practical example

```dax
IFERROR(VALUE(Sales[Code]), 0)
```

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>Does not catch BLANK; BLANK passes through unchanged.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.</td></tr>
</tbody></table>

## Related functions

[`ISERROR`](../iserror/), [`ERROR`](../error/), [`DIVIDE`](../divide/)

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:467, src/runtime/logic.rs:163`
- Tests: `tests/suite/structured_errors.rs`

</details>
