---
title: Platforms and Windows Installation
description: Decode BI platform availability and requirements — macOS via the Mac App Store, Windows 10/11 x64 via Microsoft Store (coming soon), platform differences, Windows shortcuts, credentials and limitations; Linux is not announced.
sidebar:
  label: Platforms & Windows
  order: 19
---

Decode BI is a local-first desktop application. The 1.0.0 public release channels are the **Mac App Store** for macOS and **Microsoft Store** for Windows. The Windows release is **coming soon** and is not published yet.

> **Availability:** Decode BI is not published on the Mac App Store or Microsoft Store yet. Price on both stores: **USD 19.99**, one-time purchase, with no subscription, no in-app purchases and no trial. There is no public download link, DMG, ZIP or MSIX until the corresponding store approves the release. See [Licensing](../licensing/).

## Platform comparison

| Platform | Public channel | Status | Requirements | Package and updates | Notes |
|---|---|---|---|---|---|
| macOS | Mac App Store | Coming soon (pending Apple release) | macOS 14.0 (Sonoma) or later; Apple Silicon (arm64) | Mac App Store app; updates delivered through the Mac App Store; no separate updater | Primary macOS app with App Sandbox, macOS Keychain and <code>PrivacyInfo.xcprivacy</code> |
| Windows | Microsoft Store | Coming soon (pending Microsoft release) | Windows 10 version 2004 (build 19041) or later, or Windows 11; x64 | MSIX package (Win32 desktop app, full-trust capability); updates delivered through Microsoft Store; no separate updater | Windows desktop shell (Iced); Windows Credential Manager; local configuration under <code>%APPDATA%\DecodeBI</code> |
| Linux | None announced | Not announced | Not applicable | No package published or planned as a public 1.0.0 channel | No install instructions are provided |

Direct downloads are **deferred** on both platforms: there is no public macOS DMG/Gumroad build and no public Windows ZIP or MSIX outside Microsoft Store in 1.0.0.

## Windows requirements (Microsoft Store)

The Microsoft Store package targets Windows Desktop with the following manifest values verified for the Windows build:

| Item | Requirement |
|---|---|
| Operating system | Windows 10 version 2004 (build 19041) or later; Windows 11 supported |
| Architecture | x64 |
| Package | MSIX Win32 desktop app (`DecodeBI.exe`, `Windows.FullTrustApplication`) with the restricted capability `runFullTrust` |
| Store | Microsoft Store app; a Microsoft account is needed only to buy the app |
| Updates | Delivered by Microsoft Store; the Store build includes no separate updater |
| ODBC | Not included in the Microsoft Store build |
| Local data | Projects are folders you choose; app configuration and recent projects are stored under `%APPDATA%\DecodeBI` |
| Credentials | Database passwords and API tokens are stored in Windows Credential Manager (service `com.inricate.decode-bi`), never in project files or logs |

Memory and disk requirements for the Windows package will be published with the Microsoft Store listing. The shared local engine applies the same documented table and session budgets as on macOS; see [Import Data and Connectors](../connectors/).

## Install Decode BI on Windows (when available)

Decode BI is **not available on Microsoft Store yet**. There is no public Windows installer, ZIP or MSIX, and no Store link or purchase link until Microsoft approves the release. When the app is published, installation will follow the standard Microsoft Store flow:

1. Open **Microsoft Store** on a Windows 10 (build 19041 or later) or Windows 11 x64 PC.
2. Search for **Decode BI** or use the official link that will appear on the website once the app is live.
3. Check the price: **USD 19.99**, one-time purchase. There is no trial, subscription or in-app purchase.
4. Confirm the purchase with your Microsoft account and click **Install** (or **Get**).
5. Open **Decode BI** from **Start** and create or open a local project folder.
6. Keep updates on through Microsoft Store; the Store build has no separate update checker.

If Microsoft Store says the app is not compatible, confirm that the PC runs Windows 10 version 2004 (build 19041) or later, or Windows 11, on x64. If you cannot find Decode BI in Microsoft Store, the release is still pending.

## Where settings and credentials live on Windows

- Project files live in the folder you choose, using the same project format as on macOS.
- Application configuration and recent project entries live under `%APPDATA%\DecodeBI`.
- Database passwords and API tokens are stored in **Windows Credential Manager** under the service name `com.inricate.decode-bi`. They are never written into `prisma.json`, `transforms.json` or logs.
- A single-instance lock under `%APPDATA%\DecodeBI` prevents two app instances from opening the same user configuration; project folders are still opened one window at a time.
- Windows system light/dark theme and accent colour are inherited by the desktop shell.

## Keyboard shortcuts on Windows

The Windows desktop shell uses **Ctrl** (not macOS Command) and implements a smaller shortcut set than the macOS app. The verified global shortcuts in the Windows shell are:

| Action | Windows shortcut |
|---|---|
| New project | `Ctrl+N` |
| Open project | `Ctrl+O` |
| Save project | `Ctrl+S` |
| Save project as | `Ctrl+Shift+S` |
| Refresh data | `Ctrl+R` |
| Undo | `Ctrl+Z` |
| Redo | `Ctrl+Y` or `Ctrl+Shift+Z` |
| Import source in Model | `Ctrl+I` |
| Export current page | `Ctrl+E` |
| Switch view (Report / Data / Model / Query / TMDL) | `Ctrl+1` to `Ctrl+5` |
| Command palette / quick open | `Ctrl+K` / `Ctrl+Shift+O` |
| Delete selected visual | `Delete` or `Backspace` |
| Show shortcut guide | `?` |
| Close active modal | `Esc` |

Additional keyboard behavior implemented by the Windows shell:

- `Tab` moves focus between panes.
- `Ctrl+Page Up` / `Ctrl+Page Down` steps through report pages.
- In the data grid, arrow keys, `Page Up`, `Page Down`, `Home` and `End` move the cursor.
- When a text editor has focus, it keeps `Ctrl+Z` and `Ctrl+Shift+Z` for text editing.

The larger macOS shortcut table (`Command`, `Option` and many inspector/canvas chords listed in [Keyboard Shortcuts](../shortcuts/)) applies to the macOS app and **does not** apply to the Windows shell. Shortcuts not listed above are not verified on Windows; use the menu bar or the command palette (`Ctrl+K`).

## Differences from macOS

| Area | macOS (Mac App Store) | Windows (Microsoft Store, coming soon) |
|---|---|---|
| Distribution | Mac App Store | Microsoft Store (MSIX) |
| Credential storage | macOS Keychain | Windows Credential Manager |
| Local app data | App Sandbox container and `NSUserDefaults` | `%APPDATA%\DecodeBI` |
| Updates | Mac App Store only | Microsoft Store only |
| Sandbox / privacy manifest | App Sandbox and `PrivacyInfo.xcprivacy` | MSIX full-trust desktop package; no Apple privacy manifest |
| Shortcut modifier | `Command` (`Cmd`) and `Option` shortcuts documented in [Keyboard Shortcuts](../shortcuts/) | `Ctrl` shortcut set listed above |
| ODBC drivers | Not included in the store build | Not included in the Store build |
| Purchase and receipt | Apple Account through the Mac App Store | Microsoft account through Microsoft Store |

The local engine, project format and core analysis workflow are shared across platforms. However, this manual's screenshots and the detailed menu/tab names on most pages describe the macOS app. The Windows build cannot be purchased or downloaded while its Microsoft Store release is pending; Windows-specific screenshots and any remaining UI differences will be documented when the Store release is published.

## Related pages

- [Getting Started](../getting-started/)
- [Licensing](../licensing/)
- [Keyboard Shortcuts](../shortcuts/)
- [Security and Privacy](../security/)
- [Support and FAQ](../support/)
