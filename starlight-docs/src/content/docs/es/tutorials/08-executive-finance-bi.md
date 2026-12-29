---
title: "08. Finanzas ejecutivas y variación (cascada y tendencia)"
description: Construye un panel ejecutivo de finanzas en Decode BI con Ingresos frente a Presupuesto, EBITDA y margen, comparación por departamento, cascada y tendencia mensual.
sidebar:
  label: "08. Finanzas ejecutivas (25 min)"
---

| Nivel | Tiempo estimado | Requisitos | Resultado final |
|---|---|---|---|
| Intermedio | 25 min | Decode BI abierto; tres archivos CSV creados con los datos de abajo | Una página ejecutiva con tarjetas de Ingresos/Presupuesto/EBITDA, columnas por departamento, cascada y tendencia mensual |

**Requisitos previos:** sabes crear relaciones, medidas y visuales básicos (consulta [02. Modelo en estrella de ventas](../02-sales-star-schema/)).

**Lo que vas a construir:** un resumen ejecutivo que responde si el trimestre superó el presupuesto, qué departamentos impulsaron los ingresos, cómo evolucionó el margen EBITDA y qué partidas explican el cambio del resultado operativo.

## Conjunto de datos

Guarda estos CSV sintéticos en una carpeta:

**`DimDepartment.csv`**

```csv
DeptID,Department,Division
D1,Enterprise Cloud,Platform
D2,Analytics Suite,Applications
D3,Professional Services,Services
D4,Support & Success,Customer
```

**`DimBridge.csv`**

```csv
StepOrder,BridgeItem
1,Gross Revenue
2,Cloud Hosting
3,R&D Engineering
4,Go-To-Market
5,G&A Overhead
```

**`FactFinance.csv`**

```csv
TxnID,DeptID,Month,Revenue,Budget,EBITDA,BridgeItem,BridgeDelta
T01,D1,2026-01,240000,225000,72000,Gross Revenue,680000
T02,D2,2026-01,195000,190000,58000,Cloud Hosting,-125000
T03,D3,2026-01,135000,130000,27000,R&D Engineering,-165000
T04,D4,2026-01,110000,105000,31000,Go-To-Market,-130000
T05,D1,2026-02,265000,245000,82000,G&A Overhead,-72000
T06,D2,2026-02,210000,200000,64000,Gross Revenue,120000
T07,D3,2026-02,142000,135000,29000,Cloud Hosting,-22000
T08,D4,2026-02,118000,110000,34000,R&D Engineering,-28000
T09,D1,2026-03,295000,270000,94000,Go-To-Market,-24000
T10,D2,2026-03,228000,215000,71000,G&A Overhead,-14000
T11,D3,2026-03,155000,145000,33000,Gross Revenue,140000
T12,D4,2026-03,125000,115000,36000,Cloud Hosting,-18000
```

| Tabla | Columna | Tipo | Ejemplo |
|---|---|---|---|
| `FactFinance` | `TxnID`, `DeptID`, `Month`, `BridgeItem` | Texto | `T01`, `D1`, `2026-01`, `Gross Revenue` |
| `FactFinance` | `Revenue`, `Budget`, `EBITDA`, `BridgeDelta` | Número | `240000`, `225000`, `72000`, `680000` |
| `DimDepartment` | `DeptID`, `Department`, `Division` | Texto | `D1`, `Enterprise Cloud`, `Platform` |
| `DimBridge` | `StepOrder`, `BridgeItem` | Número / Texto | `1`, `Gross Revenue` |

## Pasos

1. [Crear el proyecto e importar las tres tablas](#paso-1)
2. [Relacionar finanzas con departamentos y partidas](#paso-2)
3. [Crear medidas ejecutivas](#paso-3)
4. [Armar la página ejecutiva](#paso-4)
5. [Guardar y exportar para el comité](#paso-5)

<a id="paso-1"></a>
### Paso 1: Crear el proyecto e importar las tres tablas

**Objetivo:** cargar los hechos financieros y ambas dimensiones.

1. Elige **Archivo > Nuevo proyecto…** (`⌘N`), nómbralo `ExecutiveFinance` y pulsa **Crear**.
2. Usa **Inicio > Obtener datos > CSV** para importar `FactFinance.csv` como `FactFinance`, `DimDepartment.csv` como `DimDepartment` y `DimBridge.csv` como `DimBridge`.

**Resultado esperado:** `FactFinance` tiene 12 filas, `DimDepartment` 4 y `DimBridge` 5.

**Error común / deshacer:** si la columna `Month` se interpreta como fecha en lugar de texto, no afecta a las medidas; si más adelante `Month` no aparece como categoría de gráfico, usa una tabla en vez de gráfico de líneas o crea una etiqueta de mes de texto en DataPrep. Quita una tabla con nombre incorrecto desde **Modelo** y vuelve a importarla.

<a id="paso-2"></a>
### Paso 2: Relacionar finanzas con departamentos y partidas

**Objetivo:** crear relaciones `*:1`.

1. En **Modelo**, crea `FactFinance[DeptID] *:1 DimDepartment[DeptID]` con **+ Añadir relación…** (o verifícala tras **Autodetectar**).
2. Crea `FactFinance[BridgeItem] *:1 DimBridge[BridgeItem]`.
3. Confirma que ambas relaciones están activas.

![Diagrama del modelo con FactFinance relacionada con DimDepartment y DimBridge](/docs/bi/images/docs/model-es.webp)

*Figura 1. Ambas relaciones son `*:1` activas desde la tabla de hechos a las dimensiones.*

**Resultado esperado:** 3 tablas, 2 relaciones, 0 medidas.

**Error común / deshacer:** `DimBridge[BridgeItem]` debe tener valores únicos; si aparece un aviso de claves duplicadas, revisa el CSV por nombres de partida repetidos. Quita una relación incorrecta desde Propiedades.

<a id="paso-3"></a>
### Paso 3: Crear medidas ejecutivas

**Objetivo:** definir ingresos, presupuesto, EBITDA, margen e impacto de partidas.

En **Modelo**, crea estas medidas con **Nueva medida**:

```dax
Revenue = SUM('FactFinance'[Revenue])
```

```dax
Budget = SUM('FactFinance'[Budget])
```

```dax
EBITDA = SUM('FactFinance'[EBITDA])
```

```dax
EBITDA Margin % = ROUND(DIVIDE(SUM('FactFinance'[EBITDA]), SUM('FactFinance'[Revenue])) * 100, 1)
```

```dax
Bridge Impact = SUM('FactFinance'[BridgeDelta])
```

Usa `#,##0` o `#,##0.00` para importes y `0.0` para `EBITDA Margin %`.

**Resultado esperado:** sin filtros, `Revenue` = 2.218.000, `Budget` = 2.085.000, `EBITDA` = 631.000, `EBITDA Margin %` = 28,4 y `Bridge Impact` = 342.000.

**Error común / deshacer:** si `EBITDA Margin %` muestra 2844,0, quita el `* 100` de la fórmula o cambia el formato a porcentaje. Valida la fórmula antes de guardar.

<a id="paso-4"></a>
### Paso 4: Armar la página ejecutiva

**Objetivo:** organizar el panel ejecutivo con jerarquía clara.

1. Abre **Informe** y renombra la página a `Executive Summary`.
2. Añade cuatro **Tarjetas** en la parte superior: `Revenue`, `Budget`, `EBITDA` y `EBITDA Margin %`.
3. Añade un **Gráfico de columnas agrupadas** con **Categoría** `DimDepartment[Department]` y las medidas `Revenue` y `Budget`.
4. Añade un **Gráfico de cascada** con **Categoría** `DimBridge[BridgeItem]` y **Medida** `Bridge Impact`.
5. Añade un **Gráfico de líneas** con **Categoría** `FactFinance[Month]` y **Medida** `Revenue` (repítelo con `EBITDA`, o usa una **Tabla** por `Month` con `Revenue`, `Budget` y `EBITDA` si tu compilación no ofrece `Month` como categoría).
6. Añade un **Segmentador** sobre `DimDepartment[Department]` y comprueba que todos los visuales se actualizan juntos.

![Panel ejecutivo con tarjetas KPI, columnas por departamento, cascada y tendencia mensual](/docs/bi/images/docs/visuals-es.webp)

*Figura 2. La página ejecutiva combina KPIs, variación por departamento, el puente y la tendencia mensual.*

**Resultado esperado:** las tarjetas muestran 2.218.000 / 2.085.000 / 631.000 / 28,4. El gráfico por departamento compara ingresos con presupuesto. La cascada muestra las cinco partidas con un neto de 342.000 (ilustración sintética, no una conciliación contable completa).

**Error común / deshacer:** una cascada necesita exactamente una medida; quita la segunda si la hoja de configuración no deja colocarla. Si una tarjeta queda vacía, su medida no se guardó o se colocó antes de validar; reconfigúrala desde el menú del visual.

<a id="paso-5"></a>
### Paso 5: Guardar y exportar para el comité

**Objetivo:** entregar el panel como documento.

1. Guarda con **Archivo > Guardar** (`⌘S`).
2. Exporta con **Archivo > Exportar página como PDF vectorial…** para el paquete del comité, o **Exportar libro (XLSX)…** si el equipo de finanzas quiere los números subyacentes.
3. Verifica que el PDF incluye tarjetas, gráfico, cascada y tendencia.

**Resultado esperado:** un PDF exportado con texto y números legibles y, opcionalmente, un XLSX con una hoja por visual consultable.

**Error común / deshacer:** si no se exporta ninguna página, pulsa primero el lienzo del informe. Si el texto del PDF se ve borroso, usa el PDF vectorial en lugar del PDF ráster.

## Lista de comprobación: lo lograste

- [ ] `FactFinance`, `DimDepartment` y `DimBridge` están importadas con nombres exactos.
- [ ] Dos relaciones `*:1` activas conectan hechos con ambas dimensiones.
- [ ] Las cinco medidas devuelven 2.218.000 / 2.085.000 / 631.000 / 28,4 / 342.000.
- [ ] La página tiene tarjetas KPI, columnas por departamento, cascada, tendencia mensual y segmentador de departamento.
- [ ] La página se exporta a PDF vectorial.

## Reto opcional

Añade la medida `Budget Variance = [Revenue] - [Budget]` y muéstrala en una **Tabla** por departamento. Después pon un título personalizado al gráfico de cascada y confirma que las partidas positivas y negativas se ordenan por `DimBridge[StepOrder]` en los datos del modelo.

## Siguiente tutorial

[09. Embudo de ventas, productos y territorios](../09-sales-funnel-territory/): construye un panel comercial con embudo, treemap y barras por territorio.
