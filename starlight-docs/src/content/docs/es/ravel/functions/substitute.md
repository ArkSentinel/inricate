---
title: SUBSTITUTE
description: "Reemplaza ocurrencias de OldText con NewText (sensible a mayusculas)."
sidebar:
  label: SUBSTITUTE
---

<p class="fn-lead">Reemplaza ocurrencias de OldText con NewText (sensible a mayusculas).</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Text</span>
  <span class="fn-badge"><strong>Retorno:</strong> Text</span>
  <span class="fn-badge fn-badge--verified">Disponible</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
SUBSTITUTE(Text, OldText, NewText[, InstanceNum])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>Text, OldText, NewText</td></tr>
  <tr><th>Opcionales</th><td>InstanceNum</td></tr>
  <tr><th>Tipos admitidos</th><td>Text</td></tr>
  <tr><th>Tipo de retorno</th><td>Text</td></tr>
  <tr><th>Disponibilidad</th><td>Disponible</td></tr>
</tbody></table>

## Ejemplos

### Ejemplo básico

```dax
SUBSTITUTE("foo bar foo", "foo", "baz")
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>&quot;foo bar foo&quot;, &quot;foo&quot;, &quot;baz&quot;</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>&quot;baz bar baz&quot;</code></div>
</div>

### Ejemplo práctico

```dax
SUBSTITUTE("a-b-c", "-", "/", 2)
```

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>OldText vacio se trata como sin coincidencia.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Los valores vacíos o ausentes se representan como BLANK; una cadena vacía es distinta de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>BLANK se convierte en 0 y TRUE/FALSE en 1/0 cuando la función espera un número; el texto no numérico devuelve error.</td></tr>
  <tr><th>Errores</th><td>Devuelve un error si los argumentos no son válidos (número incorrecto de argumentos, tipo incompatible, división por cero o valor no finito).</td></tr>
  <tr><th>Contexto</th><td>Se evalúa en el contexto de filtro activo; las funciones de modelo propagan filtros y contexto según la semántica DAX.</td></tr>
  <tr><th>Límites del motor</th><td>Usa los tipos de dato estándar de Decode BI (números, decimales, fechas y texto UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>En casos límite, la función devuelve BLANK o un error descriptivo según corresponda.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.</td></tr>
</tbody></table>

