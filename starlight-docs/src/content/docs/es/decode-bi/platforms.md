---
title: Plataformas e instalación en Windows
description: Disponibilidad y requisitos de plataformas de Decode BI — macOS mediante Mac App Store, Windows 10/11 x64 mediante Microsoft Store (próximamente), diferencias entre plataformas, atajos de Windows, credenciales y limitaciones; Linux no está anunciado.
sidebar:
  label: Plataformas y Windows
  order: 19
---

Decode BI es una aplicación de escritorio local-first. Los canales públicos de la versión 1.0.0 son **Mac App Store** para macOS y **Microsoft Store** para Windows. La versión de Windows está **próximamente** y aún no está publicada.

> **Disponibilidad:** Decode BI aún no está publicada en Mac App Store ni Microsoft Store. Precio en ambas tiendas: **USD 19.99**, pago único, sin suscripción, sin compras dentro de la app y sin prueba gratuita. No hay enlace público de descarga, DMG, ZIP ni MSIX hasta que la tienda correspondiente apruebe la publicación. Consulta [Licenciamiento](../licensing/).

## Comparativa de plataformas

| Plataforma | Canal público | Estado | Requisitos | Paquete y actualizaciones | Notas |
|---|---|---|---|---|---|
| macOS | Mac App Store | Próximamente (pendiente de publicación por Apple) | macOS 14.0 (Sonoma) o posterior; Apple Silicon (arm64) | App de Mac App Store; actualizaciones a través de Mac App Store; sin actualizador propio | App principal de macOS con App Sandbox, Llavero de macOS y <code>PrivacyInfo.xcprivacy</code> |
| Windows | Microsoft Store | Próximamente (pendiente de publicación por Microsoft) | Windows 10 versión 2004 (compilación 19041) o posterior, o Windows 11; x64 | Paquete MSIX (app de escritorio Win32, capacidad de plena confianza); actualizaciones a través de Microsoft Store; sin actualizador propio | Shell de escritorio de Windows (Iced); Administrador de credenciales de Windows; configuración local en <code>%APPDATA%\DecodeBI</code> |
| Linux | Ninguno anunciado | No anunciado | No aplica | Ningún paquete publicado ni previsto como canal público de 1.0.0 | No se ofrecen instrucciones de instalación |

La descarga directa está **diferida** en ambas plataformas: no hay DMG/Gumroad público para macOS ni ZIP o MSIX público fuera de Microsoft Store para Windows en 1.0.0.

## Requisitos de Windows (Microsoft Store)

El paquete de Microsoft Store apunta a Windows Desktop con los siguientes valores de manifiesto verificados para la compilación de Windows:

| Elemento | Requisito |
|---|---|
| Sistema operativo | Windows 10 versión 2004 (compilación 19041) o posterior; Windows 11 compatible |
| Arquitectura | x64 |
| Paquete | App de escritorio Win32 MSIX (`DecodeBI.exe`, `Windows.FullTrustApplication`) con la capacidad restringida `runFullTrust` |
| Tienda | App de Microsoft Store; solo se necesita una cuenta de Microsoft para comprar la app |
| Actualizaciones | Entregadas por Microsoft Store; la compilación de tienda no incluye actualizador propio |
| ODBC | No incluido en la compilación de Microsoft Store |
| Datos locales | Los proyectos son carpetas que eliges; la configuración de la app y los proyectos recientes se guardan en `%APPDATA%\DecodeBI` |
| Credenciales | Las contraseñas de bases de datos y los tokens de API se guardan en el Administrador de credenciales de Windows (servicio `com.inricate.decode-bi`), nunca en archivos de proyecto ni registros |

Los requisitos de memoria y disco del paquete de Windows se publicarán con la ficha de Microsoft Store. El motor local compartido aplica los mismos presupuestos documentados de tabla y sesión que en macOS; consulta [Importar datos y conectores](../connectors/).

## Instalar Decode BI en Windows (cuando esté disponible)

Decode BI **aún no está disponible en Microsoft Store**. No hay instalador, ZIP ni MSIX público para Windows, ni enlace de Store o de compra hasta que Microsoft apruebe la publicación. Cuando la app se publique, la instalación seguirá el flujo estándar de Microsoft Store:

1. Abre **Microsoft Store** en un PC con Windows 10 (compilación 19041 o posterior) o Windows 11 x64.
2. Busca **Decode BI** o usa el enlace oficial que aparecerá en el sitio web cuando la app esté publicada.
3. Comprueba el precio: **USD 19.99**, pago único. No hay prueba gratuita, suscripción ni compras dentro de la app.
4. Confirma la compra con tu cuenta de Microsoft y pulsa **Instalar** (u **Obtener**).
5. Abre **Decode BI** desde **Inicio** y crea o abre una carpeta de proyecto local.
6. Mantén las actualizaciones activas mediante Microsoft Store; la compilación de tienda no tiene comprobador de actualizaciones propio.

Si Microsoft Store indica que la app no es compatible, comprueba que el PC ejecuta Windows 10 versión 2004 (compilación 19041) o posterior, o Windows 11, en x64. Si no encuentras Decode BI en Microsoft Store, la publicación sigue pendiente.

## Dónde se guardan los ajustes y credenciales en Windows

- Los archivos de proyecto viven en la carpeta que elijas, con el mismo formato de proyecto que en macOS.
- La configuración de la aplicación y las entradas de proyectos recientes viven en `%APPDATA%\DecodeBI`.
- Las contraseñas de bases de datos y los tokens de API se guardan en el **Administrador de credenciales de Windows** con el nombre de servicio `com.inricate.decode-bi`. Nunca se escriben en `prisma.json`, `transforms.json` ni en registros.
- Un bloqueo de instancia única en `%APPDATA%\DecodeBI` evita que dos instancias de la app abran la misma configuración de usuario; las carpetas de proyecto se siguen abriendo de una ventana a la vez.
- El shell de escritorio hereda el tema claro/oscuro y el color de acento del sistema Windows.

## Atajos de teclado en Windows

El shell de escritorio de Windows usa **Ctrl** (no Command de macOS) e implementa un conjunto de atajos más pequeño que la app de macOS. Los atajos globales verificados en el shell de Windows son:

| Acción | Atajo en Windows |
|---|---|
| Nuevo proyecto | `Ctrl+N` |
| Abrir proyecto | `Ctrl+O` |
| Guardar proyecto | `Ctrl+S` |
| Guardar proyecto como | `Ctrl+Shift+S` |
| Actualizar datos | `Ctrl+R` |
| Deshacer | `Ctrl+Z` |
| Rehacer | `Ctrl+Y` o `Ctrl+Shift+Z` |
| Importar origen en Modelo | `Ctrl+I` |
| Exportar página actual | `Ctrl+E` |
| Cambiar vista (Informe / Datos / Modelo / Consulta / TMDL) | `Ctrl+1` a `Ctrl+5` |
| Paleta de comandos / apertura rápida | `Ctrl+K` / `Ctrl+Shift+O` |
| Eliminar visual seleccionado | `Supr` o `Retroceso` |
| Mostrar guía de atajos | `?` |
| Cerrar el modal activo | `Esc` |

Comportamiento adicional de teclado implementado por el shell de Windows:

- `Tab` mueve el foco entre paneles.
- `Ctrl+Page Up` / `Ctrl+Page Down` recorre las páginas del informe.
- En la cuadrícula de datos, las flechas, `Page Up`, `Page Down`, `Inicio` y `Fin` mueven el cursor.
- Cuando un editor de texto tiene el foco, conserva `Ctrl+Z` y `Ctrl+Shift+Z` para editar texto.

La tabla amplia de atajos de macOS (`Command`, `Option` y muchos atajos de inspector y lienzo de [Atajos de teclado](../shortcuts/)) aplica a la app de macOS y **no** aplica al shell de Windows. Los atajos no listados arriba no están verificados en Windows; usa la barra de menús o la paleta de comandos (`Ctrl+K`).

## Diferencias con macOS

| Área | macOS (Mac App Store) | Windows (Microsoft Store, próximamente) |
|---|---|---|
| Distribución | Mac App Store | Microsoft Store (MSIX) |
| Almacén de credenciales | Llavero de macOS | Administrador de credenciales de Windows |
| Datos locales de la app | Contenedor de App Sandbox y `NSUserDefaults` | `%APPDATA%\DecodeBI` |
| Actualizaciones | Solo Mac App Store | Solo Microsoft Store |
| Sandbox / manifiesto de privacidad | App Sandbox y `PrivacyInfo.xcprivacy` | Paquete de escritorio MSIX de plena confianza; sin manifiesto de privacidad de Apple |
| Modificador de atajos | Atajos `Command` (`Cmd`) y `Option` documentados en [Atajos de teclado](../shortcuts/) | Conjunto de atajos `Ctrl` listado arriba |
| Controladores ODBC | No incluidos en la compilación de tienda | No incluidos en la compilación de Store |
| Compra y recibo | Cuenta de Apple mediante Mac App Store | Cuenta de Microsoft mediante Microsoft Store |

El motor local, el formato de proyecto y el flujo principal de análisis son compartidos entre plataformas. Sin embargo, las capturas de este manual y los nombres detallados de menús y pestañas de la mayoría de páginas describen la app de macOS. La compilación de Windows no se puede comprar ni descargar mientras su publicación en Microsoft Store esté pendiente; las capturas específicas de Windows y las diferencias de interfaz restantes se documentarán cuando se publique la versión de Store.

## Páginas relacionadas

- [Primeros pasos](../getting-started/)
- [Licenciamiento](../licensing/)
- [Atajos de teclado](../shortcuts/)
- [Seguridad y privacidad](../security/)
- [Soporte y preguntas frecuentes](../support/)
