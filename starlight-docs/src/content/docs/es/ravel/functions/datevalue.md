---
title: DATEVALUE
description: "Convierte una cadena de fecha ISO YYYY-MM-DD[THH:MM:SS] a Date a medianoche."
sidebar:
  label: DATEVALUE
---

<p class="fn-lead">Convierte una cadena de fecha ISO YYYY-MM-DD[THH:MM:SS] a Date a medianoche.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Date &amp; Time</span>
  <span class="fn-badge"><strong>Retorno:</strong> Date</span>
  <span class="fn-badge fn-badge--warn">Diferencia conocida</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
DATEVALUE(DateText)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>DateText</td></tr>
  <tr><th>Opcionales</th><td>Ninguno</td></tr>
  <tr><th>Tipos admitidos</th><td>ISO Text</td></tr>
  <tr><th>Tipo de retorno</th><td>Date</td></tr>
  <tr><th>Disponibilidad</th><td>Diferencia conocida</td></tr>
</tbody></table>

## Ejemplos

### Ejemplo básico

```dax
YEAR(DATEVALUE("2025-04-10"))
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>&quot;2025-04-10&quot;</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>2025-04-10</code></div>
</div>

### Ejemplo práctico

```dax
DATEVALUE("2025-04-10")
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
  <tr><th>Compatibilidad DAX</th><td>Solo formato ISO; sin cadenas de fecha regionales.</td></tr>
</tbody></table>

