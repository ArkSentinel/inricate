---
title: Licensing
description: How Decode BI is sold — one-time purchase of USD 19.99 on the Mac App Store and Microsoft Store (coming soon), no subscription, in-app purchases or trial, updates through each store, and the status of the direct channel.
sidebar:
  label: Licensing
  order: 18
---

Decode BI is paid software sold as a **one-time purchase of USD 19.99 on the Mac App Store or Microsoft Store**. You buy it once, use it on your Mac or Windows PC, and keep your projects. There is no subscription, no in-app purchase, no trial and no licence key to enter.

> **Availability:** Decode BI is **coming soon** to the Mac App Store and Microsoft Store. Until each release is published there is no store link and no way to buy or download it. This page describes how purchase and updates will work when each store release is available. Requirements are in [Platforms and Windows Installation](../platforms/).

## At a glance

| Item | Mac App Store | Microsoft Store (coming soon) |
|---|---|---|
| Price | **USD 19.99** (one-time purchase) | **USD 19.99** (one-time purchase) |
| Platform | macOS 14.0 (Sonoma)+ on Apple Silicon (arm64) | Windows 10 version 2004 (build 19041)+ / Windows 11 x64; MSIX package |
| Where to buy | Mac App Store on your Mac (when published) | Microsoft Store on your PC (when published) |
| Payment | Charged by Apple through your Apple Account | Charged by Microsoft through your Microsoft account |
| Subscription | None | None |
| In-app purchases | None | None |
| Free trial | None | None |
| Licence key or activation | None: the app is unlocked by the store purchase | None: the app is unlocked by the Store purchase |
| Receipt and re-downloads | Managed by Apple in your App Store account | Managed by Microsoft in your Microsoft Store library |
| Updates | Delivered through the Mac App Store | Delivered through Microsoft Store |
| Refunds | Handled by Apple according to App Store policy | Handled by Microsoft according to Microsoft Store policy |
| Internet required to use the app | No | No |

## Buying Decode BI

### macOS (Mac App Store)

When Decode BI becomes available on the Mac App Store:

1. Open the **App Store** app on a Mac with macOS 14.0 (Sonoma) or later and Apple Silicon.
2. Search for **Decode BI** and open its product page.
3. Check the price shown: **USD 19.99** (one-time purchase).
4. Click the price button and confirm with your Apple Account. The App Store may ask you to sign in or authenticate with Touch ID or your password.
5. When the download finishes, click **Open**, or launch Decode BI from **Applications** or Launchpad.

### Windows (Microsoft Store)

When Decode BI becomes available on Microsoft Store:

1. Open **Microsoft Store** on a Windows 10 version 2004 (build 19041) or later, or Windows 11 x64 PC.
2. Search for **Decode BI** and open its product page.
3. Check the price shown: **USD 19.99** (one-time purchase).
4. Confirm with your Microsoft account and click **Install** (or **Get**).
5. Open **Decode BI** from **Start**.

Because it is a paid app purchased upfront, there is nothing else to buy inside Decode BI on either platform. You will not see an upgrade screen, a “Restore Purchases” button or a trial banner in the store builds.

## Receipt, downloads and other computers

- Apple sends the receipt and keeps it in your App Store account; Microsoft sends the receipt and keeps it in your Microsoft Store purchase history.
- To install Decode BI on another Mac, sign in to the App Store with the same Apple Account and download it from your purchased apps, subject to Apple's terms and device limits. On another Windows PC, sign in to Microsoft Store with the same Microsoft account and install it from your library, subject to Microsoft's terms.
- If you change your Apple or Microsoft account, the rules of that store for that account apply. Decode BI itself does not manage accounts or receipts.
- If a purchase, download or refund does not behave as expected, resolve it with Apple Support or Microsoft Store support according to the store you bought from; for product questions write to [inricate@gmail.com](mailto:inricate@gmail.com).

## Updates

- Updates are delivered **only through the store you bought the app from** (Mac App Store on macOS, Microsoft Store on Windows). The store builds do not contain their own updater or update checker.
- On macOS, turn on automatic updates in the App Store, or install them from **App Store > Updates**. On Windows, use Microsoft Store's automatic app updates or check **Library** in Microsoft Store.
- Updates do not require a new purchase. Your projects stay on your device and remain compatible across minor versions.
- If you open a project saved by a newer version of Decode BI in an older version, the older version refuses to open it rather than risk data loss; update the app first.

## The direct channel (deferred)

A separate direct download channel is **deferred** on both platforms (Gumroad/DMG on macOS; ZIP or MSIX outside the Store on Windows). It is not available for sale in this version, and there are no direct-download instructions or download links in this manual. If that channel becomes available in the future, its terms will be published separately. The Mac App Store and Microsoft Store are the only planned public purchase channels for Decode BI 1.0.0. Linux is not announced.

## FAQ

**Do I have to pay every year?**
No. It is a one-time purchase of USD 19.99 on either store. There is no subscription.

**Is there a free version or trial?**
No. Decode BI does not offer a trial, a free tier or in-app purchases in the 1.0.0 store releases. You buy the full app once.

**Do I need a licence key?**
No. The store unlocks the app after purchase, and there is no activation key or in-app sign-in.

**Can I use Decode BI offline?**
Yes. Day-to-day use requires no internet connection and no account. Network is used only for sources you configure or if you enable your own AI provider. Microsoft Store needs a connection to buy, install and update the app.

**What happens to my projects if I stop using the app?**
Projects are ordinary folders on your device. You can keep, back up or copy them at any time.

**What if I need a refund?**
Refunds are handled by Apple through the Mac App Store or by Microsoft through Microsoft Store, depending on where you bought the app. Contact the store's support.

**Is there an academic, institutional or team plan?**
No separate plans are sold in the Mac App Store or Microsoft Store releases in this version.

**Will updates cost extra?**
Updates are delivered through the store you bought from according to that store's rules; there is no in-app purchase or renewal.

## Technical note (for developers)

The Mac App Store build has its purchase entitlement managed by the App Store and runs fully unlocked after purchase; it shows no licence or in-app purchase screens. The planned Microsoft Store build is designed to unlock through the Microsoft Store purchase and deliver updates through Microsoft Store, with no trial banner, no offline licence-key screen, no in-app purchase flow and no separate updater; final Store validation is pending Microsoft's approval. Offline licence verification (Ed25519) is reserved for the deferred direct-channel build for internal development and is not distributed in this version. Project files never embed licence locks, so projects created in any build open in Decode BI regardless of how the app was installed.
