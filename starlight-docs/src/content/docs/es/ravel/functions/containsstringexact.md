---
title: CONTAINSSTRINGEXACT
description: "Busqueda de subcadena o comodines (*, ?, ~) sensible a mayusculas."
sidebar:
  label: CONTAINSSTRINGEXACT
---

<p class="fn-lead">Busqueda de subcadena o comodines (*, ?, ~) sensible a mayusculas.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Text</span>
  <span class="fn-badge"><strong>Retorno:</strong> Boolean</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
CONTAINSSTRINGEXACT(WithinText, FindText)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>WithinText, FindText</td></tr>
  <tr><th>Opcionales</th><td>Ninguno</td></tr>
  <tr><th>Tipos admitidos</th><td>Text</td></tr>
  <tr><th>Tipo de retorno</th><td>Boolean</td></tr>
  <tr><th>Estado</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Ejemplos

### Ejemplo básico

```dax
CONTAINSSTRINGEXACT("Laptop Pro", "pro")
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>&quot;Laptop Pro&quot;, &quot;pro&quot;</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>FALSE</code></div>
</div>

### Ejemplo práctico

```dax
CONTAINSSTRINGEXACT("Laptop Pro", "Pro")
```

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>BLANK se convierte a &quot;&quot;.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Ravel representa los valores nulos o ausentes como BLANK; las cadenas vacias (&quot;&quot;) son distintas de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>Los argumentos numericos convierten BLANK a 0 y Boolean TRUE/FALSE a 1/0 cuando aplica coercion numerica; las funciones numericas escalares rechazan texto no numerico.</td></tr>
  <tr><th>Errores</th><td>Produce EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) o ModelError ante entradas invalidas.</td></tr>
  <tr><th>Contexto</th><td>Las funciones escalares se evaluan en el contexto de fila/filtro activo; las funciones de modelo interactuan con la propagacion de filtros y transicion de contexto segun especificacion.</td></tr>
  <tr><th>Límites del motor</th><td>Sujeto al perfil de tipos de Ravel (Number f64, Decimal escala 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.</td></tr>
</tbody></table>

<details class="fn-refs">
<summary>Referencias internas de implementación y pruebas</summary>

- Codigo fuente: `src/runtime/mod.rs:479, src/runtime/text.rs:553`
- Pruebas: `tests/suite/text_fold_pairs.rs`

</details>
