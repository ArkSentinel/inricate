---
title: COMBINEVALUES
description: "Une dos o mas expresiones usando un Delimiter literal."
sidebar:
  label: COMBINEVALUES
---

<p class="fn-lead">Une dos o mas expresiones usando un Delimiter literal.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Text</span>
  <span class="fn-badge"><strong>Retorno:</strong> Text</span>
  <span class="fn-badge fn-badge--verified">Disponible</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
COMBINEVALUES(Delimiter, Expr1, Expr2[, ...])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>Delimiter, Expr1, Expr2</td></tr>
  <tr><th>Opcionales</th><td>...</td></tr>
  <tr><th>Tipos admitidos</th><td>Text + Any (&gt;=3 args)</td></tr>
  <tr><th>Tipo de retorno</th><td>Text</td></tr>
  <tr><th>Disponibilidad</th><td>Disponible</td></tr>
</tbody></table>

## Ejemplos

### Ejemplo básico

```dax
COMBINEVALUES("-", "2025", "01", "15")
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>&quot;-&quot;, &quot;2025&quot;, &quot;01&quot;, &quot;15&quot;</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>&quot;2025-01-15&quot;</code></div>
</div>

### Ejemplo práctico

```dax
COMBINEVALUES(" / ", [Segment], [Country])
```

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>Expresiones BLANK se convierten en texto vacio.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Los valores vacíos o ausentes se representan como BLANK; una cadena vacía es distinta de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>BLANK se convierte en 0 y TRUE/FALSE en 1/0 cuando la función espera un número; el texto no numérico devuelve error.</td></tr>
  <tr><th>Errores</th><td>Devuelve un error si los argumentos no son válidos (número incorrecto de argumentos, tipo incompatible, división por cero o valor no finito).</td></tr>
  <tr><th>Contexto</th><td>Se evalúa en el contexto de filtro activo; las funciones de modelo propagan filtros y contexto según la semántica DAX.</td></tr>
  <tr><th>Límites del motor</th><td>Usa los tipos de dato estándar de Decode BI (números, decimales, fechas y texto UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>En casos límite, la función devuelve BLANK o un error descriptivo según corresponda.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.</td></tr>
</tbody></table>

