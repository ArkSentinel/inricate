---
title: COALESCE
description: "Devuelve la primera expresion que no se evalua a BLANK, o BLANK si todas son BLANK."
sidebar:
  label: COALESCE
---

<p class="fn-lead">Devuelve la primera expresion que no se evalua a BLANK, o BLANK si todas son BLANK.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Logical</span>
  <span class="fn-badge"><strong>Retorno:</strong> Any</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
COALESCE(Expr1, Expr2[, ...])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>Expr1, Expr2</td></tr>
  <tr><th>Opcionales</th><td>...</td></tr>
  <tr><th>Tipos admitidos</th><td>Any (&gt;=2 args)</td></tr>
  <tr><th>Tipo de retorno</th><td>Any</td></tr>
  <tr><th>Estado</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Ejemplos

### Valor por defecto ante BLANK

```dax
Pedidos Seguro =
COALESCE([Total Pedidos], 0)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>Total Pedidos = BLANK()</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>0</code></div>
</div>

Devuelve la primera expresión que no sea BLANK de izquierda a derecha.

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>Omite valores BLANK hasta encontrar un valor distinto de BLANK.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Ravel representa los valores nulos o ausentes como BLANK; las cadenas vacias (&quot;&quot;) son distintas de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>Los argumentos numericos convierten BLANK a 0 y Boolean TRUE/FALSE a 1/0 cuando aplica coercion numerica; las funciones numericas escalares rechazan texto no numerico.</td></tr>
  <tr><th>Errores</th><td>Produce EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) o ModelError ante entradas invalidas.</td></tr>
  <tr><th>Contexto</th><td>Las funciones escalares se evaluan en el contexto de fila/filtro activo; las funciones de modelo interactuan con la propagacion de filtros y transicion de contexto segun especificacion.</td></tr>
  <tr><th>Límites del motor</th><td>Sujeto al perfil de tipos de Ravel (Number f64, Decimal escala 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.</td></tr>
</tbody></table>

## Funciones relacionadas

[`BLANK`](../blank/), [`IF`](../if/)

<details class="fn-refs">
<summary>Referencias internas de implementación y pruebas</summary>

- Codigo fuente: `src/runtime/mod.rs:465, src/runtime/logic.rs:146`
- Pruebas: `tests/suite/coalesce.rs`

</details>
