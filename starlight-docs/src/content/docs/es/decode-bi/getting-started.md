---
title: Primeros Pasos con Decode BI
description: Guia paso a paso para crear un proyecto, importar datos, preparar tablas, definir relaciones y medidas, crear visuales, filtrar, guardar y exportar mediante UI y CLI.
sidebar:
  label: Primeros Pasos
---

Esta guia recorre un flujo completo de principio a fin en Decode BI, mostrando tanto las acciones en la **interfaz de escritorio de macOS** como los comandos equivalentes de **`prisma-cli`** (`Applications/Prisma/apps/cli/src/main.rs`).

> **Nota:** `prisma-cli` opera exactamente sobre la misma sesion `AppSession` y formato de proyecto que la aplicacion de macOS. Los comandos admiten `--json` para salida estructurada y `--root <dir>` para confinar rutas de archivo dentro de una raiz de espacio de trabajo.

---

## 1. Crear un Proyecto Nuevo

Un proyecto de Decode BI se almacena como un directorio estructurado que contiene `prisma.json`, `manifest.json` (en proyectos transaccionales v4), `transforms.json`, `data/*.parquet`, `sources/*.parquet` y `journal/`.

### Interfaz macOS

1. En la ventana de Bienvenida, pulse **Nuevo proyecto**, o elija **Archivo > Nuevo proyecto...** (`Cmd+N`).
2. Introduzca un nombre de proyecto y elija una carpeta de destino en `NewProjectPanel`.
3. Decode BI crea el directorio del proyecto, adquiere un bloqueo asesor (`journal/project.lock`) y abre un informe vacio con `Page 1`.

### Equivalente CLI

```bash
prisma-cli project init ./sales_demo --name "Sales Demo"
```

---

## 2. Importar Datos

Puede importar archivos tabulares (`csv`, `xlsx`, `sqlite`, `parquet` en la hoja de importacion de macOS; `csv`, `parquet`, `json` en `prisma-cli import`) o escribir/pegar tablas pequenas directamente mediante **Introducir datos (Enter Data)**.

### Interfaz macOS

1. Elija **Archivo > Importar...** (o pulse **Importar datos** en la ventana de Bienvenida / cinta de comandos).
2. En `ImportSheetController`, seleccione el tipo de origen (`CSV`, `Excel`, `SQLite` o `Parquet`), elija el archivo e indique el nombre de hoja o tabla/objeto si es necesario (`Excel` y `SQLite`).
3. Pulse **Vista previa (Preview)** para inspeccionar el esquema inferido y las primeras filas sin cargar todo el archivo en memoria.
4. Introduzca un nombre de tabla y pulse **Importar**.

### Equivalente CLI

```bash
prisma-cli import ./sales_demo csv ./Documentation/datasets/sales.csv --table Sales
prisma-cli import ./sales_demo csv ./Documentation/datasets/products.csv --table Products
```

Verifique las tablas cargadas y los metadatos sin leer filas:

```bash
prisma-cli project info ./sales_demo --json
```

---

## 3. Preparar Datos (ETL)

Si las tablas importadas requieren seleccion de columnas, filtrado, renombrado, conversion de tipos (`cast`), agrupacion o combinaciones (`join`), utilice el editor de preparacion de datos (`DataPrepSheet`) o `prisma-cli transform`.

### Interfaz macOS

1. Haga clic secundario sobre una tabla en la barra lateral (o elija **Archivo > Preparacion de datos...**).
2. Seleccione una consulta de la lista izquierda **Consultas** (o pulse **Nueva consulta** / **Registrar CSV**).
3. En el constructor de pasos derecho, elija una operacion (`Select Columns`, `Filter Rows`, `Rename Column`, `Cast Column`, `Group Aggregate` o `Join`), complete los parametros y pulse **Anadir paso**.
4. Pulse **Vista previa** para ejecutar el pipeline hasta el paso activo (acotado a 200 filas de vista previa) e inspeccione estadisticas en el panel **Perfil de columna**.
5. Pulse **Aplicar** para materializar el pipeline en el modelo semantico en un unico paso transaccional.

### Equivalente CLI

```bash
prisma-cli transform ./sales_demo sales_clean sales \
  '{"FilterRows":{"Gt":["amount",{"Literal":{"Float":0.0}}]}}'
```

Consulte [Editor ETL y Preparacion de Datos](../etl-editor/) para ver la lista completa de esquemas JSON de `TransformOp`.

---

## 4. Construir Relaciones

Las relaciones propagan filtros desde tablas de busqueda (lado "uno") hacia tablas de hechos (lado "muchos").

### Interfaz macOS

1. Cambie a la vista **Modelo** usando el View Rail izquierdo o abra la seccion **Relaciones** en la barra lateral.
2. Haga clic secundario en **Relaciones** y elija **Anadir relacion...** (`RelationshipSheet`).
3. Seleccione la **Tabla muchos** y la **Columna muchos** (por ejemplo `Sales[product_id]`), y luego la **Tabla uno** y la **Columna uno** (por ejemplo `Products[id]`).
4. Confirme para crear la relacion muchos-a-uno activa.

> **Importante:** Decode BI exige como maximo una relacion activa por cada par de tablas y rechaza rutas de relaciones ciclicas en el momento de la creacion. Hacer doble clic o usar el menu contextual sobre una relacion paralela inactiva la activa y desactiva atomicamente a su hermana.

---

## 5. Crear Medidas

Las medidas son calculos DAX dinamicos evaluados en el contexto de filtro activo por Ravel.

### Interfaz macOS

1. En la barra lateral, haga clic secundario en la seccion **Medidas** y seleccione **Nueva medida...** (`MeasureSheet`), o elija una plantilla en **Medida rapida** (Suma, Media, Recuento de filas, Recuento distinto, Ratio con `DIVIDE`, Ano hasta la fecha o Diferencia con el ano anterior).
2. Introduzca un nombre de medida (por ejemplo `Total Sales`) y una formula DAX:
   ```dax
   SUM(Sales[amount])
   ```
3. Pulse **Validar** para comprobar sintaxis y referencias de esquema contra Ravel de forma inline.
4. Pulse **Guardar** cuando la validacion tenga exito.

### Equivalente CLI

Puede evaluar una medida existente o registrar y evaluar una formula directamente:

```bash
prisma-cli query ./sales_demo --measure "Total Sales" --formula "SUM(Sales[amount])"
```

Para agrupar por una columna de dimension (`Tabla[Columna]`):

```bash
prisma-cli query ./sales_demo --measure "Total Sales" --dimension "Products[category]" --json
```

Tambien puede validar el modelo semantico completo e inspeccionar el grafo de dependencias:

```bash
prisma-cli validate-model ./sales_demo --json
```

---

## 6. Crear Visualizaciones

### Interfaz macOS

1. Cambie a la vista **Informe** en el View Rail.
2. Elija **Anadir > Anadir visual...** (o use el boton de la barra de herramientas/cinta) para abrir `VisualSetupSheet`.
3. Seleccione un tipo de visual (por ejemplo `Bar`, `Line`, `Table`, `Matrix`, `KPI Card`, `Scatter` o `Slicer`).
4. Asigne una columna de dimension (cuando corresponda) y una o mas medidas.
5. Arrastre, redimensione, alinee (**Lienzo > Alinear**) o reordene (**Lienzo > Ordenar**) los visuales en la superficie de la pagina. Anada paginas adicionales con **Archivo > Nueva pagina** o desde `PageStripController` en la parte inferior.

---

## 7. Aplicar Filtros y Seleccion Interactiva

Decode BI soporta tres ambitos de filtro y filtrado interactivo en pagina:

- **Tarjetas de filtro (`RightDockController`):** Anada filtros de **Visual**, **Pagina** o **Informe** usando operadores como incluir, excluir, igual, mayor que, mayor o igual que, menor que y menor o igual que.
- **Segmentadores (Slicers):** Coloque un visual `Slicer` vinculado a una columna (por ejemplo `Products[category]`) y pulse los mosaicos para filtrar todos los visuales de la pagina actual. Seleccionar todos los mosaicos normaliza al estado sin filtro; deseleccionar limpia mediante `SetSlicerSelection`.
- **Seleccion cruzada:** Pulse una barra, punto de linea, marcador de dispersion, fila de tabla o celda de matriz para realizar filtrado o resaltado cruzado en otros visuales de la pagina. Pulse en el espacio vacio del lienzo o presione `Escape` para limpiar la seleccion cruzada activa.

---

## 8. Guardar, Crear Instantaneas y Reabrir

### Interfaz macOS

1. Elija **Archivo > Guardar** (`Cmd+S`) para escribir atomicamente `prisma.json`, `transforms.json`, los sidecars `data/*.parquet` y `manifest.json` con sumas de verificacion SHA-256.
2. Opcionalmente abra **Archivo > Historial de versiones...** (`VersioningSheet`) para confirmar una instantanea con nombre en almacenamiento direccionado por contenido (CAS), comparar diferencias semanticas o crear una rama.
3. Opcionalmente abra **Archivo > Seguridad del documento...** (`DocumentSecuritySheet`) para sellar un contenedor `.prisma` cifrado.

### Equivalente CLI

```bash
# Confirmar una instantanea CAS incremental
prisma-cli snapshot ./sales_demo --message "Baseline sales model"
```

Al reabrir un directorio de proyecto, Decode BI comprueba `journal/project.lock`, verifica las sumas del manifiesto (para paquetes transaccionales v4) y recarga los sidecars Parquet embebidos antes de recurrir a rutas de origen externas.

---

## 9. Exportar Resultados

Decode BI exporta paginas de informe (salida visual) y conjuntos de datos tabulares.

### Interfaz macOS

Desde **Archivo > Exportar**:

- **Exportar PNG...** (`ExportFormat::Png`)
- **Exportar PDF...** (`ExportFormat::Pdf`: pagina unica rasterizada)
- **Exportar PDF vectorial...** (`ExportFormat::VectorPdf`: texto seleccionable)
- **Exportar libro...** (`.xlsx`)
- **Exportar presentacion...** (`.pptx`)
- **Exportar CSV...** (`.csv`)

### Equivalente CLI

```bash
# Exportar primera pagina como PDF vectorial con texto seleccionable
prisma-cli export ./sales_demo --format vector_pdf --out ./out/report.pdf --overwrite

# Exportar primera pagina como PNG HiDPI 2x
prisma-cli export ./sales_demo --format png --scale 2.0 --out ./out/report.png --overwrite

# Exportar presentacion PowerPoint
prisma-cli export ./sales_demo --format pptx --out ./out/report.pptx --overwrite

# Exportar libro Excel para una tabla
prisma-cli export ./sales_demo --format xlsx --table Sales --out ./out/sales.xlsx --overwrite

# Exportar filas de tabla como CSV
prisma-cli export ./sales_demo --format csv --table Sales --out ./out/sales.csv --overwrite
```

---

## Siguientes Pasos

- Conozca los 13 conectores `etl-connectors`, DirectQuery e Introducir datos en [Conexion a Datos](../connectors/).
- Explore [Modelado Semantico](../semantic-modeling/) para entender los contextos de evaluacion y diagnosticos.
- Proteja proyectos sensibles usando [Seguridad de Documentos](../security/).
