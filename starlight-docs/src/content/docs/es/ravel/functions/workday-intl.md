---
title: WORKDAY.INTL
description: "Variante de WORKDAY con mascaras personalizadas de fin de semana."
sidebar:
  label: WORKDAY.INTL
---

<p class="fn-lead">Variante de WORKDAY con mascaras personalizadas de fin de semana.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Date &amp; Time</span>
  <span class="fn-badge"><strong>Retorno:</strong> Date</span>
  <span class="fn-badge fn-badge--local">Disponible</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
WORKDAY.INTL(StartDate, Days[, Weekend][, Holidays])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>StartDate, Days</td></tr>
  <tr><th>Opcionales</th><td>Weekend, Holidays</td></tr>
  <tr><th>Tipos admitidos</th><td>Date + Number</td></tr>
  <tr><th>Tipo de retorno</th><td>Date</td></tr>
  <tr><th>Disponibilidad</th><td>Disponible</td></tr>
</tbody></table>

## Ejemplos

### Ejemplo básico

```dax
WORKDAY.INTL(DATE(2025, 1, 1), 5, 1)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>2025-01-01, 5</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>2025-01-08</code></div>
</div>

### Ejemplo práctico

```dax
WORKDAY.INTL(DATE(2025, 1, 1), 5, "0000011")
```

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>StartDate BLANK devuelve BLANK.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Los valores vacíos o ausentes se representan como BLANK; una cadena vacía es distinta de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>BLANK se convierte en 0 y TRUE/FALSE en 1/0 cuando la función espera un número; el texto no numérico devuelve error.</td></tr>
  <tr><th>Errores</th><td>Devuelve un error si los argumentos no son válidos (número incorrecto de argumentos, tipo incompatible, división por cero o valor no finito).</td></tr>
  <tr><th>Contexto</th><td>Se evalúa en el contexto de filtro activo; las funciones de modelo propagan filtros y contexto según la semántica DAX.</td></tr>
  <tr><th>Límites del motor</th><td>Usa los tipos de dato estándar de Decode BI (números, decimales, fechas y texto UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>En casos límite, la función devuelve BLANK o un error descriptivo según corresponda.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.</td></tr>
</tbody></table>

