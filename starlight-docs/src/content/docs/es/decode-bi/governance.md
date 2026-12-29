---
title: Gobernanza para usuarios
description: Funciones de seguridad y gobernanza disponibles en la app Decode BI para macOS — usuarios y roles locales, roles de seguridad RLS/OLS, etiquetas de sensibilidad DLP, alertas, pronóstico, streaming, auditoría, memoria y particiones.
sidebar:
  label: Gobernanza para usuarios
  order: 13
---

**Datos > Gobernanza Empresarial v2...** abre la ventana de gobernanza. Es un conjunto de herramientas local que se ejecuta en tu Mac y guarda sus metadatos dentro del proyecto; no es un servicio en la nube, ni un proveedor de identidad, ni un servidor multiusuario. Úsala para previsualizar seguridad a nivel de fila, etiquetar contenido sensible, mantener un registro de auditoría local y ejecutar ayudas de análisis locales.

![Ventana Gobernanza Empresarial de Decode BI con la lista de pestañas de Usuarios y Roles, DLP y Sensibilidad, Alertas, Pronóstico y Auditoría](/docs/bi/images/docs/governance-es.webp)

## Qué contiene la ventana de gobernanza

La ventana tiene 11 pestañas en una lista a la izquierda. Algunas etiquetas y textos de ayuda pueden aparecer en inglés o español según tu compilación y el idioma del sistema.

| Pestaña | Qué hace | Conviene saber |
|---|---|---|
| **Memoria y Escala** | Muestra el presupuesto dinámico de RAM (75 % de la RAM física), el estado de spill, el modo de almacenamiento por tabla y las políticas de actualización incremental. Aplica un modo de almacenamiento o guarda los días de actualización incremental. | El presupuesto se adapta al Mac; no hay topes artificiales más allá de los límites técnicos por tabla y sesión |
| **Usuarios y Roles** | Directorio de identidad local: registra un usuario (por ejemplo `nombre@empresa.local`) con su lista de roles directos; los usuarios se guardan en los metadatos del proyecto | Solo metadatos locales; no crea cuentas de macOS ni se conecta a un servidor de directorio |
| **Tenants (política local / preview)** | Registra tenants con roles y tablas permitidos, verifica el acceso para un tenant/rol/tabla y simula RLS para un usuario, tenant y lista de tablas separadas por comas | Solo vista previa de política; guarda metadatos y no aísla el almacenamiento ni ejecuta un servicio |
| **Auditoría** | Lee el registro de auditoría local y poda el registro conservando los últimos N eventos (**Podar auditoría**) | El registro anota acciones de gobernanza como confirmaciones de exportación y cambios de etiquetas |
| **DLP / Sensibilidad** | Etiqueta un recurso de tabla o columna con un nivel de sensibilidad; **Probar Exportación** comprueba si la exportación requeriría confirmación | Las etiquetas también se editan por columna en **Propiedades de columnas**; los objetos **Confidencial** o superiores activan una confirmación de exportación |
| **Alertas** | Define una regla de umbral numérica (**Guardar regla**) con id, métrica (`Tabla[Columna]`), operador (`lt`, `lte`, `gt`, `gte`), umbral y mensaje; indica un valor actual y pulsa **Evaluar alerta** | Una alerta disparada notifica al escritorio; las reglas se evalúan bajo demanda, no con un planificador en segundo plano |
| **Streaming** | Escribe eventos separados por comas y pulsa **Simular lote** para evaluar una ventana deslizante (recuento, suma, media, mín, máx, p95) | Herramienta de simulación para datos locales; no es un servicio de ingesta en streaming |
| **Forecast (ETS)** | Elige una columna numérica (`Tabla[Columna]`) o al menos tres valores separados por comas y calcula un pronóstico Holt ETS con intervalos del 95 %; se listan las anomalías | Ayuda estadística sobre filas cargadas o valores escritos; se necesitan al menos 3 valores |
| **Workspace** | Genera un descriptor local de publicación (expresión cron opcional) | Solo descriptor; no se publica nada en la red |
| **Agregaciones** | Define, consulta y elimina agregaciones materializadas guardadas en los metadatos del proyecto (suma, recuento, promedio, mín, máx por columnas de grupo), y **Evalúa la reescritura de agregación** | Acelera consultas agregadas repetidas en tablas grandes |
| **Particiones** | Construye particiones tipo Hive para una tabla del proyecto por una columna de partición, consulta con poda de particiones y lista el estado de las particiones | Funciona sobre conjuntos Parquet locales guardados en el proyecto |

## Roles de seguridad (RLS y OLS)

Los roles de seguridad se crean en la vista **Modelo**: haz clic en **Modelado...** y abre la pestaña **Roles de seguridad**.

1. Escribe un **Nombre del rol**.
2. Añade un filtro a nivel de fila: elige la **Tabla RLS** y escribe una **Expresión de filtro RLS** simple, por ejemplo `[Categoría] = "Libros"`.
3. Opcionalmente oculta una tabla o columna (**OLS**): indica **Tabla OLS**, **Columna OLS** (vacío para ocultar toda la tabla) y marca **Ocultar tabla/columna (OLS)**.
4. Haz clic en **Guardar rol de seguridad**.
5. Aplica el rol para previsualizarlo con **Ver como rol** (o el selector **Ver como rol**). El rol activo filtra la vista previa del modelo; límpialo con **Ninguno (sin restricción)**.

Lugares relacionados:

- **Tenants (política local / preview)** en la ventana de gobernanza aplica los roles y tablas permitidos de un tenant para previsualizar RLS local.
- **Propiedades de columnas** fija una etiqueta de **Sensibilidad** por columna.
- Las exportaciones de formatos restringidos pueden aplicar la política de seguridad de exportación (tablas/columnas ocultas y filtros de fila) y registrar cada exportación permitida o denegada en el registro de auditoría del proyecto. Consulta [Seguridad y privacidad](../security/).

> La seguridad a nivel de fila aquí es una vista previa local y una política en tiempo de exportación en tu Mac. No convierte el proyecto en un servidor con usuarios autenticados; cualquiera que tenga los archivos del proyecto y la app puede abrirlos salvo que el proyecto esté sellado con contraseña (consulta [Seguridad y privacidad](../security/)).

## Etiquetas de sensibilidad y confirmación de exportación

Los niveles de sensibilidad usados en la app son **Sin etiqueta**, **Público**, **Interno**, **Confidencial** y **Altamente confidencial**. Cuando un proyecto contiene objetos etiquetados como **Confidencial** o superior, la exportación pide confirmación en el diálogo **Exportación sensible**. Confirmar registra la acción en la auditoría; los archivos exportados quedan fuera del control de la app.

## Registro de auditoría

La pestaña **Auditoría** muestra los eventos registrados con un recuento. Usa **Podar auditoría** con **Conservar últimos eventos:** para quedarte solo con las entradas más recientes. Las confirmaciones de exportación sensible, los cambios de etiqueta y las operaciones de metadatos de gobernanza se registran localmente en el proyecto.

## Límites y notas honestas

- Todas las funciones de gobernanza son **locales** y se guardan en la carpeta del proyecto. Ninguna ofrece autenticación de red ni concurrencia multiusuario.
- Las alertas se evalúan al pulsar **Evaluar alerta**; no son trabajos programados en segundo plano.
- **Forecast (ETS)** necesita al menos 3 valores numéricos y funciona sobre una columna numérica o una serie escrita.
- Etiquetar un recurso es metadato; no cifra los datos por sí solo. Usa **Archivo > Seguridad y firmas del documento…** para sellar un proyecto.

## Mensajes frecuentes

| Mensaje | Causa | Qué hacer |
|---|---|---|
| “Guarda primero el proyecto para que se puedan persistir sus metadatos.” | Gobernanza abierta en un proyecto sin guardar | Guarda el proyecto (`Cmd+S`) y repite |
| “Escribe el id, la métrica, el umbral y el mensaje de la alerta.” | Campos de la regla de alerta incompletos | Rellena id, métrica, umbral y mensaje |
| “Escribe un umbral finito válido.” | El umbral no es un número | Escribe un umbral numérico |
| “Se necesitan al menos 3 valores para el pronóstico.” | Muy pocos valores para ETS | Escribe al menos 3 valores o elige una columna numérica con datos |
| “No se encontraron tablas ni vistas” / “Sin columna numérica” | La tabla elegida no tiene datos numéricos | Elige otra columna o carga datos |
| “La columna seleccionada tiene valores no numéricos.” | La columna de métrica contiene texto | Elige una columna numérica |
| “Ya existe una tabla o un parámetro llamado ….” | Nombre de parámetro duplicado | Elige otro nombre |

## Siguientes pasos

- [Seguridad y privacidad](../security/)
- [Modelo semántico y medidas DAX](../semantic-modeling/)
- [Ajustes](../settings/)
- [Solución de problemas](../troubleshooting/)
