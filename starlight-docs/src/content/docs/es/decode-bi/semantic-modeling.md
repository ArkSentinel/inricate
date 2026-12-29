---
title: Modelo semántico y medidas DAX
description: Construye el modelo semántico en Decode BI — tablas, columnas, relaciones muchos a uno, tablas de fechas, jerarquías, parámetros de campo, parámetros what-if, medidas DAX, validación y categorías de funciones.
sidebar:
  label: Modelo semántico y medidas DAX
  order: 6
---

El modelo semántico es lo que consultan los informes. Contiene tus tablas y columnas, las relaciones entre ellas, una tabla de fechas marcada para inteligencia temporal y las medidas DAX que escribes. Trabaja en él en la vista **Modelo** (`Cmd+3`) y en la barra lateral.

## Tablas y columnas

- La vista **Modelo** tiene dos modos: **Diagrama** y **Lista**. **Auto-organizar** ordena el diagrama.
- Haz clic en una tabla o en una línea de relación para ver sus **Propiedades** en el panel bajo el diagrama: resumen de la tabla, **Almacenamiento y actualización** (Import (en memoria), DirectQuery o Dual, se aplica con **Aplicar almacenamiento**) y **Eliminar tabla**.
- Para editar una columna, abre **Propiedades de columnas** (desde el menú contextual de la columna o la paleta de comandos): **Resumen** (agregación), **Categoría de datos**, **Ordenar por**, **Visibilidad** (**Oculta en listas de campos**) y **Sensibilidad** (Sin etiqueta, Público, Interno, Confidencial, Altamente confidencial). Haz clic en **Aplicar propiedades**.
- La vista **Datos** (`Cmd+2`) muestra las filas cargadas; en el panel **Datos** puedes buscar campos, revisar definiciones de campos y fijar la **Sensibilidad** de una columna.

![Vista Modelo de Decode BI con tablas, líneas de relación y panel Propiedades](/docs/bi/images/docs/model-es.webp)

## Relaciones

Las relaciones filtran una tabla de hechos (lado de muchos, `*`) desde una tabla de dimensión (lado de uno, `1`). Decode BI admite relaciones **varios a uno (`*:1`)**.

### Añadir una relación

1. Abre la vista **Modelo** (`Cmd+3`) y haz clic en **+ Añadir relación…** en el diagrama, o elige **Datos > Añadir relación…** (`Shift+Cmd+R`).
2. Elige la **Tabla de muchos** y la **Columna de muchos** (por ejemplo `Ventas[producto_id]`).
3. Elige la **Tabla de uno** y la **Columna de uno** (por ejemplo `Productos[id]`).
4. Haz clic en **Añadir**. La línea de relación aparece en el diagrama.

Para ahorrar tiempo, haz clic en **Autodetectar**: Decode BI analiza los nombres de columna y añade las relaciones que encuentra por nombre de clave, y después indica cuántas creó o que no encontró ninguna.

### Reglas y propiedades

| Regla | Comportamiento |
|---|---|
| Cardinalidad | Solo `*:1` (varios a uno). Uno a uno y varios a varios no se ofrecen en esta versión |
| Autorrelaciones | Rechazadas: las dos tablas deben ser distintas |
| Ciclos | Rechazados: una relación que cierra un bucle se rechaza |
| Varias rutas entre dos tablas | Permitidas (por ejemplo fecha de pedido, fecha de envío); solo una relación por par de tablas está activa a la vez |
| Activar o desactivar | Selecciona la relación y usa **Activar** / **Desactivar** en **Propiedades**; activar una relación paralela desactiva la hermana |
| Dirección del filtro cruzado | **Única (1 → *)** o **Ambas (bidireccional)** con **Cambiar dirección** |
| Editar o eliminar | **Editar relación…**, **Eliminar relación** (Deshacer la restaura) |

Eliminar una relación nunca borra tablas, columnas ni medidas.

## Marcar una tabla de fechas

Las funciones de inteligencia temporal y las medidas rápidas (acumulado del mes, trimestre, año, mismo periodo del año anterior) necesitan una **tabla de fechas**.

1. Importa o crea una tabla con una fila por fecha y una columna de fecha (sin huecos ni duplicados).
2. En la barra lateral, haz clic derecho en la columna de fecha y elige **Marcar como tabla de fechas**.
3. Las medidas rápidas y las funciones DAX de fecha ya pueden usar esa columna de fecha, por ejemplo `'Fecha'[Fecha]`.

Si eliges una plantilla de inteligencia temporal sin una tabla de fechas marcada, la hoja de medida muestra **Marca una tabla de fechas para usar inteligencia temporal.**

## Jerarquías, parámetros de campo y parámetros what-if

Estos objetos del modelo se crean desde la barra de herramientas de la vista **Modelo**:

| Objeto | Cómo crearlo | Qué hace |
|---|---|---|
| **Jerarquía** | Haz clic en **+ Jerarquía**, elige una tabla y escribe dos o más niveles de columna separados por comas (por ejemplo `País, Región, Ciudad`) | Define una jerarquía de profundización del modelo que usan los visuales para bajar y subir nivel |
| **Parámetro de campo** | Haz clic en **+ Parámetro de campo**, indica un **Nombre**, una **Tabla por defecto**, **Columnas** separadas por comas (`Tabla.Columna` para otra tabla) o **Medidas**, y pulsa **Aplicar cambios** | Permite que un visual cambie de campo de forma dinámica; gestiona los existentes con **Parámetros de campo…** |
| **Parámetro what-if** | En la cinta haz clic en **Parámetro** (o **Nuevo parámetro…**), define **Nombre**, **Mínimo**, **Máximo**, **Predeterminado** e **Incremento**, y pulsa **Crear** | Crea una tabla nueva con la serie numérica y una medida asociada; añade un segmentador sobre ese campo para controlar los cálculos. Hasta 10.000 valores |
| **Hoja de modelado** | Haz clic en **Modelado...** en la vista Modelo | Abre pestañas para **Grupos de cálculo**, **Perspectivas**, **Columnas y tablas calculadas** y **Roles de seguridad** (consulta [Gobernanza para usuarios](../governance/)) |

## Crear y editar medidas

Las medidas son fórmulas DAX que se evalúan en el contexto de filtro del visual, la página o los filtros activos.

### Crear una medida

1. En la barra lateral, haz clic derecho en **Medidas** y elige **Nueva medida…**, o haz clic en **Nueva medida** en la cinta. Se abre la hoja **Nueva medida**.
2. Completa la medida:
   - **Nombre** — debe ser único en el modelo (los nombres se comparan sin distinguir mayúsculas ni acentos).
   - **Fórmula** — la expresión DAX, por ejemplo `SUM(Ventas[Importe])`.
   - **Descripción** — texto opcional que explica qué responde la medida.
   - **Formato** — formato de presentación opcional, por ejemplo `#,##0.00`; la **Expresión de formato dinámica** también es opcional.
   - **Carpeta** — carpeta de presentación opcional.
   - **Tabla base** — agrupa la medida en las listas de campos; **Ocultar en las listas de campos** la oculta del panel de campos pero la mantiene en los visuales que ya la usan.
3. Opcional: elige una plantilla de **Medida rápida** en la hoja para generar una fórmula inicial editable. Plantillas disponibles: **Suma de una columna**, **Promedio de una columna**, **Mínimo de una columna**, **Máximo de una columna**, **Mediana de una columna**, **Desviación estándar (muestra)**, **Recuento de filas**, **Recuento distinto**, **Cociente**, **Porcentaje del total general**, **Acumulado del mes**, **Acumulado del trimestre**, **Acumulado del año**, **Mismo periodo del año anterior**, **Promedio ponderado**, **Promedio móvil de 30 días**, **Clasificación por medida**, **Valoración con estrellas**.
4. Haz clic en **Validar** para comprobar la fórmula contra el modelo abierto. Una fórmula válida muestra **La fórmula es válida.**
5. Haz clic en **Guardar**. Para cambiar o eliminar una medida más tarde, haz clic derecho sobre ella en **Medidas** y elige **Editar…** o **Eliminar**.

Si una medida renombrada se usa en la fórmula de otra medida, Decode BI rechaza el cambio de nombre e indica de qué medidas depende.

![Hoja Nueva medida de Decode BI con nombre, plantilla de medida rápida, editor de fórmula y botón Validar](/docs/bi/images/docs/measure-es.webp)

### Medidas de ejemplo

```dax
Ventas totales = SUM(Ventas[Importe])

Margen bruto = SUM(Ventas[Importe]) - SUM(Ventas[Costo])

Margen % = DIVIDE([Margen bruto], [Ventas totales], BLANK())

Ventas en línea = CALCULATE([Ventas totales], Ventas[Canal] = "En línea")

Ventas acumuladas año = TOTALYTD([Ventas totales], 'Fecha'[Fecha])

Ventas año anterior = CALCULATE([Ventas totales], SAMEPERIODLASTYEAR('Fecha'[Fecha]))
```

| Función | Qué hace aquí |
|---|---|
| `SUM` | Suma los valores de una columna numérica en el contexto de filtro actual |
| `DIVIDE` | Divide de forma segura; el tercer argumento (`BLANK()`) se devuelve cuando el denominador es cero o está en blanco |
| `CALCULATE` | Evalúa una medida bajo filtros modificados, por ejemplo solo el canal `En línea` |
| `TOTALYTD` | Acumula una medida desde el inicio del año hasta la fecha actual en la tabla de fechas marcada |
| `SAMEPERIODLASTYEAR` | Desplaza el contexto de fechas al mismo periodo del año anterior |

## Validación del modelo

La vista **Modelo** muestra un banner de validación: **Modelo válido**, o un resumen con errores y advertencias. Selecciona el banner para ver cada hallazgo con su gravedad y su destino.

| Hallazgo | Significado | Qué hacer |
|---|---|---|
| Modelo vacío | El proyecto no tiene tablas | Importa datos |
| Tabla sin columnas | Una tabla declarada tiene cero columnas | Vuelve a importar o elimina la tabla |
| Tabla aislada | Hay más de una tabla y una no participa en ninguna relación | Añade una relación si debe estar relacionada |
| Referencia a tabla desconocida | Una fórmula de medida referencia una tabla que no está en el modelo | Corrige o elimina la referencia |
| Referencia a columna desconocida | Una fórmula referencia una columna que no existe | Corrige la fórmula o renombra la columna |
| Un visual referencia una medida ausente | Un visual usa una medida que se eliminó | Actualiza el visual o restaura la medida |
| Medida sin uso | Ningún visual usa una medida | Consérvala como medida del modelo o elimínala |

## Categorías de funciones DAX

La lista completa de funciones, con sintaxis y ejemplos, está en la [referencia de funciones DAX](../../ravel/functions/). Esta tabla reúne las categorías que más usarás.

| Categoría | Ejemplos | Uso típico |
|---|---|---|
| Agregación | `SUM`, `AVERAGE`, `COUNT`, `COUNTROWS`, `DISTINCTCOUNT`, `MIN`, `MAX` | Resumir una columna |
| Filtro y contexto | [`CALCULATE`](../../ravel/functions/calculate/), `CALCULATETABLE`, `FILTER`, `ALL`, [`ALLSELECTED`](../../ravel/functions/allselected/), `REMOVEFILTERS`, `KEEPFILTERS` | Cambiar o restringir el contexto de filtro |
| Matemáticas y división | [`DIVIDE`](../../ravel/functions/divide/), `ROUND`, `ABS`, `MOD`, `POWER` | Cocientes, redondeo y división segura |
| Lógicas | `IF`, `SWITCH`, `AND`, `OR`, `NOT`, `COALESCE`, `IFERROR` | Resultados condicionales y manejo de vacíos |
| Texto | `CONCATENATE`, `LEFT`, `RIGHT`, `MID`, `LEN`, `LOWER`, `UPPER`, `TRIM`, `FORMAT`, `SUBSTITUTE` | Construir etiquetas y limpiar texto |
| Fecha y hora | `TODAY`, `NOW`, `DATE`, `YEAR`, `MONTH`, `DAY`, [`TOTALYTD`](../../ravel/functions/totalytd/), `TOTALMTD`, `TOTALQTD`, [`SAMEPERIODLASTYEAR`](../../ravel/functions/sameperiodlastyear/), `DATEADD`, `DATESINPERIOD` | Cálculos de calendario e inteligencia temporal |
| Relación | [`RELATED`](../../ravel/functions/related/), `RELATEDTABLE`, `USERELATIONSHIP`, `CROSSFILTER` | Leer valores a través de relaciones |
| Estadísticas | `MEDIAN`, `STDEV.S`, `PERCENTILE.INC`, `RANKX`, `TOPN` | Distribuciones y clasificaciones |
| Tablas | `SUMMARIZE`, `SUMMARIZECOLUMNS`, `ADDCOLUMNS`, `SELECTCOLUMNS`, `VALUES`, `DISTINCT` | Construir tablas e iterar |
| Información | `ISBLANK`, `ISFILTERED`, `HASONEVALUE`, `SELECTEDVALUE`, `ISNUMBER` | Inspeccionar contexto y valores |

> La cobertura de funciones está documentada para el motor incluido; revisa la página de referencia de una función antes de confiar en funciones avanzadas o recién añadidas.

## Otras vistas: Consultas y Definición del modelo

- **Consultas** (`Cmd+4`, barra lateral **Consulta**): vista de consultas DAX de solo lectura. Escribe una consulta como `EVALUATE INFO.TABLES()` o `EVALUATE ROW("Total", [Ventas totales])` y haz clic en **Ejecutar**. Los resultados muestran filas, columnas y tiempo transcurrido. La misma vista está disponible como **Visualización > Preguntar…** (**Preguntar**) para preguntas por reglas en lenguaje natural: escribe una pregunta, haz clic en **Vista previa del plan** y después en **Ejecutar**.
- **Definición del modelo** (`Cmd+5`, barra lateral **TMDL**): vista de solo lectura del modelo como texto TMDL, con **Actualizar**, **Copiar** y **Guardar TMDL…**. Editar el modelo desde esta vista no está admitido; usa la vista Modelo, la hoja de modelado o la hoja de medida.

## Mensajes frecuentes

| Mensaje | Causa | Qué hacer |
|---|---|---|
| “Ya existe una medida llamada ….” | Nombre de medida duplicado (sin distinguir mayúsculas ni acentos) | Elige otro nombre |
| “La fórmula está vacía.” | Se pulsó Guardar o Validar sin fórmula | Escribe una expresión DAX |
| “Escribe una fórmula para validarla.” | Se pulsó Validar antes de escribir | Escribe la fórmula |
| “Añade una medida primero.” | Un visual o una plantilla necesita una medida | Crea una medida |
| “Marca una tabla de fechas para usar inteligencia temporal.” | Medida rápida de inteligencia temporal sin tabla de fechas | Marca una tabla de fechas |
| “Elige dos tablas distintas.” | Relación con la misma tabla en ambos lados | Elige dos tablas diferentes |
| “Elige una columna en ambos lados.” | Relación a la que le falta una columna | Selecciona la columna de muchos y la de uno |
| “No se encontraron nuevas relaciones por nombre de clave.” | Autodetectar no encontró claves coincidentes | Añade la relación manualmente |
| “Elige al menos dos columnas distintas.” | Jerarquía con menos de dos niveles distintos | Escribe dos o más niveles de columna |

## Siguientes pasos

- [Visualizaciones](../visualizations/)
- [Filtros e interacciones](../filtering-interactions/)
- [Gobernanza para usuarios](../governance/)
- [Referencia de funciones DAX](../../ravel/functions/)
- [Tutoriales](../../tutorials/)
