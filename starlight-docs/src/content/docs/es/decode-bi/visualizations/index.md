---
title: Visualizaciones
description: "Guía de los tipos de visual disponibles en Decode BI y cuándo usar cada uno."
sidebar:
  label: Descripción general
---

Decode BI incluye los visuales que necesitas para construir un informe completo sin salir de la app. Todos comparten el mismo formato (título, colores, etiquetas, leyenda, ejes), filtrado cruzado y exportación.

## Elige el visual según tu pregunta

| Quiero… | Usa | Notas |
|---|---|---|
| Ver una cifra clave y su objetivo | [Tarjeta KPI](./kpi/) | Muestra el valor principal, comparación con meta y tendencia mensual si se configura. |
| Ver cómo cambia algo en el tiempo | [Líneas](./line/) o [Área](./area/) | Ideal para meses, trimestres o años. |
| Comparar categorías | [Barras](./bar/) o [Columnas](./bar/) | Ordenables por valor; colores por categoría. |
| Ver partes de un total | [Anillo](./donut/), [Circular](./pie/), [Embudo](./funnel/) o [Treemap](./treemap/) | Para pocas categorías; evita muchos sectores. |
| Ver detalle numérico | [Tabla](./table/) o [Matriz](./matrix/) | La matriz admite jerarquías y subtotales. |
| Ver evolución y comparación | [Barras apiladas](./stacked-bar/), [Columnas apiladas](./stacked-column/) o [Combinado doble eje](./combo-dual-axis/) | Útil para margen, volumen y objetivo. |
| Ver distribución | [Histograma](./histogram/) o [Diagrama de caja](./boxplot/) | Resume la dispersión y valores atípicos. |
| Ver contribución acumulada | [Cascada](./waterfall/) | Desglosa cambios positivos y negativos. |
| Ver relación entre dos medidas | [Dispersión](./scatter/) | Dos medidas por punto. |
| Ver ubicación geográfica | [Mapa](./map/) | Requiere un activo GeoJSON en el proyecto. |
| Ver detalle en miniatura | [Minigráfico](./sparkline/) o [Múltiplos pequeños](./small-multiples/) | Tendencias compactas por categoría. |
| Filtrar la página | [Segmentador](./slicer/) | En macOS clic; en iPad toque. Cmd/Ctrl+clic para selección múltiple. |
| Añadir texto, títulos o formas | [Texto](./text/), [Forma](./shape/), [Imagen](./image/) o [Botón](./button/) | Elementos estáticos para dar contexto o navegar. |
| Ver un indicador contra un rango | [Indicador](./gauge/) | Un valor con mínimo, máximo y objetivo. |

## Consejos de diseño

- **Una idea por visual:** si necesita dos títulos para entenderse, probablemente sean dos visuales.
- **Pocos colores:** usa el color para destacar lo importante, no para decorar. En Decode BI los temas aplican colores accesibles.
- **Etiquetas claras:** activa etiquetas de datos cuando el valor exacto importe; desactiva la leyenda si cada barra ya tiene su categoría.
- **Títulos con contexto:** «Ingresos mensuales · 2026» se entiende mejor que «Gráfico 1».
- **Filtros visibles:** coloca los segmentadores a la izquierda y prueba la página con distintos filtros antes de compartirla.

## Formato y accesibilidad

- Elige un tema claro u oscuro con contraste suficiente para el texto y las series.
- No dependas solo del color: acompáñalo de etiquetas, iconos o texto (por ejemplo, «+2,4 %»).
- Mantén el texto de etiquetas y ejes a un tamaño legible; evita saturar una página.

Las páginas individuales de cada visual describen sus propiedades y opciones disponibles.
