---
title: Licenciamiento y Modelo Comercial
description: Objetivo perpetuo de 29,99 USD, verificación sin conexión y límites de licencias de terceros.
---

## Principios comerciales

CADecode se diseña bajo cuatro reglas comerciales estrictas:

1. **Licencia perpetua:** Precio objetivo de **29,99 USD** en pago único, sin suscripciones recurrentes.
2. **Sin conexión:** Completamente funcional sin acceso a internet ni cuenta en la nube del fabricante.
3. **Cero regalías:** Sin regalías por unidad ni SDKs propietarios de pago en V1.
4. **Plataformas Apple nativas:** Construido para macOS 14.0+ (Apple Silicon) e iOS/iPadOS.

## Verificación y límites clean-room

- **Código propio:** Licenciado bajo `LicenseRef-Inricate-Commercial`.
- **Verificación de licencias:** Gestionada por `Libraries/Licensing` con claves offline `Ed25519` y **StoreKit 2** de Apple para compilaciones de Mac App Store e iOS App Store.
- **Cero GPL/LGPL en App Store:** Las compilaciones de iOS y Mac App Store utilizan estrictamente el núcleo nativo Rust (`kernel-native`) sin dependencias GPL/LGPL.
