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
  <span class="fn-badge fn-badge--verified">Disponible</span>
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
  <tr><th>Disponibilidad</th><td>Disponible</td></tr>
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
  <tr><th>Nulos y vacíos</th><td>Los valores vacíos o ausentes se representan como BLANK; una cadena vacía es distinta de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>BLANK se convierte en 0 y TRUE/FALSE en 1/0 cuando la función espera un número; el texto no numérico devuelve error.</td></tr>
  <tr><th>Errores</th><td>Devuelve un error si los argumentos no son válidos (número incorrecto de argumentos, tipo incompatible, división por cero o valor no finito).</td></tr>
  <tr><th>Contexto</th><td>Se evalúa en el contexto de filtro activo; las funciones de modelo propagan filtros y contexto según la semántica DAX.</td></tr>
  <tr><th>Límites del motor</th><td>Usa los tipos de dato estándar de Decode BI (números, decimales, fechas y texto UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>En casos límite, la función devuelve BLANK o un error descriptivo según corresponda.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.</td></tr>
</tbody></table>

## Funciones relacionadas

[`IF`](../if/), [`COALESCE`](../coalesce/)

