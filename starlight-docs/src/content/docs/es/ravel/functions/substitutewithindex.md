---
title: SUBSTITUTEWITHINDEX
description: "Semi-union izquierda que reemplaza columnas comunes por un indice en base 0 hacia IndexTable."
sidebar:
  label: SUBSTITUTEWITHINDEX
---

<p class="fn-lead">Semi-union izquierda que reemplaza columnas comunes por un indice en base 0 hacia IndexTable.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Table Manipulation</span>
  <span class="fn-badge"><strong>Retorno:</strong> Table</span>
  <span class="fn-badge fn-badge--local">SUPPORTED_LOCAL_ONLY</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
SUBSTITUTEWITHINDEX(Table, IndexColName, IndexTable[, OrderExpr, Dir...])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>Table, IndexColName, IndexTable, OrderExpr, Dir...</td></tr>
  <tr><th>Opcionales</th><td>Ninguno</td></tr>
  <tr><th>Tipos admitidos</th><td>Table / Column / Expression</td></tr>
  <tr><th>Tipo de retorno</th><td>Table</td></tr>
  <tr><th>Estado</th><td><code>SUPPORTED_LOCAL_ONLY</code> (implemented)</td></tr>
</tbody></table>

## Ejemplos

Esta función no tiene aún un ejemplo ampliado registrado. Consulta la sintaxis anterior y los tests de Ravel.

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>Consulte la semantica de evaluacion tabular de Ravel.</td></tr>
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

- Codigo fuente: `src/model/table_rows/derived.rs:720`
- Pruebas: `tests/suite/table_expr_edges.rs`

</details>
