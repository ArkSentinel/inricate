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
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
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
  <tr><th>Estado</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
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
  <tr><th>Nulos y vacíos</th><td>Ravel representa los valores nulos o ausentes como BLANK; las cadenas vacias (&quot;&quot;) son distintas de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>Los argumentos numericos convierten BLANK a 0 y Boolean TRUE/FALSE a 1/0 cuando aplica coercion numerica; las funciones numericas escalares rechazan texto no numerico.</td></tr>
  <tr><th>Errores</th><td>Produce EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) o ModelError ante entradas invalidas.</td></tr>
  <tr><th>Contexto</th><td>Las funciones escalares se evaluan en el contexto de fila/filtro activo; las funciones de modelo interactuan con la propagacion de filtros y transicion de contexto segun especificacion.</td></tr>
  <tr><th>Límites del motor</th><td>Sujeto al perfil de tipos de Ravel (Number f64, Decimal escala 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.</td></tr>
</tbody></table>

<details class="fn-refs">
<summary>Referencias internas de implementación y pruebas</summary>

- Codigo fuente: `src/model/eval_scoped.rs:547`
- Pruebas: `tests/suite/dax_scenarios.rs`

</details>
