---
title: Primeros pasos con Decode BI
description: "Crea un proyecto, importa datos, prepara tablas, crea medidas y visuales, filtra, guarda y exporta tu primer informe."
sidebar:
  label: Primeros pasos
---

Esta guía recorre el flujo completo para crear tu primer informe en Decode BI. Los mismos pasos funcionan en **macOS** y en **iPad**.

## 1. Crea un proyecto

1. Abre Decode BI y pulsa **Nuevo proyecto** (o **Archivo > Nuevo proyecto…**).
2. Escribe un nombre y elige la carpeta donde guardarlo.
3. Se abrirá un proyecto vacío con una página de informe.

Cada proyecto guarda el modelo, los datos, los informes y el historial en una carpeta local. Puedes abrirlo después desde **Abrir reciente** o desde el selector de archivos.

## 2. Importa tus datos

1. Pulsa **Importar datos** (o **Archivo > Importar…**).
2. Elige el origen: **CSV**, **Excel**, **SQLite**, **Parquet** o **JSON**.
3. Revisa la vista previa del esquema y las primeras filas.
4. Escribe un nombre para la tabla y pulsa **Importar**.

También puedes escribir datos pequeños a mano con **Introducir datos**.

## 3. Prepara las tablas (opcional)

Si necesitas limpiar o combinar tablas, abre **Preparar datos**:

1. Elige una tabla o crea una consulta nueva.
2. Añade pasos: **Seleccionar columnas**, **Filtrar filas**, **Renombrar columna**, **Cambiar tipo**, **Agrupar** o **Unir**.
3. Usa **Vista previa** para revisar el resultado.
4. Pulsa **Aplicar** para guardar los cambios como una tabla del modelo.

## 4. Crea relaciones

1. Ve a la vista **Modelo**.
2. Arrastra una columna de la tabla de hechos (por ejemplo `Sales[product_id]`) sobre la clave correspondiente de la tabla de dimensión (`Products[id]`).
3. Se crea una relación **muchos a uno** que propaga los filtros.

Para análisis de tiempo, marca tu tabla de calendario como **tabla de fechas** desde el menú contextual de la tabla.

## 5. Crea tu primera medida

1. En el panel de datos, abre el menú contextual de **Medidas** y elige **Nueva medida**.
2. Escribe un nombre, por ejemplo `Ventas netas`, y una fórmula DAX:
   ```dax
   SUMX(Sales, Sales[quantity] * Sales[unit_price])
   ```
3. Pulsa **Validar** y después **Guardar**.

Puedes crear medidas más complejas con `CALCULATE`, `DIVIDE`, `TOTALYTD`, `SAMEPERIODLASTYEAR` y las funciones de la [referencia DAX](/docs/bi/es/ravel/functions/).

## 6. Añade visuales

1. Vuelve a la vista **Informe**.
2. En el panel derecho elige **Nuevo visual** y selecciona el tipo: **Tarjeta KPI**, **Líneas**, **Barras**, **Columnas**, **Matriz**, **Tabla**, **Anillo**, **Embudo**, **Segmentador**, etc.
3. Arrastra campos a los pozos del panel derecho: **Eje X / Categoría**, **Leyenda / Serie**, **Valores / Medidas**.
4. Cambia el título, el formato, los colores, las etiquetas y la leyenda en la pestaña **Formato**.

Consejo: empieza con pocos visuales y un objetivo claro por página. Una tarjeta KPI responde «¿cuánto?»; un gráfico de líneas, «¿cómo evoluciona?»; uno de barras, «¿qué categoría destaca?».

## 7. Añade filtros

- **Segmentador:** añade un visual **Segmentador** y colócalo en la página. En macOS haz clic en un valor para filtrar; en iPad tócalo. Con teclado, Cmd/Ctrl+clic añade o quita valores de una selección múltiple. Vuelve a pulsar el único valor seleccionado para mostrar todos.
- **Filtros:** usa el panel de filtros para filtrar por informe, página o visual.

## 8. Guarda y exporta

- **Guardar:** `Cmd+S` en macOS o el botón de guardar en iPad. El proyecto se guarda en tu dispositivo.
- **Exportar:** abre **Exportar** y elige **PNG**, **PDF**, **PDF vectorial**, **SVG**, **Excel** o **CSV**.
- En macOS también puedes imprimir o exportar la página a PDF desde el menú **Archivo**.

## 9. Prueba la demo

Abre el proyecto de demostración **Torre de control comercial** para ver un ejemplo completo: cuatro KPIs con objetivo, un gráfico mensual con meta y año anterior, cumplimiento por KPI y filtros por año, categoría y segmento.

## Siguientes pasos

- [Visualizaciones](../visualizations/)
- [Modelado y medidas DAX](../semantic-modeling/)
- [Compatibilidad DAX](/docs/bi/es/ravel/compatibility/)
- [Soporte](../support/)
