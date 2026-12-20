---
title: IF.EAGER
description: "Evalua ambas ramas de resultado antes de evaluar LogicalTest y devuelve la rama seleccionada."
sidebar:
  label: IF.EAGER
---

<p class="fn-lead">Evalua ambas ramas de resultado antes de evaluar LogicalTest y devuelve la rama seleccionada.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Logical</span>
  <span class="fn-badge"><strong>Retorno:</strong> Any</span>
  <span class="fn-badge fn-badge--local">SUPPORTED_LOCAL_ONLY</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
IF.EAGER(LogicalTest, ValueIfTrue[, ValueIfFalse])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>LogicalTest, ValueIfTrue</td></tr>
  <tr><th>Opcionales</th><td>ValueIfFalse</td></tr>
  <tr><th>Tipos admitidos</th><td>Any</td></tr>
  <tr><th>Tipo de retorno</th><td>Any</td></tr>
  <tr><th>Estado</th><td><code>SUPPORTED_LOCAL_ONLY</code> (implemented)</td></tr>
</tbody></table>

## Ejemplos

### Ejemplo básico

```dax
IF.EAGER(10 > 5, 1, 2)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>10 &gt; 5</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>1</code></div>
</div>

### Ejemplo práctico

```dax
IF.EAGER([Flag], [MeasureA], [MeasureB])
```

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>Misma semantica de resultado que IF, pero ambas ramas se evaluan de forma ansiosa.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Ravel representa los valores nulos o ausentes como BLANK; las cadenas vacias (&quot;&quot;) son distintas de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>Los argumentos numericos convierten BLANK a 0 y Boolean TRUE/FALSE a 1/0 cuando aplica coercion numerica; las funciones numericas escalares rechazan texto no numerico.</td></tr>
  <tr><th>Errores</th><td>Produce EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) o ModelError ante entradas invalidas.</td></tr>
  <tr><th>Contexto</th><td>Las funciones escalares se evaluan en el contexto de fila/filtro activo; las funciones de modelo interactuan con la propagacion de filtros y transicion de contexto segun especificacion.</td></tr>
  <tr><th>Límites del motor</th><td>Sujeto al perfil de tipos de Ravel (Number f64, Decimal escala 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.</td></tr>
</tbody></table>

## Funciones relacionadas

[`IF`](../if/), [`SWITCH`](../switch/)

<details class="fn-refs">
<summary>Referencias internas de implementación y pruebas</summary>

- Codigo fuente: `src/runtime/mod.rs:463, src/runtime/logic.rs:79`
- Pruebas: `tests/suite/dax_syntax.rs`

</details>
