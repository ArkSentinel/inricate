---
title: DATE
description: "Construye un valor Date nativo (1900-03-01..9999-12-31) con mapeo de anios cortos DAX y normalizacion de desbordamiento positivo."
sidebar:
  label: DATE
---

<p class="fn-lead">Construye un valor Date nativo (1900-03-01..9999-12-31) con mapeo de anios cortos DAX y normalizacion de desbordamiento positivo.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Date &amp; Time</span>
  <span class="fn-badge"><strong>Retorno:</strong> Date</span>
  <span class="fn-badge fn-badge--verified">Disponible</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
DATE(Year, Month, Day)
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>Year, Month, Day</td></tr>
  <tr><th>Opcionales</th><td>Ninguno</td></tr>
  <tr><th>Tipos admitidos</th><td>Number</td></tr>
  <tr><th>Tipo de retorno</th><td>Date</td></tr>
  <tr><th>Disponibilidad</th><td>Disponible</td></tr>
</tbody></table>

## Ejemplos

### Ejemplo básico

```dax
YEAR(DATE(2025, 3, 15))
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>2025, 3, 15</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>2025-03-15</code></div>
</div>

### Ejemplo práctico

```dax
DATE(2025, 13, 1)
```

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>Componentes BLANK se convierten a 0.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Los valores vacíos o ausentes se representan como BLANK; una cadena vacía es distinta de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>BLANK se convierte en 0 y TRUE/FALSE en 1/0 cuando la función espera un número; el texto no numérico devuelve error.</td></tr>
  <tr><th>Errores</th><td>Devuelve un error si los argumentos no son válidos (número incorrecto de argumentos, tipo incompatible, división por cero o valor no finito).</td></tr>
  <tr><th>Contexto</th><td>Se evalúa en el contexto de filtro activo; las funciones de modelo propagan filtros y contexto según la semántica DAX.</td></tr>
  <tr><th>Límites del motor</th><td>Usa los tipos de dato estándar de Decode BI (números, decimales, fechas y texto UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>En casos límite, la función devuelve BLANK o un error descriptivo según corresponda.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.</td></tr>
</tbody></table>

