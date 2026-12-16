---
title: "06. Dashboard de Control Operacional (Call Center y SLA)"
description: "Construye paso a paso un Operational Reporting Dashboard completo en Decode BI con modelo estrella de 3 tablas, medidas DAX de SLA y abandono, KPIs, gráfico de dona y tabla de rendimiento."
---

Un **Operational Reporting Dashboard** (dashboard de control operacional) permite monitorear en tiempo real o por turnos la operación diaria de un centro de atención, logística o mesa de ayuda: volumen atendido, tiempos de respuesta, cumplimiento de SLA, tasa de abandono, rendimiento por agente y satisfacción del cliente (CSAT).

En este tutorial construirás este dashboard de principio a fin en **Decode BI** usando un modelo en estrella de **3 tablas** (`FactCalls`, `DimAgent` y `DimQueue`).

---

## 1. Conjunto de datos operacional (3 tablas)

Crea una carpeta `operational_data/` y guarda los siguientes tres archivos CSV:

### `DimAgent.csv` (Dimensión de Agentes)
```csv
AgentID,AgentName,Availability,Shift
A1,Anna Cole,Available,Morning
A2,Curtis Miller,Available,Morning
A3,Karen Castillo,On Call,Afternoon
A4,Mike Novak,Available,Afternoon
A5,Elena Torres,Wrap-Up,Night
A6,David Kim,Available,Night
```

### `DimQueue.csv` (Dimensión de Colas de Servicio)
```csv
QueueID,QueueName,Priority
Q1,Enterprise Support,P1
Q2,Billing & Renewals,P2
Q3,Technical Onboarding,P2
Q4,Incident Escalations,P1
```

### `FactCalls.csv` (Tabla de Hechos de Llamadas)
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

---

## 2. Crear el proyecto e importar las 3 tablas

1. Abre **Decode BI** y pulsa **Archivo > Nuevo proyecto** (`⌘N`) con el nombre `OperationalControl`.
2. En la pestaña **Inicio > Obtener datos**, selecciona **CSV** e importa `FactCalls.csv`, `DimAgent.csv` y `DimQueue.csv`.
3. Opcionalmente abre **Inicio > Transformar** (`DataPrepSheet`) para verificar los tipos numéricos (`CallsAnswered`, `HandleTimeSec`, `WaitTimeSec`, `SLAMet` como enteros).

---

## 3. Modelado en estrella (Vista Modelo)

1. Cambia a la vista **Modelo** en la barra vertical izquierda.
2. Arrastra directamente desde la columna `FactCalls[AgentID]` hacia `DimAgent[AgentID]` para crear una relación `*:1` (dirección única).
3. Arrastra desde `FactCalls[QueueID]` hacia `DimQueue[QueueID]` para crear la segunda relación `*:1`.
4. En el panel derecho **Propiedades** de la vista Modelo puedes configurar ordenamiento (`Sort by Column`) o almacenamiento (`Import` / `DirectQuery` / `Dual`).

---

## 4. Crear las medidas operacionales en DAX

En **Modelado > Nueva medida**, crea estas cinco métricas:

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

---

## 5. Construir el Operational Reporting Dashboard

Regresa a la vista **Informe** y renombra la página haciendo doble clic en la pestaña inferior a `Operational Control`:

1. **Bloque superior izquierdo (4 tarjetas KPI):**
   - Inserta 4 visuales de tipo **Tarjeta KPI** y vincula respectivamente `Answered Calls` (`161`), `Avg Handling (sec)` (`201.8`), `Avg Wait (sec)` (`101.8`) y `Abandon Rate %` (`5.3`).
2. **Bloque superior derecho (SLA por hora):**
   - Inserta un **Gráfico de columnas agrupadas** con `FactCalls[HourSlot]` en el eje X y `SLA Compliance %` en valores Y.
3. **Bloque inferior izquierdo (Rendimiento por agente):**
   - Inserta una **Tabla** con `DimAgent[AgentName]` como dimensión y las medidas `Answered Calls`, `Avg Handling (sec)` y `SLA Compliance %`.
4. **Bloque inferior derecho (CSAT Distribution):**
   - Inserta un **Gráfico de dona** con `FactCalls[Sentiment]` en leyenda/categoría y `Answered Calls` en valores. Decode BI mostrará automáticamente el **Total** centrado dentro del anillo y el porcentaje de cada categoría.

---

## 6. Monitoreo y diagnóstico operacional

- **Modo Vista / Edición:** Usa el interruptor **Edit / View** en la barra superior del lienzo para alternar entre diseño y lectura ejecutiva sin guías de edición.
- **Actualización automática (`PB-36`):** En **Vista > Auto Refresh** configura un intervalo periódico (por ejemplo cada 30 segundos) para mantener los indicadores operacionales al día.
- **Analizador de rendimiento (`PB-86`):** Abre **Vista > Analizador de rendimiento** para auditar el tiempo exacto de consulta, caché y renderizado de cada visual del tablero.
- **Exportación:** Exporta el reporte operacional a **PDF**, **SVG** o **Excel** desde **Inicio > Exportar**.
