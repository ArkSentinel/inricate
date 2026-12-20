---
title: CONTAINSSTRINGEXACT
description: "Case-sensitive substring/wildcard (*, ?, ~) check."
sidebar:
  label: CONTAINSSTRINGEXACT
---

<p class="fn-lead">Case-sensitive substring/wildcard (*, ?, ~) check.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Text</span>
  <span class="fn-badge"><strong>Returns:</strong> Boolean</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
CONTAINSSTRINGEXACT(WithinText, FindText)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>WithinText, FindText</td></tr>
  <tr><th>Optional</th><td>None</td></tr>
  <tr><th>Input types</th><td>Text</td></tr>
  <tr><th>Return type</th><td>Boolean</td></tr>
  <tr><th>Status</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Basic example

```dax
CONTAINSSTRINGEXACT("Laptop Pro", "pro")
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>&quot;Laptop Pro&quot;, &quot;pro&quot;</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>FALSE</code></div>
</div>

### Practical example

```dax
CONTAINSSTRINGEXACT("Laptop Pro", "Pro")
```

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>BLANK coerces to &quot;&quot;.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.</td></tr>
</tbody></table>

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:479, src/runtime/text.rs:553`
- Tests: `tests/suite/text_fold_pairs.rs`

</details>
