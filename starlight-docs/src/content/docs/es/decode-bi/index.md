---
title: Manual de Usuario de Decode BI
description: "Qué es Decode BI, qué puedes hacer con tus datos y cómo empezar en macOS y iPad."
sidebar:
  label: Introducción
---

**Decode BI** es una aplicación de inteligencia de negocio **local-first**: importa tus datos, prepáralos, crea un modelo y medidas DAX, diseña informes interactivos y expórtalos, todo en tu dispositivo y sin cuentas en la nube ni telemetría.

Está disponible para **macOS 14 o posterior** (Apple Silicon) y **iPadOS 18 o posterior**. Puedes empezar con la demo incluida o importar tus propios archivos.

![Torre de control comercial de Decode BI](/assets/images/bi-studio/decode-bi-torre-control-2026.webp)

## Qué puedes hacer

- **Importar datos:** CSV, Excel, Parquet, JSON, SQLite, carpetas locales y datos escritos a mano.
- **Preparar tablas:** filtrar filas, seleccionar o renombrar columnas, cambiar tipos, agrupar y combinar tablas con el editor visual de pasos.
- **Modelar:** crear relaciones entre tablas, marcar una tabla de fechas, escribir medidas DAX y parámetros ¿qué pasaría si…?.
- **Crear informes:** tarjetas KPI, gráficos de líneas, barras, columnas, áreas, tartas, donas, embudos, mapas, tablas, matrices, segmentadores y más.
- **Interactuar:** filtrar con segmentadores, hacer clic para filtrar otros visuales, usar marcadores y navegar entre páginas.
- **Exportar:** PNG, PDF, PDF vectorial, SVG, Excel y CSV; también PDF/PPTX desde la interfaz de escritorio.
- **Trabajar sin conexión:** tus proyectos, datos e historial se guardan en tu equipo.

## Cómo empezar

1. **Instala la app** para macOS o iPad desde la tienda correspondiente.
2. **Abre un proyecto de ejemplo** o crea uno nuevo.
3. Sigue la guía de [Primeros pasos](./getting-started/) para importar datos, hacer tu primera medida y crear un informe.

La **Torre de control comercial** que ves arriba es una página de demostración con datos sintéticos: cuatro KPIs con objetivo y tendencia, filtros por año, categoría y segmento, y paneles de cumplimiento y lectura ejecutiva.

## La interfaz de un vistazo

| Zona | Para qué sirve |
|---|---|
| **Barra lateral izquierda** | Cambia entre las vistas de **Informe**, **Datos**, **Modelo**, **Consulta DAX** y **Definición de modelo**. |
| **Barra de herramientas** | Crear proyecto, importar datos, añadir visuales, crear medidas, deshacer/rehacer y exportar. |
| **Área de trabajo** | Muestra el informe, la tabla de datos o el diagrama del modelo según la vista activa. |
| **Panel derecho** | Configura las visualizaciones (campos y formato), los filtros y las interacciones. |
| **Panel de páginas (abajo)** | Cambia de página, crea páginas nuevas o duplica la actual. |

En el **informe**, cada tarjeta o gráfico se puede seleccionar para cambiar su formato; los **segmentadores** de la izquierda filtran la página y los visuales se actualizan solos.

## Novedades de la interfaz

- **KPIs claros:** las tarjetas muestran el valor principal, el objetivo y la variación; si el valor cumple el objetivo se resalta en verde y si no, en rojo.
- **Filtros táctiles y con teclado:** en iPad toca un valor para seleccionarlo; en macOS haz clic. Con teclado, Cmd/Ctrl+clic añade o quita valores de una selección múltiple.
- **Temas:** elige un tema claro, oscuro o de alto contraste desde la configuración del informe.

## Requisitos

| | macOS | iPad |
|---|---|---|
| Sistema | macOS 14 (Sonoma) o posterior | iPadOS 18 o posterior |
| Procesador | Apple Silicon | iPad compatible con iPadOS 18 |
| Conexión | No necesaria para trabajar | No necesaria para trabajar |
| Cuenta | No requerida | No requerida |

## Más ayuda

- [Primeros pasos](./getting-started/)
- [Visualizaciones](./visualizations/)
- [Conectores y fuentes de datos](./connectors/)
- [Modelado y medidas DAX](./semantic-modeling/)
- [Preparación de datos (ETL)](./etl-editor/)
- [Soporte y solución de problemas](./support/)
- [Compatibilidad DAX](/docs/bi/es/ravel/compatibility/)
- [Referencia de funciones DAX](/docs/bi/es/ravel/functions/)
