---
title: TIMEVALUE
description: "Convierte una cadena de hora ISO de 24 horas en fraccion DateTime."
sidebar:
  label: TIMEVALUE
---

<p class="fn-lead">Convierte una cadena de hora ISO de 24 horas en fraccion DateTime.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Date &amp; Time</span>
  <span class="fn-badge"><strong>Retorno:</strong> DateTime</span>
  <span class="fn-badge fn-badge--warn">Diferencia conocida</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
TIMEVALUE(TimeText)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>TimeText</td></tr>
  <tr><th>Opcionales</th><td>Ninguno</td></tr>
  <tr><th>Tipos admitidos</th><td>ISO Time Text</td></tr>
  <tr><th>Tipo de retorno</th><td>DateTime</td></tr>
  <tr><th>Disponibilidad</th><td>Diferencia conocida</td></tr>
</tbody></table>

## Ejemplos

### Ejemplo básico

```dax
HOUR(TIMEVALUE("14:30:00"))
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>&quot;14:30:00&quot;</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>14:30:00</code></div>
</div>

### Ejemplo práctico

```dax
TIMEVALUE("14:30:00")
```

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>BLANK devuelve BLANK.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Los valores vacíos o ausentes se representan como BLANK; una cadena vacía es distinta de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>BLANK se convierte en 0 y TRUE/FALSE en 1/0 cuando la función espera un número; el texto no numérico devuelve error.</td></tr>
  <tr><th>Errores</th><td>Devuelve un error si los argumentos no son válidos (número incorrecto de argumentos, tipo incompatible, división por cero o valor no finito).</td></tr>
  <tr><th>Contexto</th><td>Se evalúa en el contexto de filtro activo; las funciones de modelo propagan filtros y contexto según la semántica DAX.</td></tr>
  <tr><th>Límites del motor</th><td>Usa los tipos de dato estándar de Decode BI (números, decimales, fechas y texto UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>En casos límite, la función devuelve BLANK o un error descriptivo según corresponda.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Solo hora ISO 24h.</td></tr>
</tbody></table>

