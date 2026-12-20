---
title: SEARCH
description: "Case-insensitive search supporting * and ? wildcards; returns 1-based UTF-16 index."
sidebar:
  label: SEARCH
---

<p class="fn-lead">Case-insensitive search supporting * and ? wildcards; returns 1-based UTF-16 index.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Text</span>
  <span class="fn-badge"><strong>Returns:</strong> Number / Any</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
SEARCH(FindText, WithinText[, StartNum][, NotFoundValue])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>FindText, WithinText</td></tr>
  <tr><th>Optional</th><td>StartNum, NotFoundValue</td></tr>
  <tr><th>Input types</th><td>Text + Number</td></tr>
  <tr><th>Return type</th><td>Number / Any</td></tr>
  <tr><th>Status</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Basic example

```dax
SEARCH("pro", "Laptop Pro", 1, -1)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>&quot;pro&quot;, &quot;Laptop Pro&quot;, 1, -1</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>8</code></div>
</div>

### Practical example

```dax
SEARCH("xyz", "Laptop Pro", 1, 0)
```

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>Returns NotFoundValue or raises error when not found.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.</td></tr>
</tbody></table>

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:485, src/runtime/text.rs:609`
- Tests: `tests/suite/text_fold_pairs.rs`

</details>
