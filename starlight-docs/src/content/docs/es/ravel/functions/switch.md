---
title: SWITCH
description: "Evalua Expression una vez y compara contra pares Value/Result en orden usando igualdad estricta."
sidebar:
  label: SWITCH
---

<p class="fn-lead">Evalua Expression una vez y compara contra pares Value/Result en orden usando igualdad estricta.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Logical</span>
  <span class="fn-badge"><strong>Retorno:</strong> Any</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
SWITCH(Expression, Value1, Result1[, ...][, Else])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>Expression, Value1, Result1</td></tr>
  <tr><th>Opcionales</th><td>Else</td></tr>
  <tr><th>Tipos admitidos</th><td>Any</td></tr>
  <tr><th>Tipo de retorno</th><td>Any</td></tr>
  <tr><th>Estado</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Ejemplos

### Coincidencia por valor

```dax
Trimestre =
SWITCH(
    [QuarterNum],
    1, "T1",
    2, "T2",
    3, "T3",
    4, "T4",
    "Otro"
)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>QuarterNum = 3</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>&quot;T3&quot;</code></div>
</div>

Reemplaza IF anidados al comparar una misma expresión frente a valores constantes.

### Rangos condicionales con SWITCH(TRUE(), ...)

```dax
Estado SLA =
SWITCH(
    TRUE(),
    [SLA %] >= 0.95, "En meta",
    [SLA %] >= 0.85, "En riesgo",
    "Incumplido"
)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>SLA % = 0.89</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>&quot;En riesgo&quot;</code></div>
</div>

Evalúa las condiciones de arriba hacia abajo y devuelve la primera coincidencia.

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>Devuelve BLANK si ningun valor coincide y se omite Else.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Ravel representa los valores nulos o ausentes como BLANK; las cadenas vacias (&quot;&quot;) son distintas de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>Los argumentos numericos convierten BLANK a 0 y Boolean TRUE/FALSE a 1/0 cuando aplica coercion numerica; las funciones numericas escalares rechazan texto no numerico.</td></tr>
  <tr><th>Errores</th><td>Produce EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) o ModelError ante entradas invalidas.</td></tr>
  <tr><th>Contexto</th><td>Las funciones escalares se evaluan en el contexto de fila/filtro activo; las funciones de modelo interactuan con la propagacion de filtros y transicion de contexto segun especificacion.</td></tr>
  <tr><th>Límites del motor</th><td>Sujeto al perfil de tipos de Ravel (Number f64, Decimal escala 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.</td></tr>
</tbody></table>

## Funciones relacionadas

[`IF`](../if/), [`COALESCE`](../coalesce/)

<details class="fn-refs">
<summary>Referencias internas de implementación y pruebas</summary>

- Codigo fuente: `src/runtime/mod.rs:464, src/runtime/logic.rs:95`
- Pruebas: `tests/suite/dax_scenarios.rs`

</details>
