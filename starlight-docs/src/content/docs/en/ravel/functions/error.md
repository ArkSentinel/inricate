---
title: ERROR
description: "Raises a user-defined evaluation error with the specified message."
sidebar:
  label: ERROR
---

<p class="fn-lead">Raises a user-defined evaluation error with the specified message.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Logical</span>
  <span class="fn-badge"><strong>Returns:</strong> Error</span>
  <span class="fn-badge fn-badge--local">SUPPORTED_LOCAL_ONLY</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
ERROR(Message)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>Message</td></tr>
  <tr><th>Optional</th><td>None</td></tr>
  <tr><th>Input types</th><td>Text</td></tr>
  <tr><th>Return type</th><td>Error</td></tr>
  <tr><th>Status</th><td><code>SUPPORTED_LOCAL_ONLY</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Basic example

```dax
ISERROR(ERROR("Invalid state"))
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>&quot;Invalid state&quot;</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>TRUE</code></div>
</div>

### Practical example

```dax
IF([Qty] < 0, ERROR("Negative quantity"), [Qty])
```

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>BLANK message coerces to empty error message.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.</td></tr>
</tbody></table>

## Related functions

[`IFERROR`](../iferror/), [`ISERROR`](../iserror/)

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:469, src/runtime/logic.rs:175`
- Tests: `tests/suite/structured_errors.rs`

</details>
