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
  <span class="fn-badge fn-badge--verified">Disponible</span>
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
  <tr><th>Disponibilidad</th><td>Disponible</td></tr>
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
  <tr><th>Nulos y vacíos</th><td>Los valores vacíos o ausentes se representan como BLANK; una cadena vacía es distinta de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>BLANK se convierte en 0 y TRUE/FALSE en 1/0 cuando la función espera un número; el texto no numérico devuelve error.</td></tr>
  <tr><th>Errores</th><td>Devuelve un error si los argumentos no son válidos (número incorrecto de argumentos, tipo incompatible, división por cero o valor no finito).</td></tr>
  <tr><th>Contexto</th><td>Se evalúa en el contexto de filtro activo; las funciones de modelo propagan filtros y contexto según la semántica DAX.</td></tr>
  <tr><th>Límites del motor</th><td>Usa los tipos de dato estándar de Decode BI (números, decimales, fechas y texto UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>En casos límite, la función devuelve BLANK o un error descriptivo según corresponda.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.</td></tr>
</tbody></table>

## Funciones relacionadas

[`IF.EAGER`](../if-eager/), [`SWITCH`](../switch/)

