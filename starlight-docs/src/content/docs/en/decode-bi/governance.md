---
title: Governance for Users
description: Security and governance features available in the Decode BI macOS app — local users and roles, RLS/OLS security roles, DLP sensitivity labels, alerts, forecast, streaming, audit log, memory and partitions.
sidebar:
  label: Governance for Users
  order: 13
---

**Data > Enterprise Governance v2...** opens the governance window. It is a local toolkit that runs on your Mac and stores its metadata inside the project; it is not a cloud service, an identity provider or a multi-tenant server. Use it to preview row-level security, label sensitive content, keep a local audit trail and run local analysis helpers.

![Enterprise Governance window of Decode BI showing the tab list for Users and Roles, DLP and Sensitivity, Alerts, Forecast and Audit](/docs/bi/images/docs/governance-en.webp)

## What is inside the governance window

The window has 11 tabs in a list on the left. Some tab labels and helper text may appear in English or Spanish depending on your build and system language.

| Tab | What it does | Good to know |
|---|---|---|
| **Memory & Scale** | Shows the dynamic RAM budget (75% of physical RAM), spill status, storage mode per table and incremental refresh policies. Apply a storage mode or save incremental refresh days. | The budget adapts to the Mac; there are no artificial caps beyond the technical table/session limits |
| **Users & Roles** | Local identity directory: register a user (for example `name@company.local`) with a direct role list; users are saved in the project metadata | Local metadata only; it does not create macOS accounts or connect to a directory server |
| **Tenants (local policy / preview)** | Register tenants with allowed roles and tables, verify access for a tenant/role/table, and simulate RLS for a user, tenant and CSV list of tables | Policy preview only; it stores metadata and does not isolate storage or run a service |
| **Audit** | Read the local audit log, prune it keeping the last N events (**Prune audit**) | The log records governance actions such as export confirmations and label changes |
| **DLP / Sensitivity** | Label a table or column resource with a sensitivity level; **Test Export** checks whether export would require confirmation | Labels are also editable per column in **Column properties**; objects at **Confidential** or higher trigger an export confirmation |
| **Alerts** | Define a numeric threshold rule (**Save rule**) with an id, metric (`Table[Column]`), operator (`lt`, `lte`, `gt`, `gte`), threshold and message; provide a current value and click **Evaluate alert** | A triggered alert notifies the desktop; rules are evaluated on demand, not by a background scheduler |
| **Streaming** | Enter comma-separated events and **Simulate batch** to evaluate a sliding window (count, sum, mean, min, max, p95) | Simulation tool for local data; it is not a streaming ingestion service |
| **Forecast (ETS)** | Pick a numeric column (`Table[Column]`) or at least three comma-separated values and calculate a Holt ETS forecast with 95% intervals; anomalies are listed | Statistical helper over loaded rows or entered values; at least 3 values are required |
| **Workspace** | Generate a local workspace publish descriptor (optional cron expression) | Descriptor only; no network publishing is performed |
| **Aggregations** | Define, query and remove materialized aggregations persisted in the project metadata (sum, count, average, min, max by group columns), and **Evaluate aggregation rewrite** | Speeds up repeated aggregate queries on large tables |
| **Partitions** | Build Hive-style partitions for a project table by a partition column, query with partition pruning, and list partition status | Works on local Parquet datasets stored in the project |

## Security roles (RLS and OLS)

Security roles are authored in the **Model** view: click **Modeling…** and open the **Security Roles** tab.

1. Enter a **Role name**.
2. Add a row-level filter: choose the **RLS table** and type a simple **RLS filter expr**, for example `[Category] = "Books"`.
3. Optionally hide a table or column (**OLS**): enter the **OLS table**, **OLS column** (leave empty to hide the whole table) and tick **Hide table/column (OLS)**.
4. Click **Save Security Role**.
5. Apply the role to preview it with **View as Role** (or the **View as role** selector). The active role filters the model preview; clear it with **None (Unrestricted)**.

Related places:

- **Tenants (local policy / preview)** in the governance window applies a tenant's allowed roles and tables to preview local RLS.
- **Column properties** sets a **Sensitivity** label per column.
- Exports of restricted formats can apply the export security policy (hidden tables/columns and row filters) and record each allowed or denied export in the project audit log. See [Security and Privacy](../security/).

> Row-level security here is a local preview and export-time policy on your Mac. It does not turn the project into a server with authenticated users; anyone with the project files and the app can open them unless the project is sealed with a password (see [Security and Privacy](../security/)).

## Sensitivity labels and export confirmation

Sensitivity levels used across the app are **Unlabeled**, **Public**, **Internal**, **Confidential** and **Highly confidential**. When a project contains objects labelled **Confidential** or higher, exporting asks for confirmation in the **Sensitive export** dialog. Confirming records the action in the audit log; exported files are outside the control of the app.

## Audit log

The **Audit** tab shows recorded events with a count. Use **Prune audit** with **Keep last events:** to keep only the most recent entries. Sensitive export confirmations, label changes and governance metadata operations are recorded locally in the project.

## Limits and honest notes

- All governance features are **local** and stored in the project folder. None of them provides network authentication or multi-user concurrency.
- Alerts are evaluated when you click **Evaluate alert**; they are not scheduled background jobs.
- **Forecast (ETS)** needs at least 3 numeric values and works on a numeric column or a typed series.
- Labelling a resource is metadata; it does not encrypt the data by itself. Use **File > Document Security & Signatures…** to seal a project.

## Common messages

| Message | Cause | What to do |
|---|---|---|
| “Save the project first so its metadata can be persisted.” | Governance opened on an unsaved project | Save the project (`Cmd+S`) and repeat |
| “Enter the alert id, metric, threshold and message.” | Alert rule fields incomplete | Fill id, metric, threshold and message |
| “Enter a valid finite threshold.” | Threshold is not a number | Enter a numeric threshold |
| “At least 3 values are needed for the forecast.” | Too few values for ETS | Enter at least 3 values or choose a numeric column with data |
| “No tables or views found” / “No numeric column” | The selected table has no numeric data | Choose another column or load data |
| “The selected column has non-numeric values.” | Metric column contains text | Pick a numeric column |
| “A table or parameter named … already exists.” | Duplicate parameter name | Choose another name |

## Next steps

- [Security and Privacy](../security/)
- [Semantic Model and DAX Measures](../semantic-modeling/)
- [Settings](../settings/)
- [Troubleshooting](../troubleshooting/)
