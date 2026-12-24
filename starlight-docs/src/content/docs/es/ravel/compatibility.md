---
title: Compatibilidad con DAX
description: "Qué funciones y comportamientos DAX puedes usar en Decode BI, qué significan las etiquetas de disponibilidad y dónde consultar las diferencias."
sidebar:
  label: Compatibilidad con DAX
---

Decode BI usa su propio motor DAX local. No requiere Power BI Desktop, SSAS ni conexión a Internet. La referencia de funciones está pensada para ayudarte a encontrar la función que necesitas y entender su comportamiento; **no es un informe de certificación ni una promesa de paridad total con otros productos**.

## Qué significan las etiquetas

Cada función de la [referencia DAX](../functions/) muestra una etiqueta de disponibilidad:

| Etiqueta | Qué significa para ti |
|---|---|
| **Disponible** | Puedes usar la función en tus medidas y consultas. Tiene ejemplos y comportamiento documentado en su página. |
| **Soporte parcial** | Funciona para los casos documentados; algunas variantes o combinaciones avanzadas pueden no estar soportadas todavía. |
| **Diferencia conocida** | Funciona, pero en algún caso concreto se comporta de forma distinta a como podrías esperarlo viniendo de DAX de Microsoft. La página de la función explica el detalle. |
| **Extensión de Decode BI** | Es una función propia de Decode BI que no existe en DAX estándar. |
| **No disponible** | No está implementada en la versión actual. |

## Lo que puedes esperar

- La mayoría de funciones habituales de agregación, lógica, texto, fecha, matemáticas, estadística, finanzas y contexto de filtro están disponibles.
- Algunas funciones avanzadas de ventana, grupos de cálculo, columnas calculadas y seguridad a nivel de fila tienen límites documentados.
- Los casos límite (división por cero, valores `BLANK`, texto no numérico o fechas fuera de rango) devuelven un resultado definido o un error explicativo; consulta la página de cada función.
- Si una función no aparece o marca **No disponible**, puedes plantear una alternativa con las funciones disponibles o consultar con soporte.

## Buenas prácticas al migrar medidas

1. Empieza por las funciones de la tabla de tu área (agregados, `CALCULATE`, `FILTER`, inteligencia de tiempo).
2. Prueba las medidas con el botón **Validar** del editor de medidas o con la vista **Consulta DAX**.
3. Si una función marca **Soporte parcial** o **Diferencia conocida**, revisa su página y prueba un caso representativo con tus propios datos antes de depender de ella.
4. Para cálculos de negocio críticos, documenta la medida y compárala con una fuente independiente (Excel, base de datos o informe existente).

> **Nota de transparencia:** Decode BI no está certificado por Microsoft ni afiliado a Power BI. Las referencias a DAX y a funciones de hoja de cálculo se usan solo para describir el lenguaje de fórmulas.
