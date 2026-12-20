---
title: AND
description: "Comprueba si ambos argumentos son TRUE y devuelve TRUE o FALSE."
sidebar:
  label: AND
---

<p class="fn-lead">Comprueba si ambos argumentos son TRUE y devuelve TRUE o FALSE.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Logical</span>
  <span class="fn-badge"><strong>Retorno:</strong> Boolean</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
AND(Logical1, Logical2)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>Logical1, Logical2</td></tr>
  <tr><th>Opcionales</th><td>Ninguno</td></tr>
  <tr><th>Tipos admitidos</th><td>Boolean / Numeric</td></tr>
  <tr><th>Tipo de retorno</th><td>Boolean</td></tr>
  <tr><th>Estado</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Ejemplos

### Ejemplo básico

```dax
AND(TRUE(), FALSE())
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>Logical1=TRUE, Logical2=FALSE</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>FALSE</code></div>
</div>

### Ejemplo práctico

```dax
AND(Sales[Quantity] > 0, Sales[Amount] > 100)
```

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>BLANK se convierte a FALSE.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Ravel representa los valores nulos o ausentes como BLANK; las cadenas vacias (&quot;&quot;) son distintas de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>Los argumentos numericos convierten BLANK a 0 y Boolean TRUE/FALSE a 1/0 cuando aplica coercion numerica; las funciones numericas escalares rechazan texto no numerico.</td></tr>
  <tr><th>Errores</th><td>Produce EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) o ModelError ante entradas invalidas.</td></tr>
  <tr><th>Contexto</th><td>Las funciones escalares se evaluan en el contexto de fila/filtro activo; las funciones de modelo interactuan con la propagacion de filtros y transicion de contexto segun especificacion.</td></tr>
  <tr><th>Límites del motor</th><td>Sujeto al perfil de tipos de Ravel (Number f64, Decimal escala 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Evalua ambos argumentos de forma ansiosa en Ravel.</td></tr>
</tbody></table>

## Funciones relacionadas

[`OR`](../or/), [`NOT`](../not/)

<details class="fn-refs">
<summary>Referencias internas de implementación y pruebas</summary>

- Codigo fuente: `src/runtime/mod.rs:532, src/runtime/logic.rs:58`
- Pruebas: `tests/suite/coercion_semantics.rs`

</details>
