---
title: ODDFPRICE
description: "Returns price per $100 of a security with an odd first period."
sidebar:
  label: ODDFPRICE
---

<p class="fn-lead">Returns price per $100 of a security with an odd first period.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Financial</span>
  <span class="fn-badge"><strong>Returns:</strong> Number</span>
  <span class="fn-badge fn-badge--local">SUPPORTED_LOCAL_ONLY</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
ODDFPRICE(Settlement, Maturity, Issue, FirstCoupon, Rate, Yld, Redemption, Frequency[, Basis])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>Settlement, Maturity, Issue, FirstCoupon, Rate, Yld, Redemption, Frequency, Basis</td></tr>
  <tr><th>Optional</th><td>None</td></tr>
  <tr><th>Input types</th><td>Number / Date</td></tr>
  <tr><th>Return type</th><td>Number</td></tr>
  <tr><th>Status</th><td><code>SUPPORTED_LOCAL_ONLY</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Basic example

```dax
ODDFPRICE(DATE(2025,2,1), DATE(2026,1,1), DATE(2025,1,1), DATE(2025,7,1), 0.06, 0.05, 100, 2, 0)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>ODDFPRICE(DATE(2025,2,1), DATE(2026,1,1), DATE(2025,1,1), DATE(2025,7,1), 0.06, 0.05, 100, 2, 0)</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>Numeric price</code></div>
</div>

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>Numeric blanks coerce to 0; required date blanks raise error.</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.</td></tr>
</tbody></table>

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:511,561-569, src/runtime/financial.rs`
- Tests: `tests/suite/financial.rs`

</details>
