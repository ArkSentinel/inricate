---
title: "06. Panel operativo (Call Center y SLA)"
description: Construye un panel de control operativo en Decode BI con un esquema en estrella de tres tablas, medidas DAX de SLA y abandono, tarjetas KPI, gráfico de columnas, tabla por agente y gráfico de dona.
sidebar:
  label: "06. Panel operativo (35 min)"
---

| Nivel | Tiempo estimado | Requisitos | Resultado final |
|---|---|---|---|
| Intermedio | 35–40 min | Decode BI abierto; tres archivos CSV creados con los datos de abajo | Un panel operativo de una página con cuatro tarjetas KPI, SLA por hora, rendimiento por agente y distribución de satisfacción |

**Requisitos previos:** manejas relaciones y `DIVIDE` (consulta [02. Modelo en estrella de ventas](../02-sales-star-schema/)).

**Lo que vas a construir:** un panel de control de centro de atención que responde: cuántas llamadas se atendieron, cuánto tardaron los agentes, cuántos clientes abandonaron, si se cumplió el SLA, qué agentes rinden mejor y cómo se sintieron los clientes.

## Conjunto de datos

Crea una carpeta para los archivos de práctica y guarda estos tres CSV sintéticos con un editor de texto (usa los nombres indicados):

**`DimAgent.csv`**

```csv
AgentID,AgentName,Availability,Shift
A1,Agent A1,Available,Morning
A2,Agent A2,Available,Morning
A3,Agent A3,On Call,Afternoon
A4,Agent A4,Available,Afternoon
A5,Agent A5,Wrap-Up,Night
A6,Agent A6,Available,Night
```

**`DimQueue.csv`**

```csv
QueueID,QueueName,Priority
Q1,Enterprise Support,P1
Q2,Billing & Renewals,P2
Q3,Technical Onboarding,P2
Q4,Incident Escalations,P1
```

**`FactCalls.csv`**

```csv
CallID,AgentID,QueueID,HourSlot,CallsAnswered,AbandonedCalls,HandleTimeSec,WaitTimeSec,SLAMet,Sentiment
C01,A1,Q1,08:00,14,1,192,88,13,Very Happy
C02,A2,Q2,09:00,18,1,185,95,17,Happy
C03,A3,Q1,10:00,12,2,240,120,9,Neutral
C04,A4,Q3,11:00,16,0,205,102,16,Very Happy
C05,A1,Q4,12:00,11,1,210,110,10,Happy
C06,A2,Q1,13:00,15,0,178,84,15,Extremely Happy
C07,A3,Q2,14:00,13,1,225,115,11,Unhappy
C08,A4,Q4,15:00,17,1,198,98,16,Very Happy
C09,A5,Q3,16:00,9,1,215,118,8,Neutral
C10,A6,Q1,17:00,14,0,190,92,14,Happy
C11,A1,Q2,18:00,12,1,188,96,11,Extremely Happy
C12,A2,Q3,19:00,10,0,195,104,10,Very Happy
```

| Tabla | Columna | Tipo | Ejemplo |
|---|---|---|---|
| `FactCalls` | `CallID`, `AgentID`, `QueueID`, `HourSlot` | Texto | `C01`, `A1`, `Q1`, `08:00` |
| `FactCalls` | `CallsAnswered`, `AbandonedCalls`, `HandleTimeSec`, `WaitTimeSec`, `SLAMet` | Número | `14`, `1`, `192`, `88`, `13` |
| `FactCalls` | `Sentiment` | Texto | `Very Happy` |
| `DimAgent` | `AgentID`, `AgentName`, `Availability`, `Shift` | Texto | `A1`, `Agent A1`, `Available`, `Morning` |
| `DimQueue` | `QueueID`, `QueueName`, `Priority` | Texto | `Q1`, `Enterprise Support`, `P1` |

```mermaid
erDiagram
    DIMAGENT ||--o{ FACTCALLS : "1:N por AgentID"
    DIMQUEUE ||--o{ FACTCALLS : "1:N por QueueID"
```

## Pasos

1. [Crear el proyecto e importar las tres tablas](#paso-1)
2. [Crear las relaciones del esquema en estrella](#paso-2)
3. [Crear medidas de SLA y operación](#paso-3)
4. [Armar las tarjetas KPI y los gráficos](#paso-4)
5. [Revisar en modo Lectura y exportar](#paso-5)

<a id="paso-1"></a>
### Paso 1: Crear el proyecto e importar las tres tablas

**Objetivo:** cargar la tabla de hechos y las dimensiones en un mismo proyecto.

1. Elige **Archivo > Nuevo proyecto…** (`⌘N`), nómbralo `OperationalControl` y pulsa **Crear**.
2. Usa **Inicio > Obtener datos > CSV** para importar `FactCalls.csv` como `FactCalls`.
3. Repite para `DimAgent.csv` como `DimAgent` y `DimQueue.csv` como `DimQueue`.

![Vista Modelo con tres tablas importadas](/docs/bi/images/docs/import-data-es.webp)

*Figura 1. Importa los tres archivos con los nombres exactos de tabla usados en las fórmulas.*

**Resultado esperado:** `FactCalls` tiene 12 filas; `DimAgent`, 6; `DimQueue`, 4.

**Error común / deshacer:** si una tabla se importa con el nombre del archivo en minúsculas, vuelve a importarla o ajusta los nombres de tabla del DAX. Quita una tabla equivocada desde **Modelo** antes de reimportar.

<a id="paso-2"></a>
### Paso 2: Crear las relaciones del esquema en estrella

**Objetivo:** conectar las llamadas con su agente y su cola.

1. Cambia a **Modelo** y pulsa **Autodetectar**; comprueba que aparecen dos relaciones. Si falta alguna, añádela con **+ Añadir relación…**.
2. Crea `FactCalls[AgentID] *:1 DimAgent[AgentID]` (**Tabla de varios** `FactCalls`, **Tabla de uno** `DimAgent`, columna `AgentID` en ambos lados).
3. Crea `FactCalls[QueueID] *:1 DimQueue[QueueID]` del mismo modo.
4. Si el diagrama se ve desordenado, pulsa **Auto layout**.

![Diagrama del modelo con FactCalls relacionada con DimAgent y DimQueue](/docs/bi/images/docs/model-es.webp)

*Figura 2. Ambas relaciones están activas y son de dirección única (`*:1 (single)`).*

**Resultado esperado:** el resumen indica 3 tablas y 2 relaciones. Al pulsar cualquier línea se ve la cardinalidad `*:1`.

**Error común / deshacer:** «Elige dos tablas distintas» significa que seleccionaste la misma tabla dos veces. Quita una relación duplicada desde su panel de Propiedades y vuelve a crearla.

<a id="paso-3"></a>
### Paso 3: Crear medidas de SLA y operación

**Objetivo:** definir las cinco métricas operativas.

En **Modelo**, usa **Nueva medida** para cada fórmula (valida y guarda):

```dax
Answered Calls = SUM('FactCalls'[CallsAnswered])
```

```dax
Avg Handling (sec) = ROUND(AVERAGE('FactCalls'[HandleTimeSec]), 1)
```

```dax
Avg Wait (sec) = ROUND(AVERAGE('FactCalls'[WaitTimeSec]), 1)
```

```dax
Abandon Rate % = ROUND(DIVIDE(SUM('FactCalls'[AbandonedCalls]), SUM('FactCalls'[CallsAnswered]) + SUM('FactCalls'[AbandonedCalls])) * 100, 1)
```

```dax
SLA Compliance % = ROUND(DIVIDE(SUM('FactCalls'[SLAMet]), SUM('FactCalls'[CallsAnswered])) * 100, 1)
```

![Editor de medidas con la fórmula SLA Compliance %](/docs/bi/images/docs/measure-es.webp)

*Figura 3. `DIVIDE` protege los porcentajes si un filtro deja el contexto sin llamadas.*

**Resultado esperado:** sin filtros: `Answered Calls` = 161, `Avg Handling (sec)` = 201,8, `Avg Wait (sec)` = 101,8, `Abandon Rate %` = 5,3 y `SLA Compliance %` = 93,2.

**Error común / deshacer:** los porcentajes de estas fórmulas se multiplican por 100 para mostrarse como 5,3 o 93,2. Si tu formato es `0.0%`, el visual mostrará 530.0%; usa el formato `0.0` para estas dos medidas o quita el `* 100` de la fórmula.

<a id="paso-4"></a>
### Paso 4: Armar las tarjetas KPI y los gráficos

**Objetivo:** componer el panel de control.

1. Cambia a **Informe** y renombra la página a `Operational Control`.
2. Añade cuatro **Tarjetas**: `Answered Calls`, `Avg Handling (sec)`, `Avg Wait (sec)` y `Abandon Rate %`. Colócalas en una fila arriba.
3. Añade un **Gráfico de columnas agrupadas** con **Categoría** `FactCalls[HourSlot]` y **Medida** `SLA Compliance %`.
4. Añade una **Tabla** con `DimAgent[AgentName]` y las medidas `Answered Calls`, `Avg Handling (sec)` y `SLA Compliance %`.
5. Añade un **Gráfico de dona** con **Categoría** `FactCalls[Sentiment]` y **Medida** `Answered Calls`.
6. Pulsa cada visual y ajusta título o tamaño desde Propiedades/Formato para que nada se solape.

![Panel operativo con tarjetas KPI, columnas de SLA, tabla de agentes y dona de satisfacción](/docs/bi/images/docs/visuals-es.webp)

*Figura 4. La página terminada combina KPIs, SLA por hora, rendimiento por agente y distribución de sentimiento.*

**Resultado esperado:** las tarjetas muestran 161 / 201,8 / 101,8 / 5,3; pulsar una fila de agente filtra el gráfico de SLA; la dona muestra el reparto de llamadas atendidas por sentimiento.

**Error común / deshacer:** si `Sentiment` no aparece como categoría, confirma que se importó como texto. Si un visual muestra «Sin configurar», abre su configuración desde el menú del visual y vuelve a elegir los campos. Usa **Deshacer** o Suprimir para quitar un visual mal ubicado.

<a id="paso-5"></a>
### Paso 5: Revisar en modo Lectura y exportar

**Objetivo:** comprobar el panel como lector y compartirlo.

1. Usa el conmutador **Lectura** / **✎ Editar** de la barra del lienzo para pasar a **Lectura**. Pulsa una tarjeta, barra o fila para probar el filtrado cruzado; pulsa un espacio vacío para limpiarlo.
2. Elige **Archivo > Guardar** (`⌘S`).
3. Elige **Archivo > Exportar página como PDF…** (o **Exportar página como PDF vectorial…** para texto seleccionable) y exporta la página. Si necesitas los números en una hoja de cálculo, usa **Archivo > Exportar libro (XLSX)…**.

![Vista previa del PDF exportado del panel](/docs/bi/images/docs/export-es.webp)

*Figura 5. Exporta la página a PDF o XLSX para compartirla.*

**Resultado esperado:** el PDF exportado muestra las mismas tarjetas y gráficos; la vista de lectura filtra sin editar.

**Error común / deshacer:** si la exportación está deshabilitada, asegúrate de que ningún editor en línea tiene el foco y de que estás en la vista Informe con una página seleccionada. Vuelve a **✎ Editar** para seguir editando.

## Lista de comprobación: lo lograste

- [ ] `FactCalls` (12 filas), `DimAgent` (6 filas) y `DimQueue` (4 filas) están importadas.
- [ ] Dos relaciones `*:1` activas conectan hechos con dimensiones.
- [ ] Las cinco medidas muestran 161 / 201,8 / 101,8 / 5,3 / 93,2.
- [ ] La página tiene cuatro tarjetas, gráfico de columnas de SLA, tabla de agentes y dona de sentimiento.
- [ ] El panel se abre en modo Lectura y se exporta a PDF.

## Reto opcional

Añade un **Segmentador** para `DimQueue[QueueName]` y otro para `DimAgent[Shift]`. Después configura las interacciones con **Editar interacciones** para que la tabla de agentes filtre cruzadamente el gráfico de SLA. Guarda la composición como segunda página y exporta un PDF de varias páginas.

## Siguiente tutorial

[07. Informe tabular y matriz (P&L)](../07-tabular-reporting/): construye un estado financiero con matriz y exporta a PDF vectorial y Excel.
