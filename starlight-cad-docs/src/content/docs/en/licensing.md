---
title: Licensing & Commercial Model
description: Perpetual USD 29.99 target, offline verification, and third-party license boundaries.
---

## Commercial Principles

CADecode is designed around four non-negotiable commercial rules:

1. **Perpetual License:** Target price of **USD 29.99** one-time purchase, with no recurring subscription.
2. **Offline-First:** Fully functional without internet access or a manufacturer cloud account.
3. **Zero Royalties:** No per-unit royalties or paid proprietary runtime SDKs in V1.
4. **Native Apple Platforms:** Built for macOS 14.0+ (Apple Silicon) and iOS/iPadOS.

## Verification & Clean-Room Boundaries

- **First-Party Code:** Licensed under `LicenseRef-Inricate-Commercial`.
- **Entitlement Verification:** Handled via `Libraries/Licensing` supporting offline `Ed25519` license keys and Apple **StoreKit 2** for Mac App Store / iOS App Store builds.
- **No GPL/LGPL in App Store Builds:** iOS and Mac App Store builds strictly use the native Rust kernel (`kernel-native`) with zero GPL/LGPL dependencies.
