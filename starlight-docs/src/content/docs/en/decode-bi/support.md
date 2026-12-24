---
title: Support and troubleshooting
description: "Solutions to common Decode BI issues on macOS and iPad, backup guidance, and how to contact support."
sidebar:
  label: Support
---

## First aid

### The app will not open or macOS shows a security warning

If macOS blocks the first launch, go to **System Settings > Privacy & Security** and choose **Open Anyway** for the installed or downloaded build. If you downloaded a file, make sure you are using the latest version.

### A visual shows “No data” or a dash

- Check the report, visual, and slicer filters: they may exclude every row.
- Check that the measure returns a value for the current selection; `BLANK` is not the same as zero.
- Verify that the relationship between the tables is active in **Model** view.

### Reports feel slow with large data

- Limit data with filters or preparation steps before loading very large tables.
- Reduce the number of visuals per page or use a pre-aggregated summary.
- On iPad, close other apps and tabs if your model is large.

### I cannot find a file or project

Projects are saved as `.prisma` folders in the location you chose. On macOS use **Recent** or the file picker; on iPad check the **Files** app or **On My iPad**.

### A slicer does not behave as expected

A normal tap or click selects only that value. To select multiple values on macOS, hold **Cmd/Ctrl** while clicking. Tap the only selected value again to show all values.

## Backup and recovery

- Projects keep a local history of changes and internal backups that can recover earlier versions if the app quits unexpectedly.
- For a manual backup, close the project and copy its whole folder to another drive or your preferred file service.
- Do not edit internal project files by hand; always use the app.

## Privacy and data

Decode BI runs locally: your data is not sent to Inricate servers. Anything you share (for example an exported report or project file) stays in the file you choose to send.

## Contacting support

Please include whenever possible:

1. Decode BI version and operating system (macOS or iPadOS).
2. What you were trying to do and what happened.
3. A screenshot or a sample project without sensitive data.
4. Steps to reproduce the issue.

On macOS you can generate a **Support bundle** from **Help > Create Support Bundle…**; it collects version and diagnostics without your data.

- Product page: [inricate.xyz/products/decode-bi](https://inricate.xyz/products/decode-bi/)
- Support guide: [inricate.xyz/docs/bi/en/decode-bi/support](https://inricate.xyz/docs/bi/en/decode-bi/support/)
- Contact: [inricate@gmail.com](mailto:inricate@gmail.com)
