---
title: Conectores y fuentes de datos
description: "Cómo importar datos a Decode BI desde archivos, bases de datos y datos escritos a mano."
sidebar:
  label: Conectores y datos
---

Decode BI importa datos desde tu equipo y los guarda en el proyecto local. No necesitas configurar un servidor ni una cuenta en la nube.

## Fuentes disponibles

| Fuente | Formatos / modos | Cuándo usarla |
|---|---|---|
| **Archivos** | CSV, TSV, Excel (`.xlsx`), Parquet, JSON / NDJSON | La forma más habitual de empezar |
| **Carpetas locales** | Conjunto de archivos con el mismo esquema | Cierres mensuales o exportaciones periódicas |
| **Bases de datos** | SQLite (modo lectura), PostgreSQL, MySQL/MariaDB, SQL Server | Consultar datos que ya viven en una base de datos |
| **Datos escritos a mano** | Introducir datos / pegar una tabla | Pequeñas tablas de referencia o pruebas rápidas |
| **HTTP** | Recurso JSON/CSV accesible por URL | Datos públicos o internos ya publicados |

## Cómo importar

1. Pulsa **Importar datos** (o **Archivo > Importar…**).
2. Elige el tipo de origen y el archivo o conexión.
3. Revisa la **vista previa**: nombres de columnas, tipos detectados y primeras filas.
4. Ajusta el nombre de la tabla y confirma.

Para archivos grandes, Decode BI lee los datos en bloques y muestra el progreso; puedes cancelar la importación si es necesario.

## Tipos de datos

Decode BI detecta números, texto, fechas, booleanos y valores vacíos. Si una columna se detecta con un tipo incorrecto, corrígela en **Preparar datos** con un paso **Cambiar tipo**.

## Límites y rendimiento

- Cada tabla tiene límites de memoria y filas para mantener la app estable; para volúmenes muy grandes, importa solo las columnas y filas que necesites.
- Los archivos Excel se leen por valores, no por fórmulas.
- Las conexiones a bases de datos son de solo lectura por defecto y las credenciales se guardan en el llavero del sistema cuando corresponde.
- Todo el procesamiento ocurre en tu dispositivo.

## Buenas prácticas

- Usa nombres de tabla y columna claros y sin espacios innecesarios.
- Una tabla por entidad (ventas, productos, clientes, calendario) facilita el modelado.
- Si el archivo cambia cada mes, guarda una copia con fecha o usa una carpeta local.
- Documenta el origen y la fecha de corte en el nombre del proyecto.
