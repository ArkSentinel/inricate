---
title: VALUE
description: "Convierte una cadena de texto a Number usando la sintaxis invariante con punto decimal '.' de Ravel."
sidebar:
  label: VALUE
---

<p class="fn-lead">Convierte una cadena de texto a Number usando la sintaxis invariante con punto decimal &#x27;.&#x27; de Ravel.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Conversion</span>
  <span class="fn-badge"><strong>Retorno:</strong> Number</span>
  <span class="fn-badge fn-badge--warn">KNOWN_DIVERGENCE</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
VALUE(Text)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>Text</td></tr>
  <tr><th>Opcionales</th><td>Ninguno</td></tr>
  <tr><th>Tipos admitidos</th><td>Text</td></tr>
  <tr><th>Tipo de retorno</th><td>Number</td></tr>
  <tr><th>Estado</th><td><code>KNOWN_DIVERGENCE</code> (implemented)</td></tr>
</tbody></table>

## Ejemplos

### Ejemplo básico

```dax
VALUE("123.45")
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>&quot;123.45&quot;</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>123.45</code></div>
</div>

### Ejemplo práctico

```dax
VALUE("1.5E3")
```

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>BLANK devuelve BLANK o error segun la ruta; rechaza tipos no texto.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Ravel representa los valores nulos o ausentes como BLANK; las cadenas vacias (&quot;&quot;) son distintas de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>Los argumentos numericos convierten BLANK a 0 y Boolean TRUE/FALSE a 1/0 cuando aplica coercion numerica; las funciones numericas escalares rechazan texto no numerico.</td></tr>
  <tr><th>Errores</th><td>Produce EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) o ModelError ante entradas invalidas.</td></tr>
  <tr><th>Contexto</th><td>Las funciones escalares se evaluan en el contexto de fila/filtro activo; las funciones de modelo interactuan con la propagacion de filtros y transicion de contexto segun especificacion.</td></tr>
  <tr><th>Límites del motor</th><td>Sujeto al perfil de tipos de Ravel (Number f64, Decimal escala 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Solo decimal &#x27;.&#x27; invariante a la configuracion regional; rechaza formatos regionales, fechas y horas.</td></tr>
</tbody></table>

## Funciones relacionadas

[`CONVERT`](../convert/), [`FORMAT`](../format/)

<details class="fn-refs">
<summary>Referencias internas de implementación y pruebas</summary>

- Codigo fuente: `src/runtime/mod.rs:522, src/runtime/convert.rs:8`
- Pruebas: `tests/suite/convert.rs`

</details>
