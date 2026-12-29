---
title: Licensing
description: How Decode BI is sold — one-time purchase on the Mac App Store at USD 19.99, no subscription, in-app purchases or trial, updates through the App Store, and the status of the direct channel.
sidebar:
  label: Licensing
  order: 18
---

Decode BI is paid software sold as a **one-time purchase on the Mac App Store for USD 19.99**. You buy it once, use it on your Mac, and keep your projects. There is no subscription, no in-app purchase, no trial and no licence key to enter.

> **Availability:** Decode BI is **coming soon** to the Mac App Store. Until it is published there is no store link and no way to buy or download it. This page describes how purchase and updates will work when it is available.

## At a glance

| Item | Mac App Store |
|---|---|
| Price | **USD 19.99** (one-time purchase) |
| Where to buy | Mac App Store on your Mac (when published) |
| Payment | Charged by Apple through your Apple Account |
| Subscription | None |
| In-app purchases | None |
| Free trial | None |
| Licence key or activation | None: the app is unlocked when you buy it from the App Store |
| Receipt and re-downloads | Managed by Apple in your App Store account |
| Updates | Delivered through the App Store |
| Refunds | Handled by Apple according to App Store policy |
| Internet required to use the app | No |

## Buying Decode BI

When Decode BI becomes available:

1. Open the **App Store** app on a Mac with macOS 14.0 (Sonoma) or later.
2. Search for **Decode BI** and open its product page.
3. Check the price shown: **USD 19.99** (one-time purchase).
4. Click the price button and confirm with your Apple Account. The App Store may ask you to sign in or authenticate with Touch ID or your password.
5. When the download finishes, click **Open**, or launch Decode BI from **Applications** or Launchpad.

Because it is a paid app purchased upfront, there is nothing else to buy inside Decode BI. You will not see an upgrade screen, a “Restore Purchases” button or a trial banner.

## Receipt, downloads and other Macs

- Apple sends the receipt and keeps it in your App Store account.
- To install Decode BI on another Mac, sign in to the App Store with the same Apple Account and download it from your purchased apps, subject to Apple's terms and device limits.
- If you change your Apple Account or use Family Sharing, the App Store rules for that account apply. Decode BI itself does not manage accounts or receipts.
- If a purchase, download or refund does not behave as expected, resolve it with Apple Support or the App Store; for product questions write to [inricate@gmail.com](mailto:inricate@gmail.com).

## Updates

- Updates are delivered **only through the Mac App Store**. The Mac App Store build does not contain its own updater or update checker.
- Turn on automatic updates in the App Store, or install them from **App Store > Updates**.
- Updates do not require a new purchase. Your projects stay on your Mac and remain compatible across minor versions.
- If you open a project saved by a newer version of Decode BI in an older version, the older version refuses to open it rather than risk data loss; update the app first.

## The direct channel (deferred)

A separate direct download channel is **deferred**. It is not available for sale in this version, and there are no direct-download instructions or download links in this manual. If that channel becomes available in the future, its terms will be published separately. The Mac App Store version is the only channel described here.

## FAQ

**Do I have to pay every year?**
No. It is a one-time purchase of USD 19.99. There is no subscription.

**Is there a free version or trial?**
No. Decode BI does not offer a trial, a free tier or in-app purchases. You buy the full app once.

**Do I need a licence key?**
No. The App Store unlocks the app after purchase, and there is no activation key or in-app sign-in.

**Can I use Decode BI offline?**
Yes. Day-to-day use requires no internet connection and no account. Network is used only for sources you configure or if you enable your own AI provider.

**What happens to my projects if I stop using the app?**
Projects are ordinary folders on your Mac. You can keep, back up or copy them at any time.

**What if I need a refund?**
Refunds are handled by Apple through the App Store. Contact Apple Support.

**Is there an academic, institutional or team plan?**
No separate plans are sold in the Mac App Store version in this release.

**Will updates cost extra?**
Updates are delivered through the Mac App Store according to Apple's rules; there is no in-app purchase or renewal.

## Technical note (for developers)

The Mac App Store build has its purchase entitlement managed by the App Store and runs fully unlocked after purchase; the standard build does not show licence or in-app purchase screens there. A separate direct-channel build with offline licence verification exists for internal development and is not distributed in this version. Project files never embed licence locks, so projects created in any build open in Decode BI regardless of how the app was installed.
