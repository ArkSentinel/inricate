---
title: "02. Modelo en estrella de ventas"
description: Importa sales.csv y products.csv, crea una relación *:1, marca la tabla de fechas, escribe medidas con CALCULATE y DIVIDE, y añade segmentadores por categoría a un informe.
sidebar:
  label: "02. Esquema estrella ventas (25 min)"
---

| Nivel | Tiempo estimado | Requisitos | Resultado final |
|---|---|---|---|
| Principiante–Intermedio | 25 min | Decode BI abierto; conjuntos de datos descargados | Un esquema en estrella de dos tablas con relación, tabla de fechas, descuento medido y ventas por categoría, y un informe con segmentadores |

**Requisitos previos:** saber crear un proyecto e importar un CSV (consulta [01. Tu primer informe en 15 minutos](../01-first-project-financial/)).

**Lo que vas a construir:** un modelo de ventas donde `Sales` es la tabla de hechos y `Products` la dimensión. Las relacionarás por `ProductID`, compararás valor de lista con ingresos facturados, aislarás los ingresos de Electronics con `CALCULATE` y filtrarás el informe por categoría de producto.

## Conjunto de datos

Descarga ambos archivos (datos sintéticos):

- [`sales.csv`](/docs/bi/datasets/sales.csv) (10 filas) — tabla de hechos
- [`products.csv`](/docs/bi/datasets/products.csv) (6 filas) — dimensión de productos

| Tabla | Columna | Tipo | Ejemplo |
|---|---|---|---|
| `Sales` | `SaleID` | Número | `101` |
| `Sales` | `OrderDate` | Fecha | `2025-01-05` |
| `Sales` | `ProductID` | Número | `1` |
| `Sales` | `Quantity` | Número | `2` |
| `Sales` | `Discount` | Número | `0.00` |
| `Sales` | `Amount` | Número | `2400.00` |
| `Products` | `ProductID` | Número | `1` |
| `Products` | `ProductName` | Texto | `Laptop Pro` |
| `Products` | `Category` | Texto | `Electronics` |
| `Products` | `UnitPrice` | Número | `1200.00` |

```mermaid
erDiagram
    PRODUCTS ||--o{ SALES : "1:N por ProductID"
    PRODUCTS {
        int ProductID
        string ProductName
        string Category
        number UnitPrice
    }
    SALES {
        int SaleID
        date OrderDate
        int ProductID
        int Quantity
        number Discount
        number Amount
    }
```

> **Nota sobre los datos:** estos archivos de práctica no traen columna `Country`. Los pasos usan `Products[Category]` y `Products[ProductName]` para los segmentadores. Si repites el ejercicio con tus propios archivos que sí incluyan `Country`, añade un segundo **Segmentador** sobre esa columna del mismo modo.

## Pasos

1. [Crear el proyecto e importar ambas tablas](#paso-1)
2. [Crear la relación en la vista Modelo](#paso-2)
3. [Marcar la tabla de fechas](#paso-3)
4. [Crear medidas DAX con CALCULATE y DIVIDE](#paso-4)
5. [Armar el informe con tarjetas, columnas y segmentadores](#paso-5)

<a id="paso-1"></a>
### Paso 1: Crear el proyecto e importar ambas tablas

**Objetivo:** cargar los dos CSV en un mismo proyecto.

1. Elige **Archivo > Nuevo proyecto…** (`⌘N`), nombra el proyecto `Sales Star Schema` y pulsa **Crear**.
2. En **Inicio**, pulsa **Obtener datos**, elige **CSV**, pulsa **Elegir…**, selecciona `products.csv`, escribe **Nombre de la tabla** `Products`, pulsa **Previsualizar** y luego **Importar**.
3. Repite **Obtener datos** para `sales.csv`, con **Nombre de la tabla** `Sales`. Pulsa **Previsualizar** y luego **Importar**.

![Vista Modelo con las tablas Sales y Products](/docs/bi/images/docs/model-es.webp)

*Figura 1. Tras ambas importaciones, la vista Modelo lista `Products` (6 filas) y `Sales` (10 filas).*

**Resultado esperado:** existen dos tablas en el modelo, con 6 filas de producto y 10 filas de venta.

**Error común / deshacer:** si la tabla de productos se llamó `products` en lugar de `Products`, las fórmulas DAX solo funcionarán si usas el nombre exacto que muestra el modelo. Quita la tabla en **Modelo** e impórtala de nuevo con el nombre exacto.

<a id="paso-2"></a>
### Paso 2: Crear la relación en la vista Modelo

**Objetivo:** conectar cada venta con su producto (`*:1`, varios a uno).

1. Cambia a **Modelo** en la barra lateral izquierda.
2. Pulsa **Autodetectar**. Si un aviso indica que se detectaron relaciones, revisa la línea entre `Sales[ProductID]` y `Products[ProductID]`.
3. Si no se crea ninguna relación, pulsa **+ Añadir relación…** (o haz clic derecho en **Relaciones** y elige **Añadir relación…**).
4. Define **Tabla de varios** `Sales`, **Columna de varios** `ProductID`, **Tabla de uno** `Products`, **Columna de uno** `ProductID`, cardinalidad **Varios a uno (N:1)** y pulsa **Añadir**.

![Diagrama del modelo con una relación *:1 entre Sales y Products](/docs/bi/images/docs/model-es.webp)

*Figura 2. La etiqueta de la relación dice `*:1 (single)` y conecta `Sales[ProductID]` con `Products[ProductID]`.*

**Resultado esperado:** aparece una línea de relación entre las tablas y el resumen indica «2 tablas · 1 relación · 0 medidas».

**Error común / deshacer:** si aparece «Elige una columna en ambos lados», vuelve a seleccionar las columnas en los desplegables. Para quitar una relación equivocada, pulsa la línea y usa **Eliminar relación** en Propiedades (o Deshacer `⌘Z`).

<a id="paso-3"></a>
### Paso 3: Marcar la tabla de fechas

**Objetivo:** indicar a Decode BI qué columna impulsa la inteligencia de tiempo.

1. En la vista **Modelo**, busca `Sales[OrderDate]` en la lista de tablas de la barra lateral.
2. Haz clic derecho en `OrderDate` y elige **Marcar como tabla de fechas**.
3. En el aviso de resultado verás «Marcado Sales[OrderDate] como la tabla de fechas.» (o el mensaje equivalente de la app).

**Resultado esperado:** la barra de estado sigue indicando que el modelo es válido y `OrderDate` queda como columna de fecha marcada.

**Error común / deshacer:** si la opción ya está marcada, la columna ya lo era. Para cambiarla, marca otra columna de fecha; la marca nueva sustituye a la anterior.

<a id="paso-4"></a>
### Paso 4: Crear medidas DAX con CALCULATE y DIVIDE

**Objetivo:** calcular ingresos facturados, valor de lista, descuento y una medida filtrada.

Abre **Modelo** y crea estas medidas con **Nueva medida** (valida cada una antes de guardar):

```dax
Total Revenue = SUM('Sales'[Amount])
```

```dax
Gross List Value = SUMX('Sales', 'Sales'[Quantity] * RELATED('Products'[UnitPrice]))
```

```dax
Discount Savings = [Gross List Value] - [Total Revenue]
```

```dax
Discount Rate % = DIVIDE([Discount Savings], [Gross List Value])
```

```dax
Electronics Revenue = CALCULATE([Total Revenue], 'Products'[Category] = "Electronics")
```

Formatos sugeridos: `#,##0.00` para las tres primeras medidas, `0.0%` para `Discount Rate %` y `#,##0.00` para `Electronics Revenue`.

![Hoja de medida con Discount Rate % validada](/docs/bi/images/docs/measure-es.webp)

*Figura 3. `DIVIDE` devuelve un resultado seguro si el denominador está vacío o es cero.*

**Resultado esperado:** sin filtros, las medidas evalúan así:

| Medida | Valor esperado |
|---|---|
| `Total Revenue` | 7.067,50 |
| `Gross List Value` | 7.305,00 |
| `Discount Savings` | 237,50 |
| `Discount Rate %` | 3,3% |
| `Electronics Revenue` | 4.845,00 |

**Error común / deshacer:** `RELATED` solo funciona cuando la relación `Sales → Products` existe y está activa. Si ves un error que menciona `RELATED`, vuelve al paso 2 y confirma la relación por `ProductID`. Edita cualquier medida haciendo clic derecho y eligiendo **Editar…**.

<a id="paso-5"></a>
### Paso 5: Armar el informe con tarjetas, columnas y segmentadores

**Objetivo:** presentar las medidas y filtrarlas de forma interactiva.

1. Cambia a **Informe**.
2. Añade una **Tarjeta** para `Total Revenue`.
3. Añade un **Gráfico de columnas agrupadas** con **Categoría** `Products[Category]` y **Medida** `Total Revenue`.
4. Añade un **Segmentador** con la columna `Products[Category]`. Si se abre la configuración del segmentador, elige **Presentación** **Mosaicos** y pulsa **Aplicar**.
5. Añade un segundo **Segmentador** con la columna `Products[ProductName]` para acotar el gráfico a productos concretos.

![Informe con ingresos por categoría y dos segmentadores](/docs/bi/images/docs/visuals-es.webp)

*Figura 4. Al pulsar un mosaico de categoría se filtran el gráfico de columnas y la tarjeta.*

**Resultado esperado:** el gráfico por categoría muestra Electronics 4.845,00, Accessories 1.142,50 y Furniture 1.080,00. Al seleccionar **Electronics** en el segmentador, la tarjeta queda en 4.845,00.

**Error común / deshacer:** si un mosaico del segmentador no filtra el gráfico, pulsa **Editar interacciones** en la barra del lienzo y comprueba que la interacción sea **Cross-filter** y no **None**. Usa **Clear selection** (limpiar selección) en el segmentador para restablecer la vista.

## Lista de comprobación: lo lograste

- [ ] `Products` y `Sales` están importadas con los nombres exactos.
- [ ] Una relación `*:1` activa conecta `Sales[ProductID]` con `Products[ProductID]`.
- [ ] `Sales[OrderDate]` está marcada como tabla de fechas.
- [ ] Las cinco medidas están guardadas y muestran los totales esperados.
- [ ] El informe tiene tarjeta, gráfico de columnas por categoría y segmentadores de categoría y producto.

## Reto opcional

Crea la medida `Revenue per Unit = DIVIDE([Total Revenue], SUM('Sales'[Quantity]))` y muéstrala en una matriz con `Products[Category]` en filas. Después añade un **Gráfico de dona** de `Total Revenue` por `Products[ProductName]` y prueba el resaltado cruzado desde el gráfico de columnas.

## Siguiente tutorial

[03. Limpiar y combinar datos con DataPrep](../03-etl-data-preparation/): filtra, cambia tipos y combina tablas antes de que lleguen al modelo.
