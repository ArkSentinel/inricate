---
title: "04. Inventario y RR. HH. con matrices y YTD"
description: Importa inventory.csv y hr_employees.csv, construye una matriz con totales y subtotales, añade medidas condicionales y de RR. HH., y explora la seguridad por roles.
sidebar:
  label: "04. Inventario y RR. HH. (30 min)"
---

| Nivel | Tiempo estimado | Requisitos | Resultado final |
|---|---|---|---|
| Intermedio | 30 min | Decode BI abierto; ambos CSV descargados | Una matriz de inventario con totales y subtotales, medidas de plantilla e ingresos YTD, y una vista previa del filtrado por rol |

**Requisitos previos:** sabes importar CSV y crear medidas (consulta [01. Tu primer informe en 15 minutos](../01-first-project-financial/)).

**Lo que vas a construir:** un proyecto con dos tablas operativas independientes. Usarás una **Matriz** para ver existencias y valor por almacén/SKU con subtotales, medirás empleados y nómina por departamento, contarás altas del año en curso (YTD) y, opcionalmente, crearás un rol de seguridad para restringir filas de RR. HH.

## Conjunto de datos

Descarga ambos archivos (datos sintéticos):

- [`inventory.csv`](/docs/bi/datasets/inventory.csv) (8 filas)
- [`hr_employees.csv`](/docs/bi/datasets/hr_employees.csv) (8 filas)

| Tabla | Columna | Tipo | Ejemplo |
|---|---|---|---|
| `Inventory` | `Warehouse` | Texto | `North` |
| `Inventory` | `SKU` | Texto | `SKU-100` |
| `Inventory` | `OnHand` | Número | `45` |
| `Inventory` | `ReorderPoint` | Número | `20` |
| `Inventory` | `UnitCost` | Número | `12.50` |
| `Employees` | `EmpID` | Texto | `E01` |
| `Employees` | `Department` | Texto | `Engineering` |
| `Employees` | `HireDate` | Fecha | `2021-03-15` |
| `Employees` | `Salary` | Número | `95000` |
| `Employees` | `Active` | Booleano | `true` |

## Pasos

1. [Crear el proyecto e importar ambas tablas](#paso-1)
2. [Crear medidas de inventario](#paso-2)
3. [Construir la matriz de inventario con subtotales](#paso-3)
4. [Crear medidas de RR. HH. y marcar la tabla de fechas](#paso-4)
5. [Construir la matriz de RR. HH. y una tarjeta YTD](#paso-5)
6. [Opcional: restringir filas de RR. HH. con un rol de seguridad](#paso-6)

<a id="paso-1"></a>
### Paso 1: Crear el proyecto e importar ambas tablas

**Objetivo:** cargar inventario y RR. HH. en un mismo proyecto.

1. Elige **Archivo > Nuevo proyecto…** (`⌘N`), nómbralo `Inventory and HR` y pulsa **Crear**.
2. Usa **Inicio > Obtener datos > CSV** para importar `inventory.csv` como tabla `Inventory`.
3. Repite para importar `hr_employees.csv` como tabla `Employees`.

![Vista Modelo con las tablas Inventory y Employees](/docs/bi/images/docs/model-es.webp)

*Figura 1. Ambas tablas son independientes; este tutorial no necesita relación entre ellas.*

**Resultado esperado:** `Inventory` (8 filas) y `Employees` (8 filas) aparecen en **Modelo**.

**Error común / deshacer:** si `Active` se importa como texto, abre la tabla en **Datos** para revisar los valores; vuelve a importar el CSV original si alguna columna se leyó mal. Mantén los nombres exactos (`Inventory`, `Employees`).

<a id="paso-2"></a>
### Paso 2: Crear medidas de inventario

**Objetivo:** medir existencias, valor y riesgo de reposición.

En **Modelo**, crea estas medidas con **Nueva medida**:

```dax
Total On Hand = SUM('Inventory'[OnHand])
```

```dax
Inventory Value = SUMX('Inventory', 'Inventory'[OnHand] * 'Inventory'[UnitCost])
```

```dax
Reorder Lines = SUMX('Inventory', IF('Inventory'[OnHand] < 'Inventory'[ReorderPoint], 1, 0))
```

Usa formato `#,##0` para `Total On Hand` y `Reorder Lines`, y `#,##0.00` para `Inventory Value`.

![Editor de medidas con la fórmula Inventory Value](/docs/bi/images/docs/measure-es.webp)

*Figura 2. `SUMX` evalúa cada fila antes de sumar los resultados.*

**Resultado esperado:** evaluadas sobre todas las filas: `Total On Hand` = 195, `Inventory Value` = 4.467,50 y `Reorder Lines` = 3 (North SKU-200, North SKU-300, West SKU-400).

**Error común / deshacer:** `SUMX` necesita el nombre de la tabla seguido de la expresión por fila; no envuelvas la referencia de fila en `SUM`. Edita la medida desde el menú contextual si aparece un error de validación.

<a id="paso-3"></a>
### Paso 3: Construir la matriz de inventario con subtotales

**Objetivo:** mostrar existencias por almacén y SKU con totales.

1. Cambia a **Informe** y asegúrate de que la página esté despejada. Renombra la página a `Inventory` (clic derecho en la pestaña de página y **Renombrar página…**).
2. Añade un visual **Matriz**.
3. En la configuración de la matriz, añade `Inventory[Warehouse]` y `Inventory[SKU]` a **Filas** y añade las medidas `Total On Hand`, `Inventory Value` y `Reorder Lines` a **Valores**.
4. Pulsa **Colocar visual**.
5. Añade una **Tarjeta** para `Reorder Lines` junto a la matriz.

![Página de informe con una matriz de inventario y filas de subtotales](/docs/bi/images/docs/visuals-es.webp)

*Figura 3. La matriz muestra una fila por SKU, subtotales por almacén y un total general.*

**Resultado esperado:** los totales inferiores muestran 195 unidades, 4.467,50 de valor y 3 líneas de reposición. Cada almacén muestra su subtotal.

**Error común / deshacer:** si la matriz muestra una sola fila por almacén, comprueba que añadiste `Warehouse` y `SKU` como claves de fila en orden. Usa Deshacer (`⌘Z`) para quitar una matriz mal configurada y vuelve a colocarla.

<a id="paso-4"></a>
### Paso 4: Crear medidas de RR. HH. y marcar la tabla de fechas

**Objetivo:** medir plantilla, empleados activos, nómina y altas del año en curso.

1. En **Modelo**, haz clic derecho en `Employees[HireDate]` y elige **Marcar como tabla de fechas**.
2. Crea estas medidas:

```dax
Headcount = COUNTROWS('Employees')
```

```dax
Active Employees = CALCULATE(COUNTROWS('Employees'), 'Employees'[Active] = TRUE())
```

```dax
Payroll = SUM('Employees'[Salary])
```

```dax
Average Salary = AVERAGE('Employees'[Salary])
```

```dax
Hires YTD = TOTALYTD(COUNTROWS('Employees'), 'Employees'[HireDate])
```

Usa `#,##0` para `Headcount` y `Active Employees`, y `#,##0.00` para `Payroll` y `Average Salary`.

**Resultado esperado:** sobre todos los empleados: `Headcount` = 8, `Active Employees` = 7, `Payroll` = 636.000 y `Average Salary` = 79.500. `Hires YTD` = 1 (solo E08 se contrató en 2025, el último año de los datos).

**Error común / deshacer:** si `TOTALYTD` avisa de que necesita una tabla de fechas, vuelve a la primera instrucción y marca `Employees[HireDate]` como tabla de fechas. `CALCULATE` con `TRUE()` requiere que `Active` sea una columna booleana.

<a id="paso-5"></a>
### Paso 5: Construir la matriz de RR. HH. y una tarjeta YTD

**Objetivo:** comparar departamentos en paralelo.

1. Añade una página nueva con **Nueva página** y renómbrala a `People`.
2. Añade una **Matriz** con `Employees[Department]` en **Filas** y `Headcount`, `Active Employees`, `Payroll` y `Average Salary` en **Valores**.
3. Añade una **Tarjeta** con `Hires YTD`.
4. Pulsa una fila de departamento en la matriz para comprobar que la tarjeta y los totales se recalculan para ese departamento.

![Matriz de RR. HH. con totales por departamento y tarjeta de altas YTD](/docs/bi/images/docs/report-es.webp)

*Figura 4. Engineering tiene 3 empleados; Sales y Finance tienen 2 cada uno; Operations tiene 1.*

**Resultado esperado:** las filas muestran Engineering 3, Sales 2, Finance 2 y Operations 1; la nómina total es 636.000.

**Error común / deshacer:** si `Active Employees` es igual a la plantilla total, comprueba que la columna `Active` tiene valores booleanos (`true`/`false`) y que el literal DAX es `TRUE()`.

<a id="paso-6"></a>
### Paso 6: Opcional — restringir filas de RR. HH. con un rol de seguridad

**Objetivo:** previsualizar seguridad a nivel de fila para la tabla de empleados.

1. En la vista **Modelo**, pulsa **Modelado...** para abrir la hoja **Modelado semántico**.
2. Abre la pestaña **Roles de seguridad**. Escribe **Nombre del rol** `SalesOnly`, elige `Employees` como **Tabla RLS** y escribe la **Expresión de filtro RLS** `[Department] = "Sales"`.
3. Pulsa **Guardar rol de seguridad** y elige el rol en **Ver como rol** para previsualizarlo.
4. Abre **Informe** y comprueba la matriz `People`: solo deben quedar filas de Sales.

![Hoja de modelado semántico con un rol de seguridad configurado](/docs/bi/images/docs/governance-es.webp)

*Figura 5. Los roles de seguridad filtran filas en la vista previa; la definición queda dentro del proyecto local.*

**Resultado esperado:** con el rol `SalesOnly` activo, `Headcount` muestra 2 y la matriz solo lista Sales.

**Error común / deshacer:** si la pestaña **Roles de seguridad** no está disponible en tu compilación, omite este paso: la matriz y el DAX funcionan igual. Para quitar la vista previa, elige la opción sin restricciones en **Ver como rol** o elimina el rol.

## Lista de comprobación: lo lograste

- [ ] `Inventory` y `Employees` están importadas con 8 filas cada una.
- [ ] Las medidas de inventario devuelven 195 / 4.467,50 / 3.
- [ ] La matriz de inventario muestra filas por SKU, subtotales por almacén y total general.
- [ ] Las medidas de RR. HH. devuelven 8 / 7 / 636.000 / 79.500 y `Hires YTD` = 1.
- [ ] La página `People` muestra matriz por departamento y tarjeta YTD.
- [ ] La vista previa del rol de seguridad funciona o queda documentada como no disponible en tu compilación.

## Reto opcional

Añade formato condicional al `Inventory Value` de la matriz: en el panel derecho, abre la pestaña **Formato**, busca **Formato condicional**, elige la medida objetivo y una regla de escala de color, y pulsa **Añadir regla**. Después ordena por `Reorder Lines` de mayor a menor para ver primero las líneas en riesgo.

## Siguiente tutorial

[05. Series de tiempo con DAX](../05-time-series-and-dax-queries/): marca una tabla de fechas, usa `TOTALYTD` y `SAMEPERIODLASTYEAR`, y ejecuta consultas DAX en la vista Consulta.
