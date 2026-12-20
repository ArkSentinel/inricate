---
title: LOOKUPVALUE
description: "Searches for a value in ResultCol matching all SearchCol=SearchVal pairs."
sidebar:
  label: LOOKUPVALUE
---

<p class="fn-lead">Searches for a value in ResultCol matching all SearchCol=SearchVal pairs.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Search &amp; Lookup</span>
  <span class="fn-badge"><strong>Returns:</strong> Scalar or Table</span>
  <span class="fn-badge fn-badge--local">SUPPORTED_LOCAL_ONLY</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
LOOKUPVALUE(ResultCol, SearchCol, SearchVal, ...[, AltResult])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>ResultCol, SearchCol, SearchVal, ..., AltResult</td></tr>
  <tr><th>Optional</th><td>None</td></tr>
  <tr><th>Input types</th><td>Model / Table / Column</td></tr>
  <tr><th>Return type</th><td>Scalar or Table</td></tr>
  <tr><th>Status</th><td><code>SUPPORTED_LOCAL_ONLY</code> (implemented)</td></tr>
</tbody></table>

## Examples

No extended example is registered yet for this function. Refer to the syntax signature above and the Ravel test suite.

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>See Ravel evaluation model semantics for BLANK handling.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.</td></tr>
</tbody></table>

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/model/eval_scoped/search.rs:113`
- Tests: `tests/suite/dax_scenarios.rs`

</details>
