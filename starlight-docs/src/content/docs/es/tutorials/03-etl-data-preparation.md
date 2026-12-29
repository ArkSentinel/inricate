---
title: "03. Limpiar y combinar datos con DataPrep"
description: Agrega orígenes CSV en DataPrep, filtra y cambia tipos, combina ventas con productos, previsualiza el flujo y carga la tabla limpia en el modelo de Decode BI.
sidebar:
  label: "03. DataPrep (25 min)"
---

| Nivel | Tiempo estimado | Requisitos | Resultado final |
|---|---|---|---|
| Intermedio | 20–25 min | Decode BI abierto; ambos CSV descargados | Una consulta de DataPrep reutilizable que filtra ventas de importe alto, cambia tipos, combina datos de producto y carga una tabla limpia al modelo |

**Requisitos previos:** manejo básico de tablas y columnas (recomendado: [02. Modelo en estrella de ventas](../02-sales-star-schema/)).

**Lo que vas a construir:** un flujo de transformación llamado `SalesClean` que conserva ventas con `Amount >= 300`, añade una columna `NetPerUnit` y combina `products.csv` para que la tabla limpia ya incluya categoría y precio unitario. Los pasos de DataPrep no son destructivos: puedes reordenarlos, editarlos o quitarlos antes de aplicar.

## Conjunto de datos

Descarga ambos archivos (datos sintéticos):

- [`sales.csv`](/docs/bi/datasets/sales.csv) (10 filas)
- [`products.csv`](/docs/bi/datasets/products.csv) (6 filas)

| Tabla | Columna | Tipo | Ejemplo |
|---|---|---|---|
| `sales` | `SaleID`, `ProductID`, `Quantity` | Número | `101`, `1`, `2` |
| `sales` | `OrderDate` | Fecha | `2025-01-05` |
| `sales` | `Discount` | Número | `0.10` |
| `sales` | `Amount` | Número | `2400.00` |
| `products` | `ProductID` | Número | `1` |
| `products` | `ProductName`, `Category` | Texto | `Laptop Pro`, `Electronics` |
| `products` | `UnitPrice` | Número | `1200.00` |

## Pasos

1. [Crear el proyecto y abrir DataPrep](#paso-1)
2. [Agregar ambos orígenes CSV](#paso-2)
3. [Filtrar filas con Amount >= 300](#paso-3)
4. [Cambiar el tipo de ProductID](#paso-4)
5. [Añadir la columna personalizada NetPerUnit](#paso-5)
6. [Combinar ventas con productos](#paso-6)
7. [Previsualizar, aplicar y cargar al modelo](#paso-7)
8. [Opcional: revisar el editor DTL](#paso-8)

<a id="paso-1"></a>
### Paso 1: Crear el proyecto y abrir DataPrep

**Objetivo:** iniciar un proyecto que alojará la tabla transformada.

1. Elige **Archivo > Nuevo proyecto…** (`⌘N`), nombra el proyecto `Prep Practice` y pulsa **Crear**.
2. Elige **Archivo > Data Prep…** (`⇧⌘T`) o pulsa **DataPrep** en la cinta **Inicio**. Se abre la ventana **Preparación de datos** con las pestañas **Inicio**, **Transformar**, **Agregar columna** y **Vista**.

![Ventana de Preparación de datos con la lista de consultas vacía](/docs/bi/images/docs/dataprep-es.webp)

*Figura 1. Preparación de datos empieza sin consultas; las consultas aparecen en el panel izquierdo.*

**Resultado esperado:** la ventana de Preparación de datos está abierta y muestra «Aún no hay consultas de transformación.»

**Error común / deshacer:** si la opción de menú está deshabilitada, abre antes un proyecto. Al cerrar DataPrep con cambios sin aplicar, la app pregunta si quieres aplicarlos o descartarlos.

<a id="paso-2"></a>
### Paso 2: Agregar ambos orígenes CSV

**Objetivo:** registrar `sales.csv` y `products.csv` como consultas.

1. En la pestaña **Inicio**, pulsa **Agregar origen CSV…** y selecciona `sales.csv`. Nombra la consulta `sales` si el diálogo pide ID/nombre.
2. Pulsa **Agregar origen CSV…** otra vez y selecciona `products.csv`; nómbrala `products`.
3. Selecciona la consulta `sales` en el panel izquierdo. El panel **Pasos aplicados** de la derecha muestra el paso inicial de origen.

**Resultado esperado:** ambas consultas aparecen en la lista y la cuadrícula de vista previa muestra las 10 filas de ventas.

**Error común / deshacer:** si un origen tiene un delimitador o columnas incorrectos, quita la consulta de origen y agrégalo de nuevo. Usa **Vista previa** para refrescar la cuadrícula tras cada paso.

<a id="paso-3"></a>
### Paso 3: Filtrar filas con Amount >= 300

**Objetivo:** conservar solo ventas de 300 o más.

1. Con `sales` seleccionada, ve a la pestaña **Transformar**.
2. En el desplegable de operaciones **Agregar paso**, elige **Filtrar filas**.
3. Completa **Columna** `Amount`, **Operador** `Ge` y **Valor** `300`.
4. Pulsa **Agregar paso** y luego **Aplicar** o **Vista previa** para ejecutar el paso.

![DataPrep con el paso Filtrar filas configurado y la vista previa](/docs/bi/images/docs/dataprep-es.webp)

*Figura 2. Filtrar filas conserva 6 de las 10 filas de ventas.*

**Resultado esperado:** la vista previa muestra 6 filas: SaleID 101, 103, 104, 105, 107 y 109. El paso aparece en **Pasos aplicados**.

**Error común / deshacer:** si la vista previa queda vacía, comprueba que `Amount` es numérica; escribe `300` sin símbolos de moneda. Selecciona el paso y pulsa **Quitar** (o Deshacer) para borrarlo y probar de nuevo.

<a id="paso-4"></a>
### Paso 4: Cambiar el tipo de ProductID

**Objetivo:** asegurar que `ProductID` sea un entero explícito antes de combinar.

1. En la pestaña **Transformar**, elige **Cambiar tipo**.
2. Define **Columna** `ProductID`, **Tipo destino** `Int64` y **En error** `Fail`.
3. Pulsa **Agregar paso** y luego **Vista previa**.

**Resultado esperado:** el paso se añade y la vista previa sigue mostrando 6 filas con `ProductID` como entero.

**Error común / deshacer:** si falla la conversión, usa **En error** `Null` para ver qué filas tienen valores inesperados o quita el paso. El CSV original nunca se modifica.

<a id="paso-5"></a>
### Paso 5: Añadir la columna personalizada NetPerUnit

**Objetivo:** calcular el importe medio por unidad de cada venta.

1. En la pestaña **Agregar columna** (o en la misma lista de operaciones), elige **Columna personalizada**.
2. Define **Columna de salida** `NetPerUnit`, **Columna** `Amount`, **Operador (Add/Sub/Mul/Div)** `Div` y **Columna o número derecho** `Quantity`.
3. Pulsa **Agregar paso** y luego **Vista previa**.

**Resultado esperado:** la vista previa muestra una nueva columna `NetPerUnit`; para SaleID 101 vale `1200`.

**Error común / deshacer:** si escribiste un nombre de columna con espacios, usa el nombre exacto `Quantity`. Quita el paso si la división no era lo que querías.

<a id="paso-6"></a>
### Paso 6: Combinar ventas con productos

**Objetivo:** enriquecer cada venta con nombre de producto, categoría y precio unitario.

1. Con `sales` seleccionada en **Transformar**, elige **Combinar consulta**.
2. Completa **Consulta derecha** `products`, **Clave izquierda** `ProductID`, **Clave derecha** `ProductID`, **Tipo de unión** `Left` y deja **Prefijo derecho** vacío (o escribe `Product_` si quieres prefijar las columnas).
3. Pulsa **Agregar paso** y luego **Vista previa**. Si se informan claves duplicadas, revisa el aviso antes de continuar.

**Resultado esperado:** la vista previa tiene 6 filas con las columnas de producto (`ProductName`, `Category`, `UnitPrice`) unidas a cada venta. Las 4 filas de importe bajo se filtraron antes de combinar.

**Error común / deshacer:** si la unión devuelve más filas de las esperadas, revisa las claves y si `products` tiene `ProductID` duplicados. Si todo sale nulo, confirma que ambas claves se llaman `ProductID` y se convirtieron de forma coherente.

<a id="paso-7"></a>
### Paso 7: Previsualizar, aplicar y cargar al modelo

**Objetivo:** enviar el resultado limpio del flujo al modelo del proyecto.

1. En **Propiedades de consulta**, deja marcado **Cargar al modelo**.
2. Opcionalmente renombra la consulta a `SalesClean` (clic derecho en la consulta y **Cambiar nombre de consulta…**).
3. Pulsa **Vista previa** una última vez y luego **Aplicar**. Cuando se apliquen los cambios, pulsa **Cerrar y aplicar** para volver a la ventana principal.

![Consulta de DataPrep aplicada y cargada en el modelo](/docs/bi/images/docs/dataprep-es.webp)

*Figura 3. Los pasos aplicados construyen la tabla; Aplicar carga el resultado en el modelo.*

**Resultado esperado:** de vuelta en la vista **Modelo**, aparece la tabla `SalesClean` con 6 filas y las columnas combinadas. Los CSV originales en disco no cambian.

**Error común / deshacer:** si al cerrar avisa de cambios sin aplicar, pulsa **Aplicar** primero (o **Descartar** para conservar el estado anterior). Puedes reabrir DataPrep después para editar pasos; el historial aplicado se conserva.

<a id="paso-8"></a>
### Paso 8: Opcional — revisar el editor DTL

**Objetivo:** ver la forma textual del mismo flujo.

1. En DataPrep, pulsa **Editor DTL** en la pestaña **Inicio** (compatible con Power Query M).
2. Pulsa **Cargar desde pasos** para mostrar el script generado por tus pasos aplicados.
3. Usa **Validar y previsualizar** para comprobarlo. Pulsa **Aplicar a los pasos** solo si cambiaste el script a propósito.

![Editor DTL con un script validado generado desde los pasos](/docs/bi/images/docs/dataprep-es.webp)

*Figura 4. El editor DTL traduce entre pasos aplicados y un script compatible con Power Query M.*

**Resultado esperado:** el editor DTL muestra un script válido con los pasos de origen, filtro, conversión, columna derivada y combinación.

**Error común / deshacer:** si un paso muestra una insignia «DTL parcial» o «DTL no compatible», sigue editando con los pasos visuales. Descarta las ediciones del script no aplicadas al cerrar si no querías cambiar el flujo.

## Lista de comprobación: lo lograste

- [ ] Los orígenes `sales` y `products` se agregaron en DataPrep.
- [ ] El flujo conserva filas con `Amount >= 300` (6 filas).
- [ ] `ProductID` está convertido a `Int64`.
- [ ] `NetPerUnit` equivale a `Amount / Quantity`.
- [ ] La tabla combinada incluye columnas de producto y se carga en el modelo.
- [ ] Los archivos CSV originales siguen intactos.

## Reto opcional

Añade un paso **Agrupar por** después de la combinación: agrupa por `Category` y suma `Amount` en `TotalAmount`. Luego crea un **Gráfico de columnas agrupadas** de `TotalAmount` por `Category` en una página nueva del informe.

## Siguiente tutorial

[04. Inventario y RR. HH. con matrices y YTD](../04-inventory-and-hr-analytics/): construye matrices con subtotales y medidas condicionales.
