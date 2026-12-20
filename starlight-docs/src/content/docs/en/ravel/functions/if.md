---
title: IF
description: "Evaluates LogicalTest and lazily evaluates only the selected branch."
sidebar:
  label: IF
---

<p class="fn-lead">Evaluates LogicalTest and lazily evaluates only the selected branch.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Category:</strong> Logical</span>
  <span class="fn-badge"><strong>Returns:</strong> Any</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Since:</strong> 0.4.0-alpha.1</span>
</div>

## Syntax

```dax
IF(LogicalTest, ValueIfTrue[, ValueIfFalse])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parameters</th><td>LogicalTest, ValueIfTrue</td></tr>
  <tr><th>Optional</th><td>ValueIfFalse</td></tr>
  <tr><th>Input types</th><td>Any</td></tr>
  <tr><th>Return type</th><td>Any</td></tr>
  <tr><th>Status</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Examples

### Basic threshold check

```dax
Margin Tier =
IF([Margin %] >= 0.30, "High", "Standard")
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>Margin % = 0.34</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>&quot;High&quot;</code></div>
</div>

Returns "High" when the margin is at least 30%; otherwise returns "Standard".

### Inventory reorder alert

```dax
Stock Status =
IF([OnHand] < [ReorderPoint], "Reorder", "OK")
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>OnHand = 12, ReorderPoint = 25</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>&quot;Reorder&quot;</code></div>
</div>

Because IF is lazy, only the selected branch is evaluated — safe to place expensive or guarded expressions in branches.

### Multi-branch classification (nested IF)

```dax
Deal Size =
IF(
    [Amount] >= 100000, "Enterprise",
    IF([Amount] >= 25000, "Mid-Market", "SMB")
)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Input</span><code>Amount = 42000</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Expected result</span><code>&quot;Mid-Market&quot;</code></div>
</div>

For three or more discrete branches, SWITCH(TRUE(), ...) is often easier to read.

## Behavior & semantics

<table class="fn-kv-table"><tbody>
  <tr><th>BLANK handling</th><td>BLANK LogicalTest is treated as FALSE; omitted ValueIfFalse returns BLANK().</td></tr>
  <tr><th>Null & empty</th><td>Ravel represents missing/null values as BLANK; empty strings (&quot;&quot;) are distinct from BLANK.</td></tr>
  <tr><th>Type coercion</th><td>Numeric arguments coerce BLANK to 0 and Boolean TRUE/FALSE to 1/0 where numeric coercion applies; scalar numeric functions reject non-numeric text.</td></tr>
  <tr><th>Errors</th><td>Raises EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) or ModelError on invalid inputs.</td></tr>
  <tr><th>Filter / row context</th><td>Scalar functions evaluate in the active row/filter context; model functions interact with filter propagation and context transition as specified.</td></tr>
  <tr><th>Engine limits</th><td>Subject to Ravel engine type profile (Number f64, Decimal scale 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>DAX compatibility</th><td>No live Power BI/SSAS certification; behavior verified against Ravel tests and documented DAX specifications.</td></tr>
</tbody></table>

## Related functions

[`IF.EAGER`](../if-eager/), [`SWITCH`](../switch/)

<details class="fn-refs">
<summary>Internal implementation & test references</summary>

- Source: `src/runtime/mod.rs:463, src/runtime/logic.rs:79`
- Tests: `tests/suite/dax_syntax.rs`

</details>
