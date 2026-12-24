---
title: Security and privacy
description: "How Decode BI protects your data: local operation, project encryption, credentials, and restricted exports."
sidebar:
  label: Security
---

Decode BI is designed to work **without a cloud**: your data, models, and reports stay on your device unless you choose to export or share them.

## Principles

- **No accounts or telemetry:** you do not need to sign in and the app does not send your data to Inricate.
- **Local projects:** each project is a folder on your device; you can copy, move, or back it up.
- **No forced connection:** import, calculation, rendering, and export work offline. Only remote connectors you enable use the network.

## Project protection

- You can password-protect a project with strong local encryption; opening it asks for the password.
- Protected projects can be exported and shared as an encrypted file, but cannot be read without the password.
- Local backups and history help recover work if the app closes unexpectedly.

## Credentials

Database passwords and connection tokens are stored in the system keychain, never in plain text inside the project. You can revoke them at any time.

## Roles and restricted exports

- **Row-level security (RLS):** define roles with table filters so each user sees only their data.
- **Object-level security (OLS):** hide tables or columns from specific roles.
- **Restricted export:** if a role has restrictions, the app can block or limit exports of sensitive data and record the operation in a local audit log.

## Good practices

- Use strong passwords and keep a safe copy; Inricate cannot recover a forgotten password.
- Before sharing a project, review the data and credentials it contains.
- Export only the page or data you need.
- Keep a backup of important projects.
