---
title: Importar datos y conectores
description: Importar archivos, carpetas y bases de datos en Decode BI — orígenes admitidos, flujo guiado y rápido, configuración de conexión, límites de memoria, actualización y errores comunes.
sidebar:
  label: Importar datos y conectores
  order: 4
---

Usa **Obtener datos** para traer tablas de archivos locales, bases de datos locales o remotas y puntos de acceso web a tu proyecto. Las importaciones se guardan dentro del proyecto; una vez cargados, los datos están disponibles sin conexión. El acceso a la red solo ocurre cuando configuras un origen de red. Las notas de atajos de esta página usan modificadores de macOS; el shell de escritorio de Windows usa `Ctrl` para sus atajos verificados (consulta [Plataformas e instalación en Windows](../platforms/)).

## Formas de importar

| Método | Dónde | Cuándo usarlo |
|---|---|---|
| Importación guiada | **Archivo > Importar datos…** (`Shift+Cmd+I`) u **Obtener datos** en la cinta | Elegir un origen, configurar opciones, previsualizar objetos y transformar antes de cargar si hace falta |
| Importación rápida | **Usar importación rápida** en la galería Obtener datos | Cargar un solo archivo o tabla en una ventana |
| Introducir datos | **Archivo > Introducir datos…** (`Option+Cmd+D`) | Escribir o pegar una tabla pequeña sin archivo |
| Base de datos local | **Datos > Base de datos local…** | Consultar una base SQLite local en vivo (consulta directa) |
| Actualizar | **Archivo > Actualizar datos** (`Cmd+R`) | Volver a leer los orígenes de tablas que ya están en el proyecto |

Eliges el flujo predeterminado en **Ajustes > Datos y guardado > Flujo de importación predeterminado**: **Guiado (estilo Power BI)** o **Rápido (ventana única)**. Ambos usan el mismo motor de importación; solo cambia la secuencia de ventanas.

## Orígenes admitidos

La galería **Obtener datos** ofrece 12 tipos de origen en tres grupos.

| Origen (como aparece en la app) | Grupo | Qué lee | Notas y límites |
|---|---|---|---|
| CSV / TSV | Archivos (local) | Archivos de texto delimitado | Ajusta **Delimitador**, **Codificación** y **La primera fila tiene cabeceras**; elige el modo de carga **Importar** o **Consulta directa** cuando se ofrezca |
| Excel | Archivos (local) | Libros `.xlsx` | Escribe el **Nombre de la hoja**; las fórmulas se leen con su valor en caché; hasta 64 hojas y 1 GiB sin comprimir |
| JSON | Archivos (local) | JSON plano o NDJSON | Los objetos, listas y mapas anidados se rechazan en lugar de aplanarse en silencio |
| Parquet | Archivos (local) | Archivos columnares `.parquet` | Recomendado para archivos grandes; lee solo las columnas necesarias |
| XML | Archivos (local) | Archivos `.xml` | Se analiza en filas y columnas; revisa la vista previa y prepara la tabla si la estructura está anidada |
| Carpeta | Archivos (local) | Todos los `.parquet` y `.csv` de una carpeta | Añade una columna con el archivo de origen; los enlaces simbólicos que salen de la carpeta elegida se rechazan |
| PDF | Archivos (local) | Tablas de archivos PDF | La extracción depende del diseño del PDF; revisa la vista previa antes de cargar |
| SQLite | Bases de datos | Archivos `.sqlite`/`.db` locales | Solo lectura; elige el **Nombre de tabla o vista**; admite **Consulta directa** en vivo en el flujo guiado |
| MySQL | Bases de datos | Servidor MySQL local o remoto | Solo lectura, TLS obligatorio; la cadena de conexión no debe contener contraseña |
| PostgreSQL | Bases de datos | Servidor PostgreSQL | Solo lectura, TLS obligatorio; la cadena de conexión no debe contener contraseña |
| SQL Server | Bases de datos | Microsoft SQL Server | Solo lectura, cifrado obligatorio; la cadena de conexión no debe contener contraseña |
| Web / API (URL) | Web y API | Puntos HTTP/HTTPS que devuelven JSON o NDJSON | También disponible en **Archivo > Importar fuente HTTP…** |

> **Nota:** Ni la compilación de Mac App Store ni la prevista para Microsoft Store incluyen controladores ODBC. Para bases SQLite locales también puedes consultar en vivo con **Datos > Base de datos local…** (una tabla a la vez, sentencias SELECT de solo lectura).

## Importar un archivo paso a paso

1. Elige **Archivo > Importar datos…** (`Shift+Cmd+I`) o haz clic en **Obtener datos**.
2. En la galería **Obtener datos**, usa **Buscar conectores** o elige un grupo de origen y después el tipo (por ejemplo **CSV / TSV** o **Excel**).
3. En la hoja de configuración, haz clic en **Elegir…** y selecciona el archivo. Para Excel, escribe el **Nombre de la hoja**; para SQLite, el **Nombre de tabla o vista**.
4. Ajusta las opciones del origen y el **Nombre de la tabla** (opcional una vez elegido el archivo).
5. Haz clic en **Previsualizar** (o **Siguiente** en el flujo guiado) para ver las columnas inferidas y una muestra de filas.
6. Haz clic en **Importar** (o **Cargar** en el navegador). La importación se ejecuta en segundo plano y aparece en el panel **Actividad** con el progreso por tabla.
7. Cuando termina, la tabla se lista en la barra lateral y está disponible en la vista **Datos**.

![Diálogo Importar datos con el tipo de origen, la ruta del archivo, la vista previa y el nombre de la tabla](/docs/bi/images/docs/import-data-es.webp)

### Flujo guiado: Navegador y Transformar datos

Con el flujo **Guiado** predeterminado, una importación pasa por tres ventanas:

1. **Obtener datos** — elige el origen.
2. Configuración del conector — archivo, carpeta o datos de conexión.
3. **Navegador** — lista los **Objetos** encontrados (tablas, hojas o vistas), muestra una **Vista previa** del objeto seleccionado y ofrece **Cargar** o **Transformar datos**.

Usa **Transformar datos** para abrir la consulta en Preparación de datos antes de cargarla; consulta [Preparar datos con DataPrep y DTL](../etl-editor/). La **Vista previa** no está disponible para bases de datos remotas en el Navegador; usa **Cargar** o **Transformar datos** para continuar.

## Importar desde una base de datos

1. En **Obtener datos**, elige **PostgreSQL**, **MySQL** o **SQL Server** en Bases de datos.
2. Escribe la **Cadena de conexión** sin contraseña, por ejemplo `postgres://usuario@host:5432/base` o `Server=host;Database=db;User Id=usuario`.
3. Escribe el **Esquema / base de datos** y, si hace falta, el **Archivo CA TLS**.
4. Deja **Contraseña (opcional)** vacía para usar una credencial guardada, o escríbela para que se guarde en el almacén de credenciales de la plataforma (Llavero de macOS en macOS; Administrador de credenciales de Windows en Windows) — nunca dentro del archivo del proyecto.
5. Haz clic en **Examinar objetos** para listar **Tablas y vistas**, selecciona una o varias y haz clic en **Importar**.
6. Si el Navegador no puede previsualizar una base remota, continúa con **Cargar** o **Transformar datos**.

> **Credenciales:** las contraseñas y los tokens se guardan en el Llavero de macOS en macOS o en el Administrador de credenciales de Windows en Windows, no en `prisma.json`, `transforms.json` ni en los registros. Gestiónalos en **Datos > Configuración de fuentes…**.

## Importar desde la web

1. Elige **Web / API (URL)** en **Obtener datos**, o **Archivo > Importar fuente HTTP…**.
2. Escribe la URL de un punto que devuelva un array JSON o filas NDJSON.
3. Elige el formato esperado y el nombre de la tabla, y después previsualiza e importa.
4. Las peticiones agotan su tiempo de espera a los 30 segundos por defecto y están limitadas a 512 MiB y 1.000.000 de filas por origen.

## Introducir datos (tabla manual)

Usa **Archivo > Introducir datos…** (`Option+Cmd+D`) para crear una tabla pequeña escribiendo o pegando filas, por ejemplo objetivos o supuestos.

1. Escribe el **Nombre de la tabla**.
2. Define cada **Columna** y su **Tipo**: **Texto**, **Número**, **Número entero**, **Fecha** o **Verdadero/Falso**.
3. Pega filas en **Filas** (celdas separadas por tabulaciones, filas por saltos de línea). Una celda que empieza por `=` o `@` nunca se evalúa.
4. Haz clic en **Vista previa** para revisar los valores tipados y después en **Aplicar**.

Límites: 10.000 filas de datos, 256 columnas, 64 KiB por celda y 8 MiB en total.

## Consulta directa sobre SQLite local

Elige **Datos > Base de datos local…** para consultar una tabla SQLite a la vez sin importarla antes.

- La base se abre en solo lectura; el archivo y el esquema de la tabla se vuelven a comprobar mientras se leen los datos.
- SQL admitido: columnas `SELECT`, `FROM` de una tabla, comparaciones simples en `WHERE` (`=`, `<>`, `!=`, `<`, `<=`, `>`, `>=`, `IN`, `IS [NOT] NULL`), `LIMIT` y parámetros `?`. Se rechazan uniones, CTE, subconsultas, funciones, `GROUP BY`, `ORDER BY` y varias sentencias.
- Límites: 65.536 filas y 8 MiB por ventana de lectura, 1.000.000 de filas en total, 30 segundos de plazo y 64 KiB de SQL.

## Gestionar orígenes y actualizar

Abre **Datos > Configuración de fuentes…** para inspeccionar las **Fuentes de datos** del proyecto. De cada origen ves el **Tipo**, la **Ubicación**, el estado de la **Credencial** y el nivel de **Privacidad**, y puedes:

- **Establecer o reemplazar credencial** o **Quitar credencial** (guardada en el almacén de credenciales de la plataforma: Llavero de macOS o Administrador de credenciales de Windows).
- Cambiar el nivel de **Privacidad** (`Ninguno`, `Público`, `Organizativo`, `Privado`).
- **Exportar conexión…** con o sin la referencia de credencial — un archivo de conexión nunca contiene un secreto.
- **Eliminar fuente** (quita el origen y revoca su credencial).

Para actualizar los datos, elige **Archivo > Actualizar datos** (`Cmd+R`). Cada página también puede actualizarse automáticamente: elige **Reporte > Actualizar automáticamente…**, selecciona la página, activa **Actualizar esta página automáticamente** y fija un **Intervalo** de entre 60 segundos y 24 horas. Las actualizaciones fallidas conservan los datos existentes y reintentan con retardos crecientes.

## Límites

| Área | Límite |
|---|---|
| Presupuesto por tabla | 512 MiB por tabla, 1.000.000 de filas, 1.024 columnas, 8.000.000 de celdas |
| Presupuesto de sesión | 1 GiB entre todas las tablas cargadas |
| Excel | 1 GiB de libro descomprimido, 64 hojas |
| Importación SQLite | 512 MiB de texto por objeto, 1.024 tablas/vistas listadas |
| Introducir datos | 10.000 filas, 256 columnas, 64 KiB por celda, 8 MiB en total |
| Consulta directa local | 65.536 filas y 8 MiB por ventana, 1.000.000 de filas en total, 30 s por consulta, 64 KiB de SQL |
| Web / API | 30 s de espera, 512 MiB, 1.000.000 de filas por origen, hasta 10.000 páginas y 5 reintentos |

## Errores comunes

| Mensaje o síntoma | Causa probable | Qué hacer |
|---|---|---|
| “Elige un archivo primero.” | Se pulsó Previsualizar o Importar sin archivo | Haz clic en **Elegir…** y selecciona el archivo |
| “Escribe el nombre de la tabla con el que se importa el archivo.” | Nombre de tabla vacío | Escribe un nombre de tabla |
| “Introduce primero una cadena de conexión.” | Origen de base de datos sin cadena de conexión | Pega una cadena de conexión sin contraseña |
| “Introduce primero un esquema o nombre de base de datos.” | Falta el esquema o la base | Escribe `public`, `dbo` o el nombre de la base |
| “Selecciona al menos una tabla o vista.” | Se examinaron objetos sin seleccionar filas | Selecciona una o más tablas o vistas |
| La columna mezcla tipos incompatibles | Una columna tiene números y texto en el origen | Limpia o cambia el tipo de la columna en DataPrep antes de cargar |
| La tabla supera un presupuesto | Más de 1.000.000 de filas, 8.000.000 de celdas, 512 MiB por tabla o 1 GiB en total | Filtra o agrupa filas durante la preparación, o divide el modelo |
| Columna BLOB de SQLite rechazada | Las tablas SQLite importadas rechazan columnas BLOB | Usa la consulta directa de Base de datos local o excluye la columna en el origen |
| Base SQLite en modo WAL no se abre en solo lectura | El modo WAL en solo lectura necesita una carpeta escribible para el archivo `-shm` | Convierte la base a `journal_mode=delete` o usa una carpeta escribible |
| La importación de carpeta rechaza una ruta | Un enlace simbólico apunta fuera de la carpeta elegida | Sustituye el enlace por un archivo real dentro de la carpeta |
| “La vista previa no está disponible para esta base de datos en el navegador” | No se puede mostrar vista previa remota antes de cargar | Usa **Cargar** o **Transformar datos** |
| “Falta la credencial” | El origen necesita una contraseña o token guardado | Abre **Datos > Configuración de fuentes…**, selecciona el origen y haz clic en **Establecer o reemplazar credencial** |
| “Ya hay una importación en curso” | Otra importación o actualización está en marcha | Espera a que termine o pulsa **Cancelar importación** en el banner de Actividad |

## Siguientes pasos

- [Preparar datos con DataPrep y DTL](../etl-editor/)
- [Modelo semántico y medidas DAX](../semantic-modeling/)
- [Seguridad y privacidad](../security/)
- [Plataformas e instalación en Windows](../platforms/)
- [Solución de problemas](../troubleshooting/)
