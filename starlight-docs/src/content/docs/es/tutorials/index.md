---
title: Tutoriales guiados
description: Tutoriales paso a paso de Decode BI con datos de práctica, etiquetas exactas de la interfaz, capturas de macOS, resultados esperados y notas de plataforma para Windows (Microsoft Store próximamente).
sidebar:
  label: Resumen
---

Estos tutoriales te acompañan a construir informes y modelos reales en la **app de escritorio de Decode BI** en macOS, sin terminal ni scripts. Windows llegará próximamente a Microsoft Store; los pasos, capturas y etiquetas de estas guías son de la app de macOS, y las diferencias de atajos y plataforma de Windows se resumen en [Plataformas e instalación en Windows](../decode-bi/platforms/). Cada tutorial indica nivel, tiempo estimado, conjunto de datos, acciones concretas en la interfaz, capturas, resultados esperados y una lista de comprobación final.

Decode BI es una app de escritorio local-first de pago que se vende como pago único de USD 19.99 en Mac App Store y Microsoft Store (sin suscripción ni compras dentro de la app). Ambas publicaciones en tienda están próximamente; cuando estén disponibles, instálala desde tu tienda y sigue estas guías en orden.

![Espacio de trabajo de Decode BI con una página terminada](/docs/bi/images/docs/report-es.webp)

*Los tutoriales te llevan de un proyecto vacío a una página de informe lista para compartir.*

## Ruta de aprendizaje

```mermaid
flowchart LR
    T1["01. Primer informe"] --> T2["02. Esquema estrella"]
    T2 --> T3["03. DataPrep"]
    T3 --> T4["04. Inventario y RR. HH."]
    T3 --> T5["05. Tiempo y DAX"]
    T5 --> T6["06. Panel operativo"]
    T4 --> T7["07. Informes tabulares"]
    T6 --> T8["08. Finanzas ejecutivas"]
    T7 --> T9["09. Embudo y territorios"]
```

## Primeros pasos

| Tutorial | Nivel | Duración | Qué vas a lograr | Conjunto de datos |
|---|---|---|---|---|
| [01. Tu primer informe en 15 minutos](01-first-project-financial/) | Principiante | 15 min | Crear un proyecto, importar un CSV, añadir 3 medidas DAX, armar tarjeta + gráfico de columnas, guardar y exportar PDF | [`financial_sample.csv`](/docs/bi/datasets/financial_sample.csv) |
| [02. Modelo en estrella de ventas](02-sales-star-schema/) | Principiante–Intermedio | 25 min | Relacionar dos tablas `*:1`, marcar tabla de fechas, escribir medidas con `CALCULATE`/`DIVIDE`, añadir segmentadores | [`sales.csv`](/docs/bi/datasets/sales.csv), [`products.csv`](/docs/bi/datasets/products.csv) |
| [03. Limpiar y combinar datos con DataPrep](03-etl-data-preparation/) | Intermedio | 20–25 min | Filtrar, cambiar tipos, añadir columna personalizada, combinar dos consultas, previsualizar y cargar al modelo | [`sales.csv`](/docs/bi/datasets/sales.csv), [`products.csv`](/docs/bi/datasets/products.csv) |

## Informes y paneles

| Tutorial | Nivel | Duración | Qué vas a lograr | Conjunto de datos |
|---|---|---|---|---|
| [04. Inventario y RR. HH. con matrices y YTD](04-inventory-and-hr-analytics/) | Intermedio | 30 min | Construir una matriz con totales y subtotales, medidas condicionales y de RR. HH., y previsualizar seguridad por roles | [`inventory.csv`](/docs/bi/datasets/inventory.csv), [`hr_employees.csv`](/docs/bi/datasets/hr_employees.csv) |
| [06. Panel operativo (Call Center y SLA)](06-operational-reporting-dashboard/) | Intermedio | 35–40 min | Esquema en estrella de 3 tablas, medidas de SLA/abandono, tarjetas KPI, tabla de agentes y dona de sentimiento | Tres CSV incluidos en el tutorial |
| [07. Informes tabulares y matriz (P&L y Mayor)](07-tabular-reporting/) | Intermedio | 25–30 min | Medidas Real vs Presupuesto, matriz por centro de costo, tabla por cuenta y exportación a PDF vectorial y Excel | Tres CSV incluidos en el tutorial |

## Avanzado y demo

| Tutorial | Nivel | Duración | Qué vas a lograr | Conjunto de datos |
|---|---|---|---|---|
| [05. Series de tiempo con DAX](05-time-series-and-dax-queries/) | Avanzado | 30 min | Marcar una tabla de fechas, escribir medidas `TOTALYTD` y `SAMEPERIODLASTYEAR`, y ejecutar consultas DAX en la vista Consulta | [`financial_sample.csv`](/docs/bi/datasets/financial_sample.csv) |
| [08. Finanzas ejecutivas y variación (cascada y tendencia)](08-executive-finance-bi/) | Intermedio | 25 min | Tarjetas de Ingresos/Presupuesto/EBITDA, variación por departamento, cascada y tendencia mensual | Tres CSV incluidos en el tutorial |
| [09. Embudo de ventas, productos y territorios](09-sales-funnel-territory/) | Intermedio | 25 min | Esquema en estrella de cuatro tablas, embudo de conversión, treemap de productos, barras por territorio y filtrado cruzado | Cuatro CSV incluidos en el tutorial |

## Datos de práctica

Todos los conjuntos son CSV sintéticos, pequeños y deterministas, sin datos personales. Descárgalos antes de empezar:

| Conjunto de datos | Dominio | Filas | Usado en |
|---|---|---|---|
| [`financial_sample.csv`](/docs/bi/datasets/financial_sample.csv) | Finanzas | 12 | 01, 05 |
| [`sales.csv`](/docs/bi/datasets/sales.csv) | Ventas | 10 | 02, 03 |
| [`products.csv`](/docs/bi/datasets/products.csv) | Catálogo de productos | 6 | 02, 03 |
| [`inventory.csv`](/docs/bi/datasets/inventory.csv) | Operaciones | 8 | 04 |
| [`hr_employees.csv`](/docs/bi/datasets/hr_employees.csv) | Recursos humanos | 8 | 04 |

Los tutoriales 06–09 incluyen sus archivos de práctica directamente en la página para que los guardes junto al resto de CSV.

## Qué necesitas

- Un Mac con macOS 14.0+ (Apple Silicon) y Decode BI instalado desde Mac App Store (próximamente), o un PC Windows 10 (compilación 19041)+ / Windows 11 x64 con Decode BI instalado desde Microsoft Store (próximamente). Ambas tiendas: USD 19.99, pago único.
- Los archivos del conjunto de datos del tutorial que quieras seguir.
- No se necesita cuenta, conexión a la nube ni acceso a internet para trabajar con tus datos.

## Para desarrolladores

¿Buscas automatización por línea de comandos? Los tutoriales CLI para desarrolladores están en **Desarrolladores**:

- [Tutoriales de automatización CLI](../developers/tutorials/)
- [Referencia para Desarrolladores](../developers/)
- [Glosario](../glossary/)

## ¿Encontraste una diferencia?

Si una etiqueta de botón o un resultado no coincide con tu compilación, anota la versión de Decode BI y el paso exacto. Los tutoriales se prueban contra el build candidato de Mac App Store antes de cada publicación; la compilación de Windows está pendiente de publicación en Microsoft Store, así que las etiquetas de menú pueden variar (consulta [Plataformas e instalación en Windows](../decode-bi/platforms/)).
