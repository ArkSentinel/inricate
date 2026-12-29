---
title: Settings
description: Configure Decode BI — macOS Settings (layout, appearance, language and number formats, autosave, import flow, script steps, privacy defaults, optional AI provider) and Windows shell Preferences and storage differences.
sidebar:
  label: Settings
  order: 11
---

Open **Settings…** from the **Decode BI** menu (`Cmd+,`) on macOS. Settings are stored locally on this device and are not part of the project. The macOS window has four tabs: **General**, **Data & Save**, **Privacy** and **AI**. Use **Reset to Defaults** to restore every option to its initial value.

> **Windows differences:** This page and its screenshots describe the macOS app. On Windows (Microsoft Store, coming soon), the desktop shell has its own **Preferences** for theme, UI scale and RAM cap, opened from the File/backstage area or the command palette (`Ctrl+K`). Local configuration lives under `%APPDATA%\DecodeBI`, and source credentials use Windows Credential Manager instead of the macOS Keychain. The remaining macOS tabs and labels below may differ on Windows until the Store release is documented; see [Platforms and Windows Installation](../platforms/).

![Settings window of Decode BI showing the General tab with workspace layout, appearance and regional settings](/docs/bi/images/docs/settings-en.webp)

## Settings reference

| Setting | Tab | Options | Default | Effect |
|---|---|---|---|---|
| **Workspace Layout** | General | **Standard**, **Compact** | **Standard** | Standard keeps both side panes at full size; Compact narrows the sidebar and inspector for small windows |
| **Appearance** | General | **Follow System**, **Light**, **Dark** | **Follow System** | Changes the window chrome only; the report keeps its own theme |
| **Language** | General | **System**, **English (United States)**, **English (United Kingdom)**, **Spanish (Spain)** | **System** | Number and date formatting for cells and labels; **System** follows this Mac's language and region. The interface language follows the macOS language (English or Spanish) |
| **Save automatically** | Data & Save | On / Off | **On** | Writes a project with changes after the quiet period. Turn it off to keep every edit unsaved until you press `Cmd+S` |
| **Quiet period** | Data & Save | **2 s**, **5 s**, **10 s**, **30 s** | **2 s** | How long to wait after your last edit before autosaving |
| **Default import flow** | Data & Save | **Guided (Power BI style)**, **Quick (single window)** | **Guided (Power BI style)** | Guided opens Get data, the Navigator preview and Transform Data before loading; Quick keeps the single import sheet |
| **Run Python/R script steps in DataPrep** | Data & Save | On / Off | **Off** | Allows script steps in Data Preparation; while off, script steps stay disabled and previews show the refusal. Each run asks for confirmation |
| **Privacy** | Privacy | **None**, **Public**, **Organizational**, **Private** | **None** | Privacy level stamped on a newly imported source that declares no level. Sources that cannot combine with the others are still refused |
| **Use my AI provider for unanswered questions** | AI | On / Off | **Off** | Off: questions are answered locally and nothing leaves this Mac. On: unanswered questions are sent to your endpoint (see below) |
| **Endpoint** | AI | URL | empty | Base URL of an HTTP or HTTPS chat-completions endpoint (for example a local server) |
| **Model** | AI | Text | empty | Model name your endpoint should use; leave empty for the provider default |
| **API key** | AI | Secure text | empty | Stored in your macOS Keychain, never in the settings file. Write-only: the field is never read back |

## General

- **Workspace Layout** changes how wide the sidebar and right panes are; the layout presets are also available from **View > Workspace Layout**. Choose **Compact** when working on a small display.
- **Appearance** toggles only the window frame and controls. Report colours are controlled by the report theme in **View > Report Theme**. **View > UI Density** adjusts the spacing of the interface. On Windows the desktop shell inherits the system light/dark theme and accent colour by default.
- **Language** changes how numbers and dates appear in cells and labels (grouping and decimal separators, date order). It does not change the language of menus; to see the interface in Spanish, set the app language in macOS System Settings (or use a system in Spanish).

## Data & Save

- **Auto Recovery** — autosave is on by default with a 2-second quiet period. Autosave only writes a project that already has a folder on disk and has unsaved changes. If you turn it off, closing a project with pending changes asks whether to save or discard.
- **Import Workflow** — pick **Guided** for the step-by-step gallery → connection → Navigator flow, or **Quick** for the single import sheet. Both use the same import engine.
- **Data Preparation** — Python and R script steps are disabled unless you enable them here. When enabled, each script step still asks for confirmation before it runs.

## Privacy

The **Privacy** dropdown sets the default privacy level for new sources imported without one. Privacy levels help prevent unintended combinations of sources: if two sources cannot be combined under their privacy settings, the import is refused rather than silently merging them. You can change a source's level later in **Data > Data Source Settings…**.

## AI

The **AI Question Provider (BYOK)** is optional and **off by default**.

- While off, **Ask a Question** and the question field are answered locally by the rule-based parser; no network call is made.
- When you turn it on and fill **Endpoint**, **Model** and optionally **API key**, only the question text (with quoted literals removed) and the schema's field names are sent to your endpoint — never row values.
- Both `http` and `https` endpoints are supported, for example a local model server.
- The API key is saved in the macOS Keychain; only an opaque reference is stored in settings.

See [Security and Privacy](../security/) for what is stored where.

## Reset to defaults

Click **Reset to Defaults** at the bottom of the Settings window to return layout, appearance and every option on all tabs to the values in the table above. The footer note reminds you that these settings are stored on this Mac and are not part of the project.

## Related settings elsewhere

| Where | Setting |
|---|---|
| **View > Report Theme** | Report colour theme, import or export a theme file |
| **View > UI Density** | **Compact**, **Standard** or **Comfortable** spacing |
| **View > Workspace Layout** | Same presets as **Workspace Layout** in Settings |
| **File > Data Source Settings…** | Credentials, privacy level, connection export per source |
| **Report > Auto Refresh…** | Per-page automatic refresh interval |
| **Help > Keyboard Shortcuts…** (`Shift+Cmd+?`) | Searchable shortcut reference with **Native (macOS)** and **Familiar (Power BI)** profiles |
| **View > Command Palette…** (`Cmd+K`) | Switch Light/Dark theme, open Governance, Preferences and other commands |

## Next steps

- [Security and Privacy](../security/)
- [Projects and Files](../projects/)
- [Keyboard Shortcuts](../shortcuts/)
- [Governance for Users](../governance/)
- [Platforms and Windows Installation](../platforms/)
