---
title: CALCULATE
description: "Evalua Expression en un contexto de filtro modificado y realiza transicion de contexto de fila."
sidebar:
  label: CALCULATE
---

<p class="fn-lead">Evalua Expression en un contexto de filtro modificado y realiza transicion de contexto de fila.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Filter &amp; Context</span>
  <span class="fn-badge"><strong>Retorno:</strong> Scalar or Table</span>
  <span class="fn-badge fn-badge--verified">Disponible</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
CALCULATE(Expression[, Filter1, ...])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>Expression, Filter1, ...</td></tr>
  <tr><th>Opcionales</th><td>Ninguno</td></tr>
  <tr><th>Tipos admitidos</th><td>Model / Table / Column</td></tr>
  <tr><th>Tipo de retorno</th><td>Scalar or Table</td></tr>
  <tr><th>Disponibilidad</th><td>Disponible</td></tr>
</tbody></table>

## Ejemplos

### Filtro sobre una medida

```dax
Ventas Oeste =
CALCULATE(
    SUM(FactSales[Amount]),
    DimStore[Region] = "West"
)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>FactSales con cualquier segmentador activo</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>Suma de Amount solo para la región West</code></div>
</div>

Reemplaza filtros previos sobre DimStore[Region] conservando los demás filtros activos.

### Participación sobre el total

```dax
Participación % =
DIVIDE(
    SUM(FactSales[Amount]),
    CALCULATE(SUM(FactSales[Amount]), ALL(DimProduct))
)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>Filtro activo en DimProduct[Category]</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>Ingresos de la categoría / total productos</code></div>
</div>

ALL(DimProduct) elimina los filtros de producto dentro de CALCULATE para calcular el denominador.

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>Consulte la semantica del modelo de evaluacion de Ravel para el manejo de BLANK.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Los valores vacíos o ausentes se representan como BLANK; una cadena vacía es distinta de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>BLANK se convierte en 0 y TRUE/FALSE en 1/0 cuando la función espera un número; el texto no numérico devuelve error.</td></tr>
  <tr><th>Errores</th><td>Devuelve un error si los argumentos no son válidos (número incorrecto de argumentos, tipo incompatible, división por cero o valor no finito).</td></tr>
  <tr><th>Contexto</th><td>Se evalúa en el contexto de filtro activo; las funciones de modelo propagan filtros y contexto según la semántica DAX.</td></tr>
  <tr><th>Límites del motor</th><td>Usa los tipos de dato estándar de Decode BI (números, decimales, fechas y texto UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>En casos límite, la función devuelve BLANK o un error descriptivo según corresponda.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.</td></tr>
</tbody></table>

