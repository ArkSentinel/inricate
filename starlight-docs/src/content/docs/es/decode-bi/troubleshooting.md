---
title: Solución de problemas
description: Soluciones a problemas frecuentes en Decode BI — instalación desde Mac App Store o Microsoft Store, apertura y guardado de proyectos, permisos y credenciales en macOS y Windows, importación de datos, errores DAX, visuales, exportaciones, preguntas de IA y rendimiento.
sidebar:
  label: Solución de problemas
  order: 16
---

La mayoría de los mensajes de Decode BI explican qué cambiar. Esta página reúne los problemas más frecuentes, con la causa probable y los pasos para resolverlos. Si nada de aquí ayuda, crea un **Paquete de soporte** y escribe a [inricate@gmail.com](mailto:inricate@gmail.com).

Las etiquetas de menú y atajos de abajo usan macOS (`Cmd`, `Option`); en Windows el shell de escritorio usa `Ctrl` (por ejemplo `Ctrl+S`, `Ctrl+R`, `Ctrl+O`) y sus propios menús. Consulta [Plataformas e instalación en Windows](../platforms/).

## Instalación y compra

| Problema | Causa probable | Solución |
|---|---|---|
| No encuentro Decode BI en Mac App Store | La versión de macOS aún no está publicada | Decode BI está próximamente en Mac App Store a USD 19.99. No hay enlace de descarga hasta que se publique |
| No encuentro Decode BI en Microsoft Store | La versión de Windows aún no está publicada | Decode BI está próximamente en Microsoft Store a USD 19.99. No hay ZIP, MSIX ni enlace de descarga público hasta que se publique |
| Mac App Store dice que la app no es compatible | macOS anterior a 14.0 o no Apple Silicon | Usa un Mac con macOS 14.0 (Sonoma) o posterior y Apple Silicon (arm64) |
| Microsoft Store dice que la app no es compatible | Windows anterior a la compilación 19041 o no x64 | Usa Windows 10 versión 2004 (compilación 19041) o posterior, o Windows 11, en x64 |
| Duda sobre la compra o el recibo | El cobro lo gestiona Apple o Microsoft según su tienda | Revisa tu compra en Mac App Store con tu cuenta de Apple o en el historial de Microsoft Store con tu cuenta de Microsoft; Decode BI no tiene compras integradas, suscripción ni prueba |
| No aparecen actualizaciones | Las actualizaciones llegan por la tienda donde compraste | En macOS abre **App Store > Actualizaciones** o deja que App Store actualice automáticamente; en Windows usa las actualizaciones de aplicaciones de Microsoft Store o revisa **Biblioteca** |

## Abrir, guardar y recuperar

| Problema | Causa probable | Solución |
|---|---|---|
| “Decode BI no puede iniciarse” o “no pudo cargar su motor” | La compilación de la app es incompatible o está dañada | Reinstala o actualiza la app desde la tienda donde la compraste (Mac App Store o Microsoft Store). Si persiste, genera un paquete de soporte cuando esté disponible y contacta con soporte |
| “No se pudo cargar el proyecto” | La carpeta se movió, está incompleta o la escribió una versión más nueva | Abre la carpeta correcta con **Archivo > Abrir…**. Si el proyecto usa un formato más nuevo, actualiza la app antes de abrirlo. Restaura una copia si la carpeta está dañada |
| “El proyecto cambió en disco” | Otra app o persona cambió el proyecto después de abrirlo | Elige **Recargar** para leer el estado nuevo, **Guardar una copia** para conservar tu versión, **Comparar** o **Cancelar** |
| El proyecto parece bloqueado o no se abre | Otra ventana ya tiene el proyecto abierto | Cierra la otra ventana o pestaña y abre el proyecto de nuevo |
| Aviso de cambios sin guardar al cerrar | El guardado automático está desactivado o el proyecto aún no tiene carpeta | Pulsa **Guardar y cerrar** (o **Guardar y cerrar (indicar ruta)**) o guarda primero con `Cmd+S` (`Ctrl+S` en Windows) |
| Los datos desaparecieron al reabrir | Un archivo CSV/Excel/SQLite externo se movió o cambió | Abre **Datos > Configuración de fuentes…**, revisa la **Ubicación**, restaura el archivo y elige **Archivo > Actualizar datos** (`Cmd+R` en macOS; `Ctrl+R` en Windows) |
| “No se pudo guardar” | La carpeta de destino es de solo lectura, se eliminó o está llena | Elige otra carpeta con **Archivo > Guardar como…** o libera espacio en disco |

## Permisos y credenciales

| Problema | Causa probable | Solución |
|---|---|---|
| No se puede leer o importar un archivo | La app no tiene acceso a esa ubicación (App Sandbox de macOS o permisos de archivo de Windows) | Elige el archivo desde el panel de apertura de la app (**Elegir…**) o comprueba que tu usuario de Windows puede leer la carpeta. Evita carpetas a las que la app no tenga acceso |
| macOS pide acceso al Llavero o Windows pide el Administrador de credenciales | Está a punto de usarse una contraseña de base de datos o clave API guardada | Permite el acceso; las credenciales se guardan en el Llavero de macOS en macOS o en el Administrador de credenciales de Windows en Windows, nunca en el archivo del proyecto |
| “Falta la credencial” | El origen necesita una contraseña o token guardado | Abre **Datos > Configuración de fuentes…**, selecciona el origen y pulsa **Establecer o reemplazar credencial** |
| Un origen de red no conecta | Sin red, host incorrecto, requisito TLS o configuración | Revisa la cadena de conexión (sin contraseña incrustada), el esquema, el archivo CA TLS y el acceso a la red; las bases remotas requieren TLS |
| La base remota no se puede previsualizar en el Navegador | La vista previa no está disponible para esa base | Pulsa **Cargar** o **Transformar datos** para continuar; revisa la vista previa después de cargar |

## Importar datos

| Problema | Causa probable | Solución |
|---|---|---|
| La columna mezcla tipos incompatibles | La columna de origen tiene números y texto | Corrige el origen o cambia el tipo de la columna en [DataPrep](../etl-editor/) antes de cargar |
| La tabla supera un presupuesto | Más de 512 MiB, 1.000.000 de filas, 1.024 columnas, 8.000.000 de celdas o 1 GiB en la sesión | Filtra o agrupa filas en DataPrep, quita columnas sin uso o divide el modelo. Usa Parquet para archivos grandes |
| La importación de Excel falla o no importa nada | Falta el **Nombre de la hoja** o es incorrecto, o hay fórmulas sin valor en caché | Escribe el nombre exacto de la hoja; abre y guarda el libro en Excel para que existan valores en caché |
| La importación SQLite rechaza una columna BLOB | Las tablas SQLite importadas rechazan columnas BLOB | Excluye la columna BLOB o usa **Datos > Base de datos local…** (consulta directa) |
| Una base SQLite en modo WAL no se abre en solo lectura | El modo WAL necesita una carpeta escribible para el archivo `-shm` | Convierte la base a `journal_mode=delete` o usa una carpeta escribible |
| La importación de carpeta rechaza una ruta | Un enlace simbólico apunta fuera de la carpeta elegida | Sustitúyelo por un archivo real dentro de la carpeta |
| “Ya hay una importación en curso” | Otra importación o actualización sigue en marcha | Espera a que termine o cancélala desde el banner de Actividad |
| Error de nombre de tabla | Nombre de tabla vacío o no válido | Escribe un nombre de tabla no vacío |

## Modelo y medidas

| Problema | Causa probable | Solución |
|---|---|---|
| “La fórmula está vacía.” / “Escribe una fórmula para validarla.” | No se escribió ninguna fórmula DAX | Escribe la fórmula, pulsa **Validar** y luego **Guardar** |
| Tabla o columna desconocida en una medida | El nombre de tabla o columna no coincide con el modelo | Usa los nombres exactos de la barra lateral; encierra entre comillas simples los nombres con espacios, por ejemplo `'Fecha'[Fecha]` |
| “Ya existe una medida llamada ….” | Nombre de medida duplicado sin distinguir mayúsculas ni acentos | Elige un nombre único |
| Se rechaza el cambio de nombre de una medida | Otras medidas referencian el nombre anterior | Renombra primero las medidas dependientes o elige otro nombre |
| “Marca una tabla de fechas para usar inteligencia temporal.” | Las funciones de fecha o las medidas rápidas de inteligencia temporal necesitan una tabla de fechas | Marca una tabla de fechas con una fila por fecha, como se explica en [Modelo semántico y medidas DAX](../semantic-modeling/) |
| Relación rechazada | Misma tabla en ambos lados, un ciclo o columnas ausentes | Elige dos tablas distintas y columnas clave del mismo tipo; elimina la relación que cierra el bucle |
| “No se encontraron nuevas relaciones por nombre de clave.” | Los nombres de columna no coinciden tras Autodetectar | Añade la relación manualmente con **Datos > Añadir relación…** |
| Errores de validación del modelo | Referencias ausentes, tabla aislada, tabla vacía | Abre el banner de validación en la vista **Modelo** y corrige cada hallazgo |
| Un visual no muestra nada o muestra un error | Consulta fallida, filtro que excluye todas las filas o medida en blanco | Revisa los filtros en el panel **Filtros**, limpia la selección con `Escape` y mira el mensaje del visual |

## Visuales, filtros y exportaciones

| Problema | Causa probable | Solución |
|---|---|---|
| No se puede colocar o guardar un visual | Faltan campos obligatorios | Revisa los campos mínimos en [Visualizaciones](../visualizations/) |
| El gráfico de dispersión no acepta los campos | Una dispersión necesita exactamente dos medidas y una categoría | Añade una segunda medida o cambia el tipo de visual |
| El texto del PDF exportado no es seleccionable | El PDF raster incrusta la página como imagen | Usa **Archivo > Exportar página como PDF vectorial…** |
| El PDF vectorial muestra caracteres ausentes | Glifos fuera del conjunto de caracteres admitido | Usa PDF raster o PNG para esos caracteres |
| El texto de PowerPoint no es editable | Cada diapositiva es una imagen de la página | Edita en Decode BI y vuelve a exportar, o usa XLSX para los datos |
| La exportación se rechaza o pide confirmación | El proyecto tiene etiquetas Confidencial o superiores | Confirma **Exportar de todos modos**; la confirmación queda registrada |
| “No hay visuales consultables para exportar.” | La página solo tiene texto, formas o imágenes | Añade un visual con datos o exporta una imagen de la página |
| El segmentador no afecta a un visual | El modo de interacción es **Ninguna** para esa pareja | Vuelve a **Filtro cruzado** o **Resaltado cruzado** en **Editar interacciones** |

## Preguntas y proveedor de IA

| Problema | Causa probable | Solución |
|---|---|---|
| La pregunta no se entiende | El analizador local por reglas solo maneja patrones como “suma de Ventas[Importe] por Productos[Categoría]” | Reformula con nombres de tabla y columna; usa **Vista previa del plan** para revisar los campos |
| La pregunta dice que el campo es ambiguo | Más de una columna coincide con el nombre del campo | Escribe el nombre calificado `Tabla[Columna]` |
| Las preguntas se siguen respondiendo localmente tras activar la IA | La pregunta se entendió localmente o el endpoint está incompleto | Revisa **Endpoint** y **Modelo** en **Ajustes > Proveedor de IA**; solo se envían a tu proveedor las preguntas sin respuesta local |
| El proveedor de IA devuelve un error | URL, modelo o clave incorrectos | Comprueba que el endpoint acepta peticiones chat-completions y que la clave es válida; en macOS la clave se guarda en el Llavero (los detalles de plataforma para Windows se documentarán con la versión de Store) |

## Rendimiento

- Mantén las tablas dentro del presupuesto de memoria (512 MiB por tabla, 1.000.000 de filas, 1 GiB por sesión).
- Prefiere **Parquet** para archivos locales grandes.
- Quita filas y columnas sin uso en [DataPrep](../etl-editor/); desmarca **Cargar al modelo** en las consultas de preparación.
- Ejecuta **Visualización > Analizador de rendimiento** (`Option+Cmd+A`) para inspeccionar los últimos tiempos de consulta.
- Cierra otros proyectos o páginas extra si trabajas en un equipo con memoria limitada.

## Informar de un problema

1. Abre un proyecto y elige **Ayuda > Crear paquete de soporte…**.
2. Elige un destino para el archivo `.zip`. El paquete contiene versiones, la forma redactada del proyecto, las últimas 200 líneas de registro, un resumen y un README que explica su contenido. Nunca incluye valores de celdas, fórmulas DAX, valores de filtros, nombres reales de tablas ni rutas completas.
3. Escribe a [inricate@gmail.com](mailto:inricate@gmail.com) con los pasos para reproducir, lo que esperabas, lo que pasó, tu plataforma y versión del sistema (versión de macOS y modelo de Mac, o versión/compilación de Windows en x64) y el paquete de soporte adjunto si está disponible.

Consulta también [Soporte y preguntas frecuentes](../support/).
