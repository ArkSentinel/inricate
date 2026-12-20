---
title: CONVERT
description: "Convierte Expression a BOOLEAN/LOGICAL, DOUBLE, INTEGER/INT64, STRING/TEXT, CURRENCY/DECIMAL o DATETIME."
sidebar:
  label: CONVERT
---

<p class="fn-lead">Convierte Expression a BOOLEAN/LOGICAL, DOUBLE, INTEGER/INT64, STRING/TEXT, CURRENCY/DECIMAL o DATETIME.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Conversion</span>
  <span class="fn-badge"><strong>Retorno:</strong> Target Datatype</span>
  <span class="fn-badge fn-badge--warn">KNOWN_DIVERGENCE</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
CONVERT(Expression, Datatype)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>Expression, Datatype</td></tr>
  <tr><th>Opcionales</th><td>Ninguno</td></tr>
  <tr><th>Tipos admitidos</th><td>Any + unquoted Datatype token</td></tr>
  <tr><th>Tipo de retorno</th><td>Target Datatype</td></tr>
  <tr><th>Estado</th><td><code>KNOWN_DIVERGENCE</code> (implemented)</td></tr>
</tbody></table>

## Ejemplos

### Ejemplo básico

```dax
CONVERT("42.5", DOUBLE)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>&quot;42.5&quot;, DOUBLE</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>42.5</code></div>
</div>

### Ejemplo práctico

```dax
CONVERT("12.3456", CURRENCY)
```

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>BLANK se convierte a BLANK para INTEGER/CURRENCY/DECIMAL/DATETIME y &quot;&quot; para STRING; rechazado para BOOLEAN y DOUBLE.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Ravel representa los valores nulos o ausentes como BLANK; las cadenas vacias (&quot;&quot;) son distintas de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>Los argumentos numericos convierten BLANK a 0 y Boolean TRUE/FALSE a 1/0 cuando aplica coercion numerica; las funciones numericas escalares rechazan texto no numerico.</td></tr>
  <tr><th>Errores</th><td>Produce EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) o ModelError ante entradas invalidas.</td></tr>
  <tr><th>Contexto</th><td>Las funciones escalares se evaluan en el contexto de fila/filtro activo; las funciones de modelo interactuan con la propagacion de filtros y transicion de contexto segun especificacion.</td></tr>
  <tr><th>Límites del motor</th><td>Sujeto al perfil de tipos de Ravel (Number f64, Decimal escala 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Se rechaza VARIANT (ADR 0026); utiliza formato invariante en-US.</td></tr>
</tbody></table>

## Funciones relacionadas

[`VALUE`](../value/), [`CURRENCY`](../currency/)

<details class="fn-refs">
<summary>Referencias internas de implementación y pruebas</summary>

- Codigo fuente: `src/runtime/mod.rs:523, src/runtime/convert.rs:42`
- Pruebas: `tests/suite/convert_matrix.rs`

</details>
