---
title: Soporte y solución de problemas
description: "Soluciones a los problemas habituales de Decode BI en macOS e iPad, cómo hacer copias de seguridad y cómo contactar con soporte."
sidebar:
  label: Soporte
---

## Primeros auxilios

### La app no se abre o macOS muestra un aviso de seguridad

Si macOS bloquea la primera apertura, ve a **Ajustes del Sistema > Privacidad y seguridad** y pulsa **Abrir de todos modos** para la versión instalada desde la tienda o descargada. Si descargaste un archivo, comprueba que tu versión es la más reciente.

### Un visual muestra «Sin datos» o un guion

- Revisa los filtros de página, visual y segmentadores: puede que excluyan todas las filas.
- Comprueba que la medida devuelve un valor para la selección actual; `BLANK` no es lo mismo que cero.
- Verifica que la relación entre tablas está activa en la vista **Modelo**.

### El informe va lento con muchos datos

- Limita los datos con filtros o con pasos de preparación antes de cargar tablas muy grandes.
- Reduce el número de visuales por página o usa un resumen previamente agregado.
- En iPad, cierra otras apps y pestañas si tu modelo es grande.

### No encuentro un archivo o proyecto

Los proyectos se guardan como carpetas `.prisma` en la ubicación que elegiste. En macOS usa **Abrir reciente** o el selector de archivos; en iPad revisa la app **Archivos** o la carpeta **En mi iPad**.

### Un segmentador no responde como espero

Un toque o clic normal selecciona solo ese valor. Para seleccionar varios en macOS mantén **Cmd/Ctrl** mientras haces clic. Vuelve a pulsar el único valor seleccionado para mostrar todos los valores.

## Copias de seguridad y recuperación

- Los proyectos guardan un historial local de cambios y copias internas que permiten recuperar versiones anteriores si la app se cierra inesperadamente.
- Para hacer una copia de seguridad manual, cierra el proyecto y copia su carpeta completa a otro disco o a tu servicio de archivos preferido.
- No edites los archivos internos del proyecto a mano; usa siempre la app.

## Privacidad y datos

Decode BI funciona en local: tus datos no se envían a servidores de Inricate. Lo que necesites compartir (por ejemplo, un informe exportado o un proyecto) se queda en el archivo que tú elijas enviar.

## Contactar con soporte

Incluye siempre que puedas:

1. Versión de Decode BI y sistema operativo (macOS o iPadOS).
2. Qué querías hacer y qué pasó.
3. Una captura de pantalla o un proyecto de ejemplo sin datos sensibles.
4. Pasos para reproducir el problema.

En macOS puedes generar un **Paquete de soporte** desde **Ayuda > Crear paquete de soporte…**, que reúne versión y diagnóstico sin incluir tus datos.

- Página del producto: [inricate.xyz/es/products/decode-bi](https://inricate.xyz/es/products/decode-bi/)
- Guía de soporte: [inricate.xyz/docs/bi/es/decode-bi/support](https://inricate.xyz/docs/bi/es/decode-bi/support/)
- Contacto: [inricate@gmail.com](mailto:inricate@gmail.com)
