---
title: Ajustes
description: Configura Decode BI — Ajustes de macOS (disposición, apariencia, idioma y formatos, autoguardado, flujo de importación, scripts, privacidad, proveedor opcional de IA) y preferencias y almacenamiento del shell de Windows.
sidebar:
  label: Ajustes
  order: 11
---

Abre **Ajustes…** desde el menú **Decode BI** (`Cmd+,`) en macOS. Los ajustes se guardan en local en este dispositivo y no forman parte del proyecto. La ventana de macOS tiene cuatro pestañas: **General**, **Datos y guardado**, **Privacidad** y **Proveedor de IA para preguntas (BYOK)**. Usa **Restablecer valores** para devolver todas las opciones a su valor inicial.

> **Diferencias en Windows:** Esta página y sus capturas describen la app de macOS. En Windows (Microsoft Store, próximamente), el shell de escritorio tiene sus propias **Preferencias** para tema, escala de interfaz y límite de RAM, que se abren desde el área Archivo/backstage o la paleta de comandos (`Ctrl+K`). La configuración local vive en `%APPDATA%\DecodeBI` y las credenciales de origen usan el Administrador de credenciales de Windows en lugar del Llavero de macOS. Las pestañas y etiquetas restantes de macOS pueden variar en Windows hasta que se documente la versión de Store; consulta [Plataformas e instalación en Windows](../platforms/).

![Ventana Ajustes de Decode BI con la pestaña General y la disposición del espacio de trabajo, apariencia y configuración regional](/docs/bi/images/docs/settings-es.webp)

## Referencia de ajustes

| Ajuste | Pestaña | Opciones | Valor predeterminado | Efecto |
|---|---|---|---|---|
| **Disposición del espacio de trabajo** | General | **Estándar**, **Compacto** | **Estándar** | Estándar mantiene ambos paneles a tamaño completo; Compacto estrecha la barra lateral y el inspector para ventanas pequeñas |
| **Apariencia** | General | **Seguir el sistema**, **Claro**, **Oscuro** | **Seguir el sistema** | Cambia solo el entorno de la ventana; el informe conserva su propio tema |
| **Idioma** | General | **Sistema**, **Inglés (Estados Unidos)**, **Inglés (Reino Unido)**, **Español (España)** | **Sistema** | Formato de números y fechas en celdas y etiquetas; **Sistema** sigue el idioma y la región de este Mac. El idioma de la interfaz sigue el idioma de macOS (inglés o español) |
| **Guardar automáticamente** | Datos y guardado | Activado / Desactivado | **Activado** | Guarda un proyecto con cambios tras el periodo de silencio. Desactívalo para que cada edición quede sin guardar hasta que pulses `Cmd+S` |
| **Periodo de silencio** | Datos y guardado | **2 s**, **5 s**, **10 s**, **30 s** | **2 s** | Cuánto esperar tras tu última edición antes de guardar automáticamente |
| **Flujo de importación predeterminado** | Datos y guardado | **Guiado (estilo Power BI)**, **Rápido (ventana única)** | **Guiado (estilo Power BI)** | Guiado abre Obtener datos, la vista previa del Navegador y Transformar datos antes de cargar; Rápido mantiene la hoja única de importación |
| **Ejecutar pasos de script Python/R en DataPrep** | Datos y guardado | Activado / Desactivado | **Desactivado** | Permite pasos de script en Preparación de datos; mientras está desactivado, los pasos de script siguen deshabilitados y las vistas previas muestran el rechazo. Cada ejecución pide confirmación |
| **Privacidad** | Privacidad | **Ninguno**, **Público**, **Organizativo**, **Privado** | **Ninguno** | Nivel de privacidad aplicado a un origen recién importado que no declara nivel. Los orígenes que no se pueden combinar con los demás siguen rechazándose |
| **Usar mi proveedor de IA para preguntas sin respuesta local** | Proveedor de IA | Activado / Desactivado | **Desactivado** | Desactivado: las preguntas se responden localmente y nada sale de este Mac. Activado: las preguntas sin respuesta se envían a tu endpoint (ver abajo) |
| **Endpoint** | Proveedor de IA | URL | vacío | URL base de un endpoint HTTP o HTTPS compatible con chat-completions (por ejemplo un servidor local) |
| **Modelo** | Proveedor de IA | Texto | vacío | Nombre del modelo que debe usar tu endpoint; déjalo vacío para el valor predeterminado del proveedor |
| **Clave API** | Proveedor de IA | Texto seguro | vacío | Se guarda en tu Llavero de macOS, nunca en el archivo de ajustes. Solo escritura: el campo nunca se vuelve a leer |

## General

- **Disposición del espacio de trabajo** cambia el ancho de la barra lateral y de los paneles derechos; los preajustes también están en **Visualización > Disposición del espacio de trabajo**. Elige **Compacto** si trabajas en una pantalla pequeña.
- **Apariencia** afecta solo al marco y los controles de la ventana. Los colores del informe se controlan con el tema del informe en **Visualización > Tema del informe**. **Visualización > Densidad de interfaz** ajusta el espaciado de la interfaz. En Windows el shell de escritorio hereda el tema claro/oscuro y el color de acento del sistema por defecto.
- **Idioma** cambia cómo aparecen los números y las fechas en celdas y etiquetas (separadores de miles y decimales, orden de fecha). No cambia el idioma de los menús; para ver la interfaz en español, fija el idioma de la app en Ajustes del Sistema de macOS (o usa un sistema en español).

## Datos y guardado

- **Recuperación automática** — el guardado automático está activado por defecto con un periodo de silencio de 2 segundos. Solo guarda un proyecto que ya tiene carpeta en disco y cambios sin guardar. Si lo desactivas, al cerrar un proyecto con cambios pendientes se pregunta si quieres guardarlos o descartarlos.
- **Flujo de importación** — elige **Guiado** para el flujo paso a paso galería → conexión → Navegador, o **Rápido** para la hoja única de importación. Ambos usan el mismo motor de importación.
- **Preparación de datos** — los pasos de script Python y R están desactivados salvo que los actives aquí. Cuando están activados, cada paso de script sigue pidiendo confirmación antes de ejecutarse.

## Privacidad

El desplegable **Privacidad** fija el nivel de privacidad predeterminado de los orígenes nuevos importados sin nivel. Los niveles de privacidad ayudan a evitar combinaciones no deseadas de orígenes: si dos orígenes no se pueden combinar según su privacidad, la importación se rechaza en lugar de fusionarlos en silencio. Puedes cambiar el nivel de un origen más tarde en **Datos > Configuración de fuentes…**.

## Proveedor de IA

El **Proveedor de IA para preguntas (BYOK)** es opcional y está **desactivado por defecto**.

- Mientras está desactivado, **Preguntar** y el campo de pregunta se responden localmente con el analizador por reglas; no se hace ninguna llamada de red.
- Cuando lo activas y rellenas **Endpoint**, **Modelo** y opcionalmente **Clave API**, solo se envían a tu endpoint el texto de la pregunta (sin los literales entrecomillados) y los nombres de campo del esquema — nunca valores de filas.
- Se admiten endpoints `http` y `https`, por ejemplo un servidor de modelos local.
- La clave API se guarda en el Llavero de macOS; en los ajustes solo se almacena una referencia opaca.

Consulta [Seguridad y privacidad](../security/) para saber qué se guarda y dónde.

## Restablecer valores

Haz clic en **Restablecer valores** en la parte inferior de la ventana Ajustes para devolver la disposición, la apariencia y todas las opciones de las pestañas a los valores de la tabla anterior. La nota del pie recuerda que estos ajustes se guardan en este Mac y no forman parte del proyecto.

## Otros ajustes en otros lugares

| Dónde | Ajuste |
|---|---|
| **Visualización > Tema del informe** | Tema de color del informe, importar o exportar un archivo de tema |
| **Visualización > Densidad de interfaz** | Espaciado **Compacta**, **Estándar** o **Cómoda** |
| **Visualización > Disposición del espacio de trabajo** | Los mismos preajustes que **Disposición del espacio de trabajo** en Ajustes |
| **Archivo > Configuración de fuentes…** | Credenciales, nivel de privacidad y exportación de conexión por origen |
| **Reporte > Actualizar automáticamente…** | Intervalo de actualización automática por página |
| **Ayuda > Atajos de teclado…** (`Shift+Cmd+?`) | Referencia de atajos con búsqueda y perfiles **Nativo (macOS)** y **Familiar** |
| **Visualización > Paleta de comandos…** (`Cmd+K`) | Cambiar tema Claro/Oscuro, abrir Gobernanza, Preferencias y otros comandos |

## Siguientes pasos

- [Seguridad y privacidad](../security/)
- [Proyectos y archivos](../projects/)
- [Atajos de teclado](../shortcuts/)
- [Gobernanza para usuarios](../governance/)
- [Plataformas e instalación en Windows](../platforms/)
