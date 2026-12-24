---
title: UTCTODAY
description: "Devuelve la fecha de evaluacion del host a medianoche (identica a TODAY en Ravel)."
sidebar:
  label: UTCTODAY
---

<p class="fn-lead">Devuelve la fecha de evaluacion del host a medianoche (identica a TODAY en Ravel).</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Date &amp; Time</span>
  <span class="fn-badge"><strong>Retorno:</strong> DateTime</span>
  <span class="fn-badge fn-badge--warn">Diferencia conocida</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
UTCTODAY()
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>Ninguno</td></tr>
  <tr><th>Opcionales</th><td>Ninguno</td></tr>
  <tr><th>Tipos admitidos</th><td>None</td></tr>
  <tr><th>Tipo de retorno</th><td>DateTime</td></tr>
  <tr><th>Disponibilidad</th><td>Diferencia conocida</td></tr>
</tbody></table>

## Ejemplos

### Ejemplo práctico

```dax
YEAR(UTCTODAY())
```

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>Sin argumentos.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Los valores vacíos o ausentes se representan como BLANK; una cadena vacía es distinta de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>BLANK se convierte en 0 y TRUE/FALSE en 1/0 cuando la función espera un número; el texto no numérico devuelve error.</td></tr>
  <tr><th>Errores</th><td>Devuelve un error si los argumentos no son válidos (número incorrecto de argumentos, tipo incompatible, división por cero o valor no finito).</td></tr>
  <tr><th>Contexto</th><td>Se evalúa en el contexto de filtro activo; las funciones de modelo propagan filtros y contexto según la semántica DAX.</td></tr>
  <tr><th>Límites del motor</th><td>Usa los tipos de dato estándar de Decode BI (números, decimales, fechas y texto UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>En casos límite, la función devuelve BLANK o un error descriptivo según corresponda.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Nunca lee el reloj del sistema operativo; requiere Model::set_evaluation_timestamp; UTC equivale a local.</td></tr>
</tbody></table>

