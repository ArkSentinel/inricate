---
title: WINDOW
description: "Devuelve un segmento de filas dentro de limites relativos o absolutos en la particion."
sidebar:
  label: WINDOW
---

<p class="fn-lead">Devuelve un segmento de filas dentro de limites relativos o absolutos en la particion.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Ranking &amp; Window</span>
  <span class="fn-badge"><strong>Retorno:</strong> Number or Table</span>
  <span class="fn-badge fn-badge--local">Disponible</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
WINDOW(From[, FromType], To[, ToType][, Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>...</td></tr>
  <tr><th>Opcionales</th><td>Ninguno</td></tr>
  <tr><th>Tipos admitidos</th><td>Window Spec</td></tr>
  <tr><th>Tipo de retorno</th><td>Number or Table</td></tr>
  <tr><th>Disponibilidad</th><td>Disponible</td></tr>
</tbody></table>

## Ejemplos

Esta función no tiene aún un ejemplo ampliado registrado. Consulta la sintaxis anterior y los tests de Ravel.

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>El parametro Blanks controla el orden de BLANK.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Los valores vacíos o ausentes se representan como BLANK; una cadena vacía es distinta de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>BLANK se convierte en 0 y TRUE/FALSE en 1/0 cuando la función espera un número; el texto no numérico devuelve error.</td></tr>
  <tr><th>Errores</th><td>Devuelve un error si los argumentos no son válidos (número incorrecto de argumentos, tipo incompatible, división por cero o valor no finito).</td></tr>
  <tr><th>Contexto</th><td>Se evalúa en el contexto de filtro activo; las funciones de modelo propagan filtros y contexto según la semántica DAX.</td></tr>
  <tr><th>Límites del motor</th><td>Usa los tipos de dato estándar de Decode BI (números, decimales, fechas y texto UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>En casos límite, la función devuelve BLANK o un error descriptivo según corresponda.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.</td></tr>
</tbody></table>

