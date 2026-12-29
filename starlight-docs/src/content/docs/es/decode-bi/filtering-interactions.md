---
title: Filtros e interacciones
description: Filtra los datos del informe en Decode BI con tarjetas de filtro, segmentadores, filtro cruzado, resaltado cruzado y ajustes de interacción — además de marcadores y estado guardado de filtros.
sidebar:
  label: Filtros e interacciones
  order: 8
---

Los informes se vuelven útiles cuando el lector puede acotar los datos. Decode BI ofrece tres capas de filtrado: filtros persistentes (ámbito informe, página o visual), segmentadores en la página y clic en vivo entre visuales (filtro cruzado o resaltado cruzado).

![Página de informe de Decode BI con un segmentador y dos visuales; al hacer clic en un visual se filtra el otro](/docs/bi/images/docs/report-es.webp)

## Tarjetas de filtro (informe, página y visual)

Abre el panel **Filtros** en el dock derecho (o la pestaña **Filtros** del inspector, `Option+Cmd+4`). Cada filtro es una tarjeta con su propio ámbito.

1. Elige el **Ámbito**: **Informe** (todas las páginas), **Página** (página actual) o **Visual** (un visual de la página).
2. Elige la **Columna del filtro** y el **Operador**.
3. Completa el valor y aplica:
   - Operadores de texto: **Es**, **No es**, **Contiene**, **No contiene**, **Empieza por**, **Termina en**, **Está en blanco**, **No está en blanco**.
   - Operadores numéricos y de fecha: **= Igual a**, **> Mayor que**, **>= Mayor o igual**, **< Menor que**, **<= Menor o igual**.
   - Listas de valores: marca valores en **Valores** (usa **Buscar valores** para acotar listas largas) y pulsa **Incluir seleccionados** o **Excluir seleccionados**; **Aplicar filtro en blanco** filtra los valores en blanco.
4. Haz clic en **Aplicar filtro**. La tarjeta muestra **Aplicados** y el filtro se añade a la consulta de ese ámbito.
5. Gestiona las tarjetas: **Bloquear** impide quitar el filtro hasta que lo **Desbloquees**; **Ocultar** mantiene el filtro activo pero oculta su tarjeta; **Borrar todos los filtros** elimina los filtros de ese ámbito.

> Una tarjeta de filtro es persistente: se guarda con el proyecto y se aplica cada vez que se abre el informe.

## Segmentadores

Un segmentador es un visual que filtra otros visuales de la misma página.

1. Añade un visual y elige **Segmentador** (categoría **KPI y tablas** o desde la galería).
2. Vincula una columna en **Categoría** — por ejemplo `Productos[Categoría]` — y coloca el visual.
3. Haz clic en uno o más valores del segmentador para filtrar los visuales de la página. Borra la selección para volver a mostrar todos los valores.
4. Selecciona el segmentador para ajustar sus opciones (por ejemplo el modo de selección o el formato) en el panel **Visualizaciones**.
5. Los segmentadores vinculados a la misma columna y tipo de datos en páginas distintas se mantienen sincronizados cuando comparten grupo de sincronización, de modo que una elección de una página puede pasar a otra.

## Filtro cruzado y resaltado cruzado

Al hacer clic en una marca, barra, punto, fila de tabla o celda de matriz de un visual se selecciona y afecta a otros visuales de la misma página:

| Modo | Qué hace el visual de destino |
|---|---|
| **Filtro cruzado** (predeterminado) | Muestra solo los datos que coinciden con la selección |
| **Resaltado cruzado** | Mantiene el visual completo y resalta el subconjunto que coincide; los visuales de barras, líneas y dispersión de una serie atenúan el resto |
| **Ninguna** | Ignora las selecciones del visual de origen |

Un visual nunca se filtra a sí mismo. Para limpiar una selección en vivo, haz clic en una zona vacía del lienzo o pulsa `Escape`.

## Configurar interacciones

Puedes elegir por pareja de visuales cómo afecta uno al otro.

### Modo Editar interacciones

1. En la vista **Informe**, haz clic en **Editar interacciones** en el banner del lienzo (o usa el submenú **Interacciones** del menú contextual de un visual).
2. Haz clic en un visual para elegirlo como **origen**. Un borde de color lo marca.
3. Haz clic en cada visual de destino para recorrer sus modos: **Filtro cruzado**, **Resaltado cruzado** y **Ninguna**. El lienzo muestra una confirmación como `Origen → Destino: Filtro cruzado`.
4. Haz clic en **Terminar** o pulsa `Escape` para salir.

### Desde el panel Formato

1. Selecciona el visual de origen y abre el panel **Visualizaciones** a la derecha.
2. En **Interacciones del visual**, elige el **Visual de destino** y el **Modo**.
3. Haz clic en **Aplicar interacción**. Usa **Restablecer interacción** en el menú contextual para devolver una pareja al valor predeterminado.

## Profundizar, ordenar y capas

- **Profundizar** — en visuales categóricos con una **Jerarquía de profundización** configurada, usa **Bajar nivel**, **Subir nivel** y **Restablecer** en el panel Visualizaciones o en el menú contextual del visual.
- **Ordenar** — haz clic derecho en una tabla o matriz y usa el submenú **Ordenar** (**Ascendente**, **Descendente**, **Quitar orden**) sobre una columna o medida.
- **Panel Selección** — `Option+Cmd+L` abre **Selección** con los visuales de la página de atrás hacia delante; usa **Mostrar**, **Ocultar**, **Bloquear**, **Desbloquear**, **Traer adelante**, **Enviar atrás**, **Agrupar** y **Desagrupar**.
- **Editar frente a Vista** — el banner del lienzo alterna entre los modos **Editar** y **Vista**; usa **Vista** para probar el informe como lo vería un lector.

## Marcadores y presentaciones

Los marcadores capturan el estado de una página para poder volver a él o presentarlo.

1. Elige **Visualización > Marcadores > Guardar marcador…**.
2. Escribe un **Nombre del marcador** y, opcionalmente, una **Carpeta o grupo**, y guarda.
3. Aplica un marcador desde el submenú **Marcadores**; elimínalo con **Quitar marcador**.

Un marcador guarda los filtros de la página, los estados de profundización por visual y los visuales ocultos. Para una presentación guiada, abre **Presentación** (`Shift+Cmd+P`) — o **Visualización > Presentación** — y añade páginas y marcadores como paradas, elige avance manual o un intervalo automático (5–3600 segundos) e inicia la presentación.

## Cómo se guarda el estado

| Estado | Dónde vive | Cuándo se borra |
|---|---|---|
| Tarjetas de filtro de informe, página y visual | Se guardan en el proyecto con la página | Se eliminan con **Borrar todos los filtros**, con **quitar** en una tarjeta o desde su menú contextual |
| Selección del segmentador | Selección en vivo de la página | Borra la selección del segmentador o pulsa **Limpiar** donde se ofrezca |
| Selección de filtro o resaltado cruzado | Selección en vivo de la vista actual | Haz clic en el lienzo vacío o pulsa `Escape` |
| Modos de interacción (Filtro cruzado, Resaltado cruzado, Ninguna) | Se guardan en la definición de la página para cada pareja origen/destino | **Restablecer interacción** o volver al modo predeterminado |
| Marcadores | Se guardan en el proyecto | **Quitar marcador** |

## Mensajes frecuentes

| Mensaje | Causa | Qué hacer |
|---|---|---|
| “Escribe un valor con el que comparar.” | Filtro de texto o numérico sin valor | Escribe un valor o elige valores de la lista |
| “Escribe un número para esta columna.” | Se escribió un valor no numérico en una columna numérica | Escribe un número |
| “Marca al menos un valor para excluir.” | Filtro de exclusión sin valores marcados | Marca al menos un valor |
| “Selecciona al menos un valor.” | Filtro de lista aplicado sin nada seleccionado | Selecciona uno o más valores |
| “No hay valores: importa primero las filas de la tabla.” | La columna no tiene valores cargados | Importa o actualiza la tabla |
| “Añade otro visual para configurar interacciones.” | Interacción pedida en una página con un solo visual | Añade un segundo visual |
| “Este operador necesita una capacidad del motor que no está disponible.” | Operador no admitido para esa columna | Usa un operador admitido |

## Siguientes pasos

- [Visualizaciones](../visualizations/)
- [Modelo semántico y medidas DAX](../semantic-modeling/)
- [Exportar e imprimir](../exporting/)
- [Atajos de teclado](../shortcuts/)
