---
title: Preparación de datos (ETL)
description: "Cómo limpiar, filtrar, combinar y transformar tablas antes de modelarlas."
sidebar:
  label: Preparar datos
---

La vista **Preparar datos** te permite transformar tablas paso a paso y ver el resultado antes de aplicarlo al modelo. No necesitas escribir código.

## Cómo funciona

1. Abre **Preparar datos** desde una tabla o **Archivo > Preparación de datos…**.
2. Elige la consulta de origen o crea una nueva.
3. Añade pasos en orden: cada paso transforma el resultado del anterior.
4. Pulsa **Vista previa** para inspeccionar las primeras filas y el perfil de cada columna.
5. Pulsa **Aplicar** para guardar el resultado como una tabla del modelo.

## Pasos disponibles

| Paso | Para qué sirve |
|---|---|
| **Seleccionar columnas** | Quedarte solo con las columnas necesarias |
| **Filtrar filas** | Eliminar filas según una condición |
| **Renombrar columna** | Dar nombres claros a las columnas |
| **Cambiar tipo** | Convertir texto a número, fecha, booleano, etc. |
| **Ordenar** | Ordenar filas por una o varias columnas |
| **Agrupar** | Sumar, contar, promediar, mínimo o máximo por categoría |
| **Unir (join)** | Cruzar dos tablas por una clave común |
| **Pivotar / Anular pivote** | Convertir filas en columnas o columnas en filas |
| **Reemplazar valores** | Corregir textos o valores vacíos |
| **Columna calculada** | Crear una columna con una expresión sencilla |

## Ejemplo típico

Para limpiar unas ventas exportadas:

1. **Seleccionar columnas** y quitar campos internos.
2. **Filtrar filas** para excluir devoluciones o importes negativos.
3. **Cambiar tipo** de fecha y de importe.
4. **Agrupar** por mes y categoría si solo necesitas el resumen.

## Consejos

- Añade pasos pequeños y con nombres claros; es más fácil corregir un paso que rehacer todo.
- Usa **Vista previa** después de cada cambio importante.
- Los pasos se guardan en el proyecto y puedes volver a editarlos.
- Si una transformación falla, revisa el paso concreto y los tipos de las columnas implicadas.
