---
title: Versiones e historial
description: Deshacer y rehacer, instantáneas con nombre, diferencias semánticas, ramas locales, restauración no destructiva, compactación y recuperación ante fallos en Decode BI.
sidebar:
  label: Versiones e historial
  order: 14
---

Decode BI guarda varias capas de historial para que puedas experimentar sin miedo: deshacer y rehacer al instante, instantáneas con nombre dentro del proyecto, comparación entre instantáneas, ramas locales y recuperación automática de guardados interrumpidos.

## Deshacer y rehacer

- Pulsa `Cmd+Z` para deshacer y `Shift+Cmd+Z` para rehacer. Deshacer está disponible en el menú **Edición** y como botones **Deshacer** / **Rehacer** en la ventana de Preparación de datos.
- Cada edición es un paso del historial: añadir una medida, mover un visual, cambiar un filtro, aplicar un paso de DataPrep, editar una relación.
- Si un comando falla la validación, no se añade nada al historial y el estado anterior queda intacto.
- El historial se guarda con el proyecto, así que cerrar y reabrir un proyecto no pierde tus pasos recientes de deshacer. Hacer una edición nueva después de deshacer limpia la pila de rehacer.
- El historial conserva un número limitado de pasos por dirección (hasta 64 marcos de deshacer y 64 de rehacer); los pasos muy antiguos se recortan.

## Instantáneas con nombre

Para puntos de control que quieras conservar y comparar, usa **Archivo > Historial de versiones y ramas…**.

1. Abre el proyecto y elige **Archivo > Historial de versiones y ramas…**.
2. Escribe un **Mensaje del snapshot** que describa el estado, por ejemplo `Modelo de ventas base`.
3. Haz clic en **Crear snapshot**. Se guarda una revisión nueva (`rev-0001`, `rev-0002`, …) en la carpeta `history/` del proyecto.
4. Selecciona una instantánea en **Instantáneas (N):** para ver sus detalles. La rama actual se muestra como **Rama: nombre**.

Las instantáneas son incrementales: los datos en caché de una tabla se guardan una sola vez y se reutilizan en instantáneas posteriores que no los cambiaron, así que ocupan poco espacio en disco.

## Comparar instantáneas

1. En la ventana de versiones, elige una instantánea en **Desde** y otra en **Hasta**.
2. Haz clic en **Diff semántico**.
3. La diferencia lista tablas añadidas, eliminadas y modificadas (columnas), medidas (cambios de fórmula y formato), relaciones y páginas (visuales añadidos o eliminados). La comparación ignora el orden, así que mover elementos sin cambiarlos no aparece como diferencia.

## Restaurar una instantánea

1. Selecciona la instantánea que quieres restaurar.
2. Haz clic en **Restaurar selección**.

Restaurar es no destructivo: Decode BI verifica la instantánea y sus datos guardados, la escribe como estado actual del proyecto y añade una **nueva** revisión marcada como restaurada desde la seleccionada. Las instantáneas antiguas y nuevas permanecen en la lista, y puedes deshacer o volver a restaurar si hace falta.

## Ramas

Usa ramas para experimentos que no deben alterar tu línea principal:

| Acción | Qué hace |
|---|---|
| **Crear rama** | Escribe un **Nombre de nueva rama** y crea una rama que apunta a la instantánea seleccionada o al extremo actual |
| **Cambiar** | Guarda un punto de control en la rama actual y después carga en el proyecto el extremo de la rama seleccionada |
| **Fusionar** | Compara la rama actual con la seleccionada; avanza si una está por delante, o informa de conflictos si ambas cambiaron las mismas medidas o tablas |

`main` empieza como rama inicial. Cambiar de rama nunca pierde trabajo porque la rama de salida se guarda primero.

## Compactar historial

Con el tiempo las instantáneas conservan copias antiguas de archivos de datos. Haz clic en **Compactar (últimos 5)** para conservar las cinco instantáneas más recientes más el extremo de cada rama y eliminar los datos ya no referenciados. La lista de versiones se mantiene; solo se borran los datos guardados sin referencia.

## Recuperación ante fallos y bloqueo del proyecto

No necesitas hacer nada para activar la recuperación:

- **Guardados transaccionales:** cada guardado escribe en un área de preparación, rota copias de seguridad y confirma con un único renombrado atómico. Un fallo o corte de luz deja el estado completo anterior o el nuevo, nunca una mezcla.
- **Reversión automática:** si un guardado se interrumpió, la siguiente apertura restaura los archivos consistentes anteriores y limpia las carpetas temporales.
- **Copias rotativas:** se conservan las tres copias válidas más recientes del documento principal; si el documento principal no se puede leer, se usa la copia válida más reciente.
- **Bloqueo del proyecto:** solo una ventana de Decode BI puede editar una carpeta de proyecto a la vez. El bloqueo se libera automáticamente si la app se cierra o falla. Si un proyecto parece bloqueado, cierra la otra ventana o pestaña e inténtalo de nuevo.
- **Versiones más nuevas del proyecto:** abrir un proyecto guardado por una versión más nueva de Decode BI se rechaza; actualiza la app para abrirlo.

## Nota técnica (para desarrolladores)

Las instantáneas usan almacenamiento direccionado por contenido en `history/objects/`, con un índice de revisiones en `history/revisions.json` y ramas en `history/branches.json`; un diario de deshacer por pila se guarda en `journal/undo_history.json` con comprobación SHA-256. Los guardados siguen una secuencia de preparación → rotación de copias (3 copias) → instantánea de reversión → renombrado atómico del manifiesto. La exportación determinista y amigable para Git a PBIP/TMDL está disponible en las herramientas de interoperabilidad; consulta [Interoperabilidad y formatos](../interoperability/).

## Siguientes pasos

- [Proyectos y archivos](../projects/)
- [Seguridad y privacidad](../security/)
- [Interoperabilidad y formatos](../interoperability/)
- [Solución de problemas](../troubleshooting/)
