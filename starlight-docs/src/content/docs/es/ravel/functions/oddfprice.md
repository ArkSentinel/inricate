---
title: ODDFPRICE
description: "Devuelve el precio por cada $100 de un valor con primer periodo irregular."
sidebar:
  label: ODDFPRICE
---

<p class="fn-lead">Devuelve el precio por cada $100 de un valor con primer periodo irregular.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Financial</span>
  <span class="fn-badge"><strong>Retorno:</strong> Number</span>
  <span class="fn-badge fn-badge--local">Disponible</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
ODDFPRICE(Settlement, Maturity, Issue, FirstCoupon, Rate, Yld, Redemption, Frequency[, Basis])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>Settlement, Maturity, Issue, FirstCoupon, Rate, Yld, Redemption, Frequency, Basis</td></tr>
  <tr><th>Opcionales</th><td>Ninguno</td></tr>
  <tr><th>Tipos admitidos</th><td>Number / Date</td></tr>
  <tr><th>Tipo de retorno</th><td>Number</td></tr>
  <tr><th>Disponibilidad</th><td>Disponible</td></tr>
</tbody></table>

## Ejemplos

### Ejemplo básico

```dax
ODDFPRICE(DATE(2025,2,1), DATE(2026,1,1), DATE(2025,1,1), DATE(2025,7,1), 0.06, 0.05, 100, 2, 0)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>ODDFPRICE(DATE(2025,2,1), DATE(2026,1,1), DATE(2025,1,1), DATE(2025,7,1), 0.06, 0.05, 100, 2, 0)</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>Numeric price</code></div>
</div>

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>Blancos numericos se convierten a 0; fechas requeridas en blanco producen error.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Los valores vacíos o ausentes se representan como BLANK; una cadena vacía es distinta de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>BLANK se convierte en 0 y TRUE/FALSE en 1/0 cuando la función espera un número; el texto no numérico devuelve error.</td></tr>
  <tr><th>Errores</th><td>Devuelve un error si los argumentos no son válidos (número incorrecto de argumentos, tipo incompatible, división por cero o valor no finito).</td></tr>
  <tr><th>Contexto</th><td>Se evalúa en el contexto de filtro activo; las funciones de modelo propagan filtros y contexto según la semántica DAX.</td></tr>
  <tr><th>Límites del motor</th><td>Usa los tipos de dato estándar de Decode BI (números, decimales, fechas y texto UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>En casos límite, la función devuelve BLANK o un error descriptivo según corresponda.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.</td></tr>
</tbody></table>

