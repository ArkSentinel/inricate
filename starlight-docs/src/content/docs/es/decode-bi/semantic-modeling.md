---
title: Modelado y medidas DAX
description: "Relaciones, tablas de fechas, medidas y parámetros para analizar tus datos."
sidebar:
  label: Modelado y DAX
---

El modelo conecta tus tablas y define los cálculos que alimentan los visuales. Esta guía cubre el flujo práctico en la interfaz.

## Tablas y relaciones

1. Ve a **Modelo**.
2. Arrastra una columna de la tabla de hechos sobre la clave de la tabla de dimensión.
3. Se crea una relación **muchos a uno** que filtra la tabla de hechos desde la dimensión.
4. Usa el menú contextual de una relación para activarla, desactivarla o cambiar su dirección.

Consejo: modela en estrella (una tabla de hechos con ventas y tablas de dimensión alrededor: productos, clientes, calendario).

## Tabla de fechas

Marca una tabla de calendario como **tabla de fechas** desde su menú contextual. Indica la columna de fecha y, si existe, las columnas de año, trimestre y mes. Esto habilita las funciones de inteligencia de tiempo (`TOTALYTD`, `SAMEPERIODLASTYEAR`, etc.).

## Medidas DAX

1. En el panel de datos, abre el menú de **Medidas** y elige **Nueva medida**.
2. Escribe un nombre claro y la fórmula. Ejemplos:
   ```dax
   Ventas netas = SUMX(Ventas, Ventas[Cantidad] * Ventas[Precio] * (1 - Ventas[Descuento]))
   Ticket medio = DIVIDE([Ventas netas], [Transacciones])
   Variación vs año anterior = DIVIDE([Ventas netas] - [Ventas año anterior], [Ventas año anterior])
   ```
3. Pulsa **Validar** para comprobar sintaxis y referencias.
4. Pulsa **Guardar**.

Las medidas se recalculan según los filtros de página, segmentadores y selecciones cruzadas.

## Parámetros ¿qué pasaría si…?

Crea un parámetro desde **Parámetros** para probar escenarios (por ejemplo, una tasa de descuento o un objetivo). El parámetro se comporta como un control deslizante y puede usarse en las fórmulas.

## Seguridad a nivel de fila (opcional)

Si necesitas que cada usuario vea solo una parte de los datos, crea roles con filtros de tabla y asígnalos a los usuarios o al archivo exportado. Los filtros se aplican en el motor local.

## Buenas prácticas

- Nombra tablas y medidas pensando en quien lee el informe.
- Evita relaciones ambiguas o circulares; una relación activa por par de tablas.
- Valida las medidas con datos reales y revisa los valores vacíos (`BLANK`).
- Documenta las medidas importantes con una descripción.

Consulta la [referencia DAX](/docs/bi/es/ravel/functions/) y la guía de [compatibilidad](/docs/bi/es/ravel/compatibility/).
