---
title: Formatos e interoperabilidad
description: "Qué formatos puedes importar y exportar en Decode BI y qué esperar al intercambiar archivos con otras herramientas."
sidebar:
  label: Formatos e interoperabilidad
---

Decode BI trabaja con formatos abiertos y estándar para que puedas llevar tus datos y resultados a otras herramientas.

## Importar

- **Datos:** CSV, TSV, Excel (`.xlsx`), Parquet, JSON/NDJSON, SQLite y bases de datos compatibles.
- **Proyectos:** carpeta o archivo de proyecto `.prisma` y plantillas `.prismat`.
- **Modelos de otras herramientas:** TMDL / `model.bim` (subconjunto habitual de tablas, columnas, medidas y relaciones) y PBIP/PBIT de forma parcial.
- **Temas:** puedes importar un tema de Power BI (subconjunto de colores y fondo) y guardarlo como tema del informe.

## Exportar

- **Páginas:** PNG, PDF (rasterizado o vectorial con texto seleccionable), SVG y PPTX.
- **Datos:** CSV y Excel (`.xlsx`).
- **Proyectos:** plantilla `.prismat` o proyecto `.prisma` para abrir en otro equipo con Decode BI.
- **Tablas y matrices:** exportación a Excel/CSV respetando los filtros activos.

## Qué esperar al intercambiar archivos

- **Roundtrip nativo:** un proyecto exportado y reabierto en Decode BI conserva datos, modelo, páginas y formato.
- **TMDL / PBIP:** la importación es útil para traer modelos y medidas, pero no todas las características visuales de otras herramientas se traducen; revisa el resultado.
- **Exportación a PDF vectorial:** conserva texto seleccionable; la rasterizada es más ligera y compatible.
- **Excel:** al importar se leen valores, no fórmulas ni gráficos.
- **Seguridad:** si un proyecto tiene roles o columnas ocultas, las exportaciones restringidas pueden omitir o redactar datos según la política definida.

## Recomendaciones

- Guarda siempre el proyecto original antes de importar o exportar a otro formato.
- Comprueba totales y filtros después de cualquier conversión.
- Para compartir con personas que no usan Decode BI, exporta a PDF/Excel o entrega una plantilla `.prismat` sin datos.
