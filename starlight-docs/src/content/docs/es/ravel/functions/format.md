---
title: FORMAT
description: "Formatea Value como texto usando patrones numericos o de fecha predefinidos o personalizados."
sidebar:
  label: FORMAT
---

<p class="fn-lead">Formatea Value como texto usando patrones numericos o de fecha predefinidos o personalizados.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Text</span>
  <span class="fn-badge"><strong>Retorno:</strong> Text</span>
  <span class="fn-badge fn-badge--warn">KNOWN_DIVERGENCE</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
FORMAT(Value, FormatString[, LocaleName])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>Value, FormatString</td></tr>
  <tr><th>Opcionales</th><td>LocaleName</td></tr>
  <tr><th>Tipos admitidos</th><td>Any + Text</td></tr>
  <tr><th>Tipo de retorno</th><td>Text</td></tr>
  <tr><th>Estado</th><td><code>KNOWN_DIVERGENCE</code> (implemented)</td></tr>
</tbody></table>

## Ejemplos

### Ejemplo básico

```dax
FORMAT(1234.5, "#,##0.00")
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>1234.5, &quot;#,##0.00&quot;</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>&quot;1,234.50&quot;</code></div>
</div>

### Ejemplo práctico

```dax
FORMAT(DATE(2025, 3, 15), "yyyy-mm-dd")
```

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>Value BLANK devuelve &quot;&quot;; FormatString BLANK usa General Number / General Date.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Ravel representa los valores nulos o ausentes como BLANK; las cadenas vacias (&quot;&quot;) son distintas de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>Los argumentos numericos convierten BLANK a 0 y Boolean TRUE/FALSE a 1/0 cuando aplica coercion numerica; las funciones numericas escalares rechazan texto no numerico.</td></tr>
  <tr><th>Errores</th><td>Produce EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) o ModelError ante entradas invalidas.</td></tr>
  <tr><th>Contexto</th><td>Las funciones escalares se evaluan en el contexto de fila/filtro activo; las funciones de modelo interactuan con la propagacion de filtros y transicion de contexto segun especificacion.</td></tr>
  <tr><th>Límites del motor</th><td>Sujeto al perfil de tipos de Ravel (Number f64, Decimal escala 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Perfil fijo en-US unicamente; rechaza configuraciones regionales distintas de &quot;en-US&quot;.</td></tr>
</tbody></table>

<details class="fn-refs">
<summary>Referencias internas de implementación y pruebas</summary>

- Codigo fuente: `src/runtime/mod.rs:470, src/runtime/text.rs:392`
- Pruebas: `tests/suite/format.rs`

</details>
