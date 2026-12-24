---
title: FORMAT
description: "Formatea Value como texto usando patrones numericos o de fecha predefinidos o personalizados."
sidebar:
  label: FORMAT
---

<p class="fn-lead">Formatea Value como texto usando patrones numericos o de fecha predefinidos o personalizados.</p>

<div class="fn-badges">
  <span class="fn-badge"><strong>Categoría:</strong> Text</span>
  <span class="fn-badge"><strong>Retorno:</strong> Text</span>
  <span class="fn-badge fn-badge--warn">Diferencia conocida</span>
  <span class="fn-badge"><strong>Desde:</strong> 0.4.0-alpha.1</span>
</div>

## Sintaxis

```dax
FORMAT(Value, FormatString[, LocaleName])
```

<table class="fn-kv-table"><tbody>
  <tr><th>Parámetros</th><td>Value, FormatString</td></tr>
  <tr><th>Opcionales</th><td>LocaleName</td></tr>
  <tr><th>Tipos admitidos</th><td>Any + Text</td></tr>
  <tr><th>Tipo de retorno</th><td>Text</td></tr>
  <tr><th>Disponibilidad</th><td>Diferencia conocida</td></tr>
</tbody></table>

## Ejemplos

### Ejemplo básico

```dax
FORMAT(1234.5, "#,##0.00")
```

<div class="fn-io-grid">
  <div class="fn-io-box"><span class="fn-io-label">Entrada</span><code>1234.5, &quot;#,##0.00&quot;</code></div>
  <div class="fn-io-box"><span class="fn-io-label">Resultado esperado</span><code>&quot;1,234.50&quot;</code></div>
</div>

### Ejemplo práctico

```dax
FORMAT(DATE(2025, 3, 15), "yyyy-mm-dd")
```

## Comportamiento y semántica

<table class="fn-kv-table"><tbody>
  <tr><th>Con BLANK</th><td>Value BLANK devuelve &quot;&quot;; FormatString BLANK usa General Number / General Date.</td></tr>
  <tr><th>Nulos y vacíos</th><td>Los valores vacíos o ausentes se representan como BLANK; una cadena vacía es distinta de BLANK.</td></tr>
  <tr><th>Conversiones</th><td>BLANK se convierte en 0 y TRUE/FALSE en 1/0 cuando la función espera un número; el texto no numérico devuelve error.</td></tr>
  <tr><th>Errores</th><td>Devuelve un error si los argumentos no son válidos (número incorrecto de argumentos, tipo incompatible, división por cero o valor no finito).</td></tr>
  <tr><th>Contexto</th><td>Se evalúa en el contexto de filtro activo; las funciones de modelo propagan filtros y contexto según la semántica DAX.</td></tr>
  <tr><th>Límites del motor</th><td>Usa los tipos de dato estándar de Decode BI (números, decimales, fechas y texto UTF-8).</td></tr>
  <tr><th>Casos límite</th><td>En casos límite, la función devuelve BLANK o un error descriptivo según corresponda.</td></tr>
  <tr><th>Compatibilidad DAX</th><td>Perfil fijo en-US unicamente; rechaza configuraciones regionales distintas de &quot;en-US&quot;.</td></tr>
</tbody></table>

