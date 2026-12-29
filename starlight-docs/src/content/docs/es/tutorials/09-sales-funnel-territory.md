---
title: "09. Embudo de ventas, productos y territorios"
description: Construye un panel comercial en Decode BI con un esquema en estrella de cuatro tablas, embudo de conversión, treemap de productos, barras por territorio y filtrado cruzado.
sidebar:
  label: "09. Embudo y territorios (25 min)"
---

| Nivel | Tiempo estimado | Requisitos | Resultado final |
|---|---|---|---|
| Intermedio | 25 min | Decode BI abierto; cuatro archivos CSV creados con los datos de abajo | Un panel comercial con KPIs de pipeline, embudo por etapa, treemap de productos y barras por territorio que se filtran entre sí |

**Requisitos previos:** relaciones y medidas con `DIVIDE` (consulta [02. Modelo en estrella de ventas](../02-sales-star-schema/)).

**Lo que vas a construir:** una vista de pipeline para un equipo comercial que muestra el pipeline total y el número de oportunidades, cómo cae el valor en las cinco etapas del embudo, qué líneas de producto concentran el pipeline y cómo se comparan las regiones.

## Conjunto de datos

Crea una carpeta y guarda estos cuatro CSV sintéticos:

**`DimStage.csv`**

```csv
StageID,StageName,StageOrder
S1,Qualified Leads,1
S2,Discovery Call,2
S3,Technical Demo,3
S4,Proposal Sent,4
S5,Closed Won,5
```

**`DimRegion.csv`**

```csv
RegionID,RegionName,Manager
R1,North America,AMER
R2,Europe (EMEA),EMEA
R3,Latin America,LATAM
R4,Asia Pacific,APAC
```

**`DimProduct.csv`**

```csv
ProductID,ProductLine
P1,Decode BI Enterprise
P2,Ravel Engine SDK
P3,ETL DataFusion Pro
```

**`FactDeals.csv`**

```csv
DealID,StageID,RegionID,ProductID,PipelineUSD,DealCount
D01,S1,R1,P1,120000,4
D02,S1,R2,P2,60000,3
D03,S1,R3,P3,30000,2
D04,S2,R1,P2,85000,3
D05,S2,R2,P1,95000,3
D06,S2,R4,P3,40000,2
D07,S3,R1,P1,150000,3
D08,S3,R3,P2,55000,2
D09,S3,R2,P3,65000,2
D10,S4,R1,P3,50000,2
D11,S4,R4,P1,110000,2
D12,S4,R3,P1,45000,1
D13,S5,R1,P1,220000,3
D14,S5,R2,P2,90000,3
D15,S5,R4,P3,70000,2
```

| Tabla | Columna | Tipo | Ejemplo |
|---|---|---|---|
| `FactDeals` | `DealID`, `StageID`, `RegionID`, `ProductID` | Texto | `D01`, `S1`, `R1`, `P1` |
| `FactDeals` | `PipelineUSD`, `DealCount` | Número | `120000`, `4` |
| `DimStage` | `StageID`, `StageName`, `StageOrder` | Texto / Número | `S1`, `Qualified Leads`, `1` |
| `DimRegion` | `RegionID`, `RegionName`, `Manager` | Texto | `R1`, `North America`, `AMER` |
| `DimProduct` | `ProductID`, `ProductLine` | Texto | `P1`, `Decode BI Enterprise` |

```mermaid
erDiagram
    DIMSTAGE ||--o{ FACTDEALS : "1:N por StageID"
    DIMREGION ||--o{ FACTDEALS : "1:N por RegionID"
    DIMPRODUCT ||--o{ FACTDEALS : "1:N por ProductID"
```

## Pasos

1. [Crear el proyecto e importar las cuatro tablas](#paso-1)
2. [Crear las tres relaciones](#paso-2)
3. [Crear medidas de pipeline](#paso-3)
4. [Construir el embudo, el treemap y las barras por territorio](#paso-4)
5. [Probar el filtrado cruzado y guardar](#paso-5)

<a id="paso-1"></a>
### Paso 1: Crear el proyecto e importar las cuatro tablas

**Objetivo:** cargar la tabla de hechos de oportunidades y sus tres dimensiones.

1. Elige **Archivo > Nuevo proyecto…** (`⌘N`), nómbralo `SalesPipeline` y pulsa **Crear**.
2. Usa **Inicio > Obtener datos > CSV** para importar `FactDeals.csv` como `FactDeals`, `DimStage.csv` como `DimStage`, `DimRegion.csv` como `DimRegion` y `DimProduct.csv` como `DimProduct`.

**Resultado esperado:** `FactDeals` tiene 15 filas, `DimStage` 5, `DimRegion` 4 y `DimProduct` 3.

**Error común / deshacer:** no nombres la dimensión `Products`, porque colisionaría con la tabla de productos del tutorial 02 si mezclas proyectos. Mantén el nombre exacto `DimProduct`. Quita una tabla mal nombrada desde **Modelo** y vuelve a importarla.

<a id="paso-2"></a>
### Paso 2: Crear las tres relaciones

**Objetivo:** conectar cada oportunidad con su etapa, región y línea de producto.

1. En **Modelo**, pulsa **Autodetectar** y revisa las tres relaciones, o créalas con **+ Añadir relación…**:
   - `FactDeals[StageID] *:1 DimStage[StageID]`
   - `FactDeals[RegionID] *:1 DimRegion[RegionID]`
   - `FactDeals[ProductID] *:1 DimProduct[ProductID]`
2. Verifica que las tres relaciones están activas y son de dirección única.

![Diagrama del modelo con FactDeals relacionada con tres dimensiones](/docs/bi/images/docs/model-es.webp)

*Figura 1. El esquema en estrella tiene una tabla de hechos y tres relaciones `*:1` activas.*

**Resultado esperado:** 4 tablas, 3 relaciones, 0 medidas.

**Error común / deshacer:** si se crea una relación entre dos dimensiones por error, pulsa esa línea y usa **Eliminar relación**, luego añade la relación correcta desde `FactDeals`.

<a id="paso-3"></a>
### Paso 3: Crear medidas de pipeline

**Objetivo:** calcular valor de pipeline, volumen de oportunidades y tamaño medio.

En **Modelo**, crea estas medidas con **Nueva medida**:

```dax
Pipeline ($) = SUM('FactDeals'[PipelineUSD])
```

```dax
Deals = SUM('FactDeals'[DealCount])
```

```dax
Avg Deal ($) = ROUND(DIVIDE(SUM('FactDeals'[PipelineUSD]), SUM('FactDeals'[DealCount])), 0)
```

Usa `#,##0` para las tres medidas.

**Resultado esperado:** sin filtros, `Pipeline ($)` = 1.285.000, `Deals` = 37 y `Avg Deal ($)` = 34.730.

**Error común / deshacer:** si `Avg Deal ($)` devuelve error o vacío, comprueba que `PipelineUSD` y `DealCount` son numéricas. `DIVIDE` gestiona de forma segura un denominador cero o vacío.

<a id="paso-4"></a>
### Paso 4: Construir el embudo, el treemap y las barras por territorio

**Objetivo:** montar el panel comercial.

1. Cambia a **Informe** y renombra la página a `Sales Pipeline`.
2. Añade tres **Tarjetas** arriba: `Pipeline ($)`, `Deals` y `Avg Deal ($)`.
3. Añade un **Gráfico de embudo** con **Etapa** `DimStage[StageName]` y **Medida** `Pipeline ($)`.
4. Añade un **Treemap** con **Categoría** `DimProduct[ProductLine]` y **Medida** `Pipeline ($)`.
5. Añade un **Gráfico de barras agrupadas** con **Categoría** `DimRegion[RegionName]` y **Medida** `Pipeline ($)`.
6. Añade un **Segmentador** sobre `DimStage[StageName]` y organiza los visuales en un solo lienzo.

![Panel de pipeline con KPIs, embudo, treemap y barras por región](/docs/bi/images/docs/visuals-es.webp)

*Figura 2. El panel muestra el embudo a la izquierda, la mezcla de productos en el treemap y la comparación regional en barras.*

**Resultado esperado:** las tarjetas muestran 1.285.000 / 37 / 34.730. Por etapa: Qualified Leads 210.000; Discovery Call 220.000; Technical Demo 270.000; Proposal Sent 205.000; Closed Won 380.000. Por línea de producto: Enterprise 740.000, Ravel SDK 290.000, ETL Pro 255.000. Por región: North America 620.000, Europe (EMEA) 310.000, Latin America 130.000, Asia Pacific 220.000.

**Error común / deshacer:** si el embudo aparece vacío, confirma que la columna de etapa es `DimStage[StageName]` (texto) y la medida es `Pipeline ($)`. Quita y vuelve a colocar un visual si sigue «Sin configurar».

<a id="paso-5"></a>
### Paso 5: Probar el filtrado cruzado y guardar

**Objetivo:** verificar la interactividad y guardar el proyecto.

1. En modo **Lectura** (conmutador **Lectura** / **✎ Editar**), pulsa una barra de región como **Europe (EMEA)** y comprueba que embudo, treemap, tarjetas y segmentador se recalculan para el pipeline de esa región.
2. Usa **Editar interacciones** en modo **✎ Editar** si quieres que un visual resalte en lugar de filtrar, o ponlo en **None**.
3. Guarda el proyecto con **Archivo > Guardar** (`⌘S`).
4. Exporta la página con **Archivo > Exportar página como PDF vectorial…** para una copia compartible.

**Resultado esperado:** al pulsar **Europe (EMEA)**, `Pipeline ($)` queda en 310.000 y se actualizan embudo y treemap. Al limpiar la selección vuelve a 1.285.000.

**Error común / deshacer:** si al pulsar una barra no ocurre nada, abre **Editar interacciones** y comprueba que los visuales destino usan **Cross-filter** o **Cross-highlight** en lugar de **None**. Si un visual ignora el segmentador, verifica que la columna del segmentador pertenece a una tabla relacionada con `FactDeals`.

## Lista de comprobación: lo lograste

- [ ] `FactDeals`, `DimStage`, `DimRegion` y `DimProduct` están importadas con nombres exactos.
- [ ] Tres relaciones `*:1` activas conectan la tabla de hechos con cada dimensión.
- [ ] Las tres medidas devuelven 1.285.000 / 37 / 34.730.
- [ ] La página tiene tres tarjetas, embudo, treemap, barras por región y segmentador de etapa.
- [ ] El filtrado cruzado funciona y la página se exporta a PDF vectorial.

## Reto opcional

Añade una medida `Win Rate %`: `DIVIDE(CALCULATE([Pipeline ($)], 'DimStage'[StageName] = "Closed Won"), [Pipeline ($)])` y muéstrala como tarjeta. Después crea una **Matriz** con `DimRegion[RegionName]` en filas y `Pipeline ($)`, `Deals` y `Avg Deal ($)` en valores para comparar territorios numéricamente.

## Dónde seguir

Has completado la ruta de tutoriales guiados. Vuelve al [Resumen de tutoriales](../) para repasar cualquiera, o explora la [Referencia para Desarrolladores](../../developers/) si quieres automatizar proyectos con las herramientas CLI y MCP.
