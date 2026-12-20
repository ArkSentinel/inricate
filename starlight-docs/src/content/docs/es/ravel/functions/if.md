---
title: IF
description: "Evalua LogicalTest y evalua de forma perezosa unicamente la rama seleccionada."
sidebar:
  label: IF
---

<p class="fn-lead">Evalua LogicalTest y evalua de forma perezosa unicamente la rama seleccionada.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Logical</span>
  <span class="fn-badge"><strong>Retorno:</strong> Any</span>
  <span class="fn-badge fn-badge--verified">SUPPORTED_VERIFIED</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
IF(LogicalTest, ValueIfTrue[, ValueIfFalse])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>LogicalTest, ValueIfTrue</td></tr>
  <tr><th>Opcionales</th><td>ValueIfFalse</td></tr>
  <tr><th>Tipos admitidos</th><td>Any</td></tr>
  <tr><th>Tipo de retorno</th><td>Any</td></tr>
  <tr><th>Estado</th><td><code>SUPPORTED_VERIFIED</code> (implemented)</td></tr>
</tbody></table>

## Ejemplos

### Clasificación por umbral

```dax
Nivel Margen =
IF([Margen %] >= 0.30, "Alto", "Estándar")
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>Margen % = 0.34</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>&quot;Alto&quot;</code></div>
</div>

Devuelve "Alto" cuando el margen es al menos 30%; en caso contrario devuelve "Estándar".

### Alerta de reposición de inventario

```dax
Estado Stock =
IF([OnHand] < [ReorderPoint], "Reponer", "OK")
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>OnHand = 12, ReorderPoint = 25</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>&quot;Reponer&quot;</code></div>
</div>

Como IF evalúa de forma perezosa, solo se calcula la rama elegida.

### Clasificación en varios tramos (IF anidado)

```dax
Tamaño Deal =
IF(
    [Monto] >= 100000, "Enterprise",
    IF([Monto] >= 25000, "Mid-Market", "SMB")
)
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>Monto = 42000</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>&quot;Mid-Market&quot;</code></div>
</div>

Para tres o más ramas discretas, SWITCH(TRUE(), ...) suele ser más legible.

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>LogicalTest BLANK se trata como FALSE; ValueIfFalse omitido devuelve BLANK().</td></tr>
  <tr><th>Nulos y vacíos</th><td>Ravel representa los valores nulos o ausentes como BLANK; las cadenas vacias (&quot;&quot;) son distintas de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>Los argumentos numericos convierten BLANK a 0 y Boolean TRUE/FALSE a 1/0 cuando aplica coercion numerica; las funciones numericas escalares rechazan texto no numerico.</td></tr>
  <tr><th>Errores</th><td>Produce EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) o ModelError ante entradas invalidas.</td></tr>
  <tr><th>Contexto</th><td>Las funciones escalares se evaluan en el contexto de fila/filtro activo; las funciones de modelo interactuan con la propagacion de filtros y transicion de contexto segun especificacion.</td></tr>
  <tr><th>Límites del motor</th><td>Sujeto al perfil de tipos de Ravel (Number f64, Decimal escala 4, Date 1900-03-01..9999-12-31, Text UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.</td></tr>
</tbody></table>

## Funciones relacionadas

[`IF.EAGER`](../if-eager/), [`SWITCH`](../switch/)

<details class="fn-refs">
<summary>Referencias internas de implementación y pruebas</summary>

- Codigo fuente: `src/runtime/mod.rs:463, src/runtime/logic.rs:79`
- Pruebas: `tests/suite/dax_syntax.rs`

</details>
