---
title: SWITCH
description: "Evaluates Expression once and matches against Value/Result pairs in order using strict equality."
sidebar:
  label: SWITCH
---

<p class="fn-lead">Evaluates Expression once and matches against Value/Result pairs in order using strict equality.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Logical</span>
  <span class="fn-badge"><strong>Returns:</strong> Any</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
SWITCH(Expression, Value1, Result1[, ...][, Else])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>Expression, Value1, Result1</td></tr>
  <tr><th>Optional</th><td>Else</td></tr>
  <tr><th>Input types</th><td>Any</td></tr>
  <tr><th>Return type</th><td>Any</td></tr>
  <tr><th>Status</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Value matching

```dax
Quarter Label =
SWITCH(
    [QuarterNum],
    1, "Q1",
    2, "Q2",
    3, "Q3",
    4, "Q4",
    "Unknown"
)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>QuarterNum = 3</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>&quot;Q3&quot;</code></div>
</div>

Clean replacement for nested IF statements when comparing one expression against constants.

### Conditional ranges with SWITCH(TRUE(), ...)

```dax
SLA Band =
SWITCH(
    TRUE(),
    [SLA %] >= 0.95, "On Target",
    [SLA %] >= 0.85, "At Risk",
    "Breached"
)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>SLA % = 0.89</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>&quot;At Risk&quot;</code></div>
</div>

Evaluates conditions top-to-bottom and returns the first match.

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>Returns BLANK if no value matches and Else is omitted.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.</td></tr>
</tbody></table>

## Related functions

[`IF`](../if/), [`COALESCE`](../coalesce/)

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:464, src/runtime/logic.rs:95`
- Tests: `tests/suite/dax_scenarios.rs`

</details>
