---
title: Visualizaciones
description: Cómo añadir, vincular, dar formato e interactuar con visuales en Decode BI — campos, formato, capas analíticas y tabla de los 27 tipos de visual con la pregunta que responde cada uno y sus campos mínimos.
sidebar:
  label: Visualizaciones
  order: 7
---

Los visuales son los bloques que construyen una página de informe. Cada uno responde a una pregunta concreta sobre tus datos. Esta página explica cómo colocar un visual, vincular campos, darle formato y elegir el tipo adecuado; cada visual tiene su propia página de referencia enlazada desde la tabla del final.

## Añadir un visual

1. Abre la vista **Informe** (`Cmd+1`).
2. Haz clic en **Añadir visual** en la barra de herramientas, elige **Añadir > Añadir visual** (`Option+Cmd+N`) o pulsa **Nuevo visual** en la cinta. Se abre la hoja **Añadir visual**.
3. Elige una **categoría** a la izquierda — **Comparación**, **Tendencia y combinados**, **Composición**, **Distribución**, **KPI y tablas** o **Avanzados y mapa** — y haz clic en un visual de la galería. Debajo verás una descripción del visual.
4. En **Campos**, elige los datos necesarios:
   - **Categoría** (o **Etapa** para un embudo, **A lo largo** para un minigráfico) — la columna que agrupa los valores.
   - **Valores** — una o más medidas (algunos visuales usan **Valor 1**, **Valor 2**, **Objetivo**, **Segunda medida** o **Filas** / **Columnas** para una matriz).
   - **Leyenda** — opcionalmente divide una medida por una segunda columna. No todos los visuales admiten leyenda; no puedes combinar una leyenda con varias medidas.
5. Haz clic en **Colocar visual**. Arrástralo en la página para moverlo, arrastra sus bordes para redimensionarlo y usa **Lienzo > Alinear**, **Distribuir** y **Orden** para organizarlo.

También puedes modificar un visual existente: selecciónalo y edita sus campos en el panel **Visualizaciones**, pestaña **Compilar objeto visual**, o haz clic derecho para **Duplicar visual**, **Eliminar visual**, **Agrupar**, **Desagrupar** y las opciones de ordenación de tablas y matrices.

![Panel Visualizaciones con la pestaña Compilar objeto visual y los campos Eje X / Categoría, Eje Y / Valores y Leyenda / Serie](/docs/bi/images/docs/visuals-es.webp)

## Campos del visual

| Campo | También aparece como | Qué poner |
|---|---|---|
| **Eje X / Categoría** | **Categoría**, **Etapa**, **Agrupar por** | Una columna de texto o fecha que define los grupos del eje o las filas |
| **Eje Y / Valores** | **Valores**, **Valor 1**, **Valor 2**, **Medida** | Una o más medidas para representar o resumir |
| **Leyenda / Serie** | **Leyenda** | Segunda columna de agrupación opcional que divide una medida en series |

Si un visual necesita dos medidas (por ejemplo **Gráfico de dispersión**, **Combinado (doble eje)** o **Indicador** con objetivo), la hoja muestra **Valor 2**, **Segunda medida** u **Objetivo**. Un **Segmentador** necesita una columna y ninguna medida. Los elementos estáticos (**Texto**, **Forma**, **Imagen**, **Botón**, **Navegador de páginas**) no necesitan campos.

## Dar formato a un visual

Selecciona un visual y abre el panel **Visualizaciones** a la derecha:

- Pestaña **Formato** — título, leyenda, etiquetas de datos, ejes, colores de serie, formato condicional, fondo de tarjeta, borde, formatos de número y fecha y más. Usa **Filtrar propiedades** para encontrar un ajuste. Algunas secciones solo aparecen en visuales compatibles.
- Pestaña **Analítica** — superposiciones para **Gráfico de líneas** y **Gráfico de dispersión**: **Previsión** (horizonte 1–12, banda de confianza 90/95/99 %), **Anomalías** (umbral), **Línea de medida** y resúmenes estadísticos. Otros tipos muestran un aviso de que las capas solo están disponibles en visuales de líneas y dispersión.
- **Etiquetas de datos** — actívalas con **Mostrar etiquetas de datos**; elige el **Contenido de etiqueta** (Valor, Porcentaje del total, Categoría, Serie) y la posición cuando esté disponible.
- **Formato condicional** — añade reglas (umbral, escala de color o conjunto de iconos) para una medida objetivo con **Añadir regla**; quítalas con **Limpiar reglas**.
- **Jerarquía de profundización** — activa la profundización en un visual categórico, configura dos o más columnas ordenadas en **Configurar jerarquía de profundización…** y usa bajar nivel, subir nivel y restablecer.
- **Tooltip personalizado** — añade un título y campos extra, y pulsa **Aplicar tooltip**.
- **Opciones de tabla y matriz** — **Diseño de tabla**, anchos de columna, **Ajustar texto**, **Cabecera fija**, **Valores en filas (P&L)**, **Negativos contables** y preajustes IBCS.
- **Tema del informe** — elige un preajuste en **Visualización > Tema del informe** (por ejemplo **Decode BI predeterminado**, **Editorial claro (Aurora)**, **Ejecutivo oscuro (Índigo)**) o **Importar tema…** / **Exportar tema…** para archivos de tema compatibles con Power BI. El ámbito del tema puede ser todo el informe, una página o un visual.

## Elegir el visual adecuado

Usa esta tabla para elegir un visual según la pregunta que quieras responder. Se listan los 27 tipos documentados; la galería **Añadir visual** ofrece además variantes como barras y columnas agrupadas y 100 % apiladas, áreas 100 % apiladas, tarjeta de varias filas, gráfico de cintas, árbol de descomposición e influenciadores clave.

| Visual (EN / ES) | Pregunta que responde | Campos mínimos | Referencia |
|---|---|---|---|
| Table / Tabla | ¿Cuáles son las filas y los valores exactos? | 1 columna + 1+ medidas | [Table](table/) |
| Card / Tarjeta | ¿Cuál es el número principal? | 0 columnas + 1 medida (la primera se muestra) | [Card (KPI)](kpi/) |
| Bar chart / Gráfico de barras | ¿Cómo se comparan las categorías? | 1–2 columnas + 1+ medidas | [Bar chart](bar/) |
| Line chart / Gráfico de líneas | ¿Cómo cambia un valor a lo largo de un eje ordenado? | 1 columna + 1+ medidas | [Line chart](line/) |
| Area chart / Gráfico de área | ¿Cuál es la tendencia y el volumen que hay detrás? | 1 columna + 1+ medidas | [Area chart](area/) |
| Matrix / Matriz | ¿Cómo se desglosan los valores por filas y columnas? | 1–2 columnas + 1+ medidas (1 con dos claves) | [Matrix](matrix/) |
| Scatter chart / Gráfico de dispersión | ¿Se correlacionan dos medidas? | 1 columna + exactamente 2 medidas | [Scatter chart](scatter/) |
| Slicer / Segmentador | ¿Qué valores deben filtrar la página? | 1 columna + 0 medidas | [Slicer](slicer/) |
| Histogram / Histograma | ¿Cómo se distribuyen los valores en intervalos? | 1 columna + 1+ medidas (la primera se agrupa) | [Histogram](histogram/) |
| Boxplot / Diagrama de caja | ¿Cuáles son los cuartiles, la mediana y la dispersión? | 1 columna + 1+ medidas (la primera se resume) | [Boxplot](boxplot/) |
| Waterfall chart / Gráfico de cascada | ¿Qué contribuciones positivas y negativas construyen el total? | 1 columna + 1+ medidas | [Waterfall chart](waterfall/) |
| Treemap / Mapa de árbol | ¿Cómo se reparte un total en categorías anidadas? | 1–2 columnas + 1+ medidas | [Treemap](treemap/) |
| Stacked bar chart / Gráfico de barras apiladas | ¿Cómo son los totales parte-todo en horizontal? | 1–2 columnas + 1+ medidas | [Stacked bar chart](stacked-bar/) |
| Stacked column chart / Gráfico de columnas apiladas | ¿Cómo son los totales parte-todo en vertical? | 1–2 columnas + 1+ medidas | [Stacked column chart](stacked-column/) |
| Combo (dual axis) / Combinado (doble eje) | ¿Cómo se mueven juntas dos medidas de escalas distintas? | 1 columna + 1+ medidas (2 recomendadas) | [Combo (dual axis)](combo-dual-axis/) |
| Pie chart / Gráfico circular | ¿Cómo se divide un total en porciones? | 1 columna + 1+ medidas | [Pie chart](pie/) |
| Donut chart / Gráfico de dona | ¿Cómo se divide un total en porciones de anillo? | 1 columna + 1+ medidas | [Donut chart](donut/) |
| Gauge / Indicador | ¿Cuánto falta para alcanzar un objetivo? | 0 columnas + 1+ medidas (hasta 2 usadas) | [Gauge](gauge/) |
| Funnel chart / Gráfico de embudo | ¿Cómo caen las etapas secuenciales? | 1 columna + 1+ medidas | [Funnel chart](funnel/) |
| Sparkline / Minigráfico | ¿Cuál es la tendencia compacta de cada categoría? | exactamente 2 columnas + 1 medida | [Sparkline](sparkline/) |
| Small multiples / Múltiplos pequeños | ¿Cómo se compara la tendencia entre grupos? | 2 columnas + 1 medida | [Small multiples](small-multiples/) |
| Map / Mapa | ¿Dónde están los valores geográficamente? | 1 columna + 1 medida | [Map](map/) |
| Text / Texto | ¿Qué título o nota estática debe mostrar la página? | ninguno | [Text](text/) |
| Shape / Forma | ¿Qué elemento visual estático debe decorar la página? | ninguno | [Shape](shape/) |
| Image / Imagen | ¿Qué imagen estática debe mostrar la página? | ninguno | [Image](image/) |
| Button / Botón | ¿Qué control de acción estático debe mostrar la página? | ninguno | [Button](button/) |
| Page navigator / Navegador de páginas | ¿Cómo se mueve el lector entre páginas? | ninguno | [Page navigator](page-navigator/) |

## Visuales especiales

- **Mapa** — elige un modo de dibujo (**Coropletas**, **Contorno** o **Burbujas (latitud/longitud)**). Para coropletas, importa un **Activo de geometría** GeoJSON local con **Importar GeoJSON…** e indica la **Propiedad del elemento** que coincide con la columna de agrupación. Para burbujas, elige columnas de latitud y longitud; los nombres de lugar no se geocodifican sin conexión. Hay un mapa mundial incluido para uso sin conexión.
- **Segmentador** — vincula una columna y haz clic en valores para filtrar la página; consulta [Filtros e interacciones](../filtering-interactions/).
- **Capas analíticas** — solo en **Gráfico de líneas** y **Gráfico de dispersión**; consulta las páginas [Line chart](line/) y [Scatter chart](scatter/).
- **Visuales declarativos** — **Datos > Editor Declarativo de Visuales...** y los mosaicos **Vega-Lite** / **Map 110m** del panel Visualizaciones ofrecen especificaciones Vega-Lite declarativas y el mapa mundial 110m incluido.

## Mensajes frecuentes

| Mensaje | Causa | Qué hacer |
|---|---|---|
| “Elige una medida primero.” | Un visual necesita una medida | Créala en la barra lateral y selecciónala |
| “Elige una columna de agrupación para un visual categórico.” | Categoría está vacía | Elige una columna para **Categoría** |
| “Un gráfico de dispersión necesita dos medidas.” | Dispersión con menos de dos valores | Añade dos medidas |
| “La columna de leyenda debe ser distinta de la categoría.” | Misma columna para leyenda y categoría | Elige otra columna de leyenda |
| “Usa una medida o una columna de leyenda, pero no ambas.” | Varias medidas combinadas con una leyenda | Usa una medida con leyenda, o varias medidas sin ella |
| “Elige como máximo N medidas para este visual.” | Demasiados valores para el tipo de visual | Quita medidas sobrantes o cambia el tipo de visual |
| “El informe no tiene ninguna página donde colocar.” | No existe ninguna página | Añade una página con **Archivo > Nueva página…** |
| “Los visuales solo se pueden pegar en la página desde la que se copiaron.” | Pegar un visual en otra página | Duplica o añade el visual en la página de destino |
| “Selecciona al menos dos visuales para agruparlos.” | Agrupar con menos de dos seleccionados | Selecciona dos o más visuales |
| “Las capas analíticas solo están disponibles en visuales de líneas y dispersión.” | Analítica aplicada a otro tipo | Usa un gráfico de líneas o de dispersión |

## Siguientes pasos

- [Filtros e interacciones](../filtering-interactions/)
- [Modelo semántico y medidas DAX](../semantic-modeling/)
- [Exportar e imprimir](../exporting/)
- [Tutoriales](../../tutorials/)
