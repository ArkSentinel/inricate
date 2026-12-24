---
title: CORREL
description: "Coeficiente de correlacion de Pearson (extension Ravel, ADR 0012)."
sidebar:
  label: CORREL
---

<p class="fn-lead">Coeficiente de correlacion de Pearson (extension Ravel, ADR 0012).</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Aggregation &amp; Statistical</span>
  <span class="fn-badge"><strong>Retorno:</strong> Number</span>
  <span class="fn-badge fn-badge--local">Extensión de Decode BI</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
CORREL(Table[X], Table[Y])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>Table[X], Table[Y]</td></tr>
  <tr><th>Opcionales</th><td>Ninguno</td></tr>
  <tr><th>Tipos admitidos</th><td>Two numeric columns of same table</td></tr>
  <tr><th>Tipo de retorno</th><td>Number</td></tr>
  <tr><th>Disponibilidad</th><td>Extensión de Decode BI</td></tr>
</tbody></table>

## Ejemplos

### Ejemplo básico

```dax
CORREL(Sales[Quantity], Sales[Amount])
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>Same-table X, Y</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>Number in [-1, 1]</code></div>
</div>

### Ejemplo práctico

```dax
CORREL(Financial[UnitsSold], Financial[Profit])
```

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>Descarta pares con BLANK en cualquiera de los lados.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Los valores vacíos o ausentes se representan como BLANK; una cadena vacía es distinta de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>BLANK se convierte en 0 y TRUE/FALSE en 1/0 cuando la función espera un número; el texto no numérico devuelve error.</td></tr>
  <tr><th>Errores</th><td>Devuelve un error si los argumentos no son válidos (número incorrecto de argumentos, tipo incompatible, división por cero o valor no finito).</td></tr>
  <tr><th>Contexto</th><td>Se evalúa en el contexto de filtro activo; las funciones de modelo propagan filtros y contexto según la semántica DAX.</td></tr>
  <tr><th>Límites del motor</th><td>Usa los tipos de dato estándar de Decode BI (números, decimales, fechas y texto UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>En casos límite, la función devuelve BLANK o un error descriptivo según corresponda.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Extension especifica de Ravel; no es funcion DAX estandar.</td></tr>
</tbody></table>

