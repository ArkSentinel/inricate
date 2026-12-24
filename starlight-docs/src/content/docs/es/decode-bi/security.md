---
title: Seguridad y privacidad
description: "Cómo protege Decode BI tus datos: funcionamiento local, cifrado de proyectos, credenciales y exportaciones restringidas."
sidebar:
  label: Seguridad
---

Decode BI está diseñado para trabajar **sin nube**: tus datos, modelos e informes se quedan en tu dispositivo salvo que tú decidas exportarlos o compartirlos.

## Principios

- **Sin cuentas ni telemetría:** no necesitas iniciar sesión y la app no envía tus datos a Inricate.
- **Proyectos locales:** cada proyecto es una carpeta en tu equipo; puedes copiarla, moverla o hacer copias de seguridad.
- **Sin conexión obligatoria:** la importación, el cálculo, el renderizado y la exportación funcionan sin Internet. Solo los conectores remotos que tú actives usan la red.

## Protección de proyectos

- Puedes proteger un proyecto con contraseña mediante cifrado local fuerte; al abrirlo se pide la contraseña.
- Los proyectos protegidos se pueden exportar y compartir como un archivo cifrado, pero sin la contraseña no se pueden leer.
- Las copias de seguridad y el historial local ayudan a recuperar el trabajo si la app se cierra inesperadamente.

## Credenciales

Las contraseñas de bases de datos y tokens de conexión se guardan en el llavero del sistema, nunca en texto plano dentro del proyecto. Puedes revocarlas cuando quieras.

## Roles y exportaciones restringidas

- **Seguridad a nivel de fila (RLS):** define roles con filtros de tabla para que cada usuario vea solo sus datos.
- **Seguridad a nivel de objeto (OLS):** oculta tablas o columnas a determinados roles.
- **Exportación restringida:** si un rol tiene restricciones, la app puede impedir o limitar exportaciones de datos sensibles y registrar la operación en un archivo de auditoría local.

## Buenas prácticas

- Usa contraseñas robustas y guarda una copia segura; Inricate no puede recuperar una contraseña olvidada.
- No compartas proyectos sin revisar antes los datos y las credenciales que contienen.
- Exporta solo la página o los datos necesarios.
- Mantén una copia de seguridad de tus proyectos importantes.
