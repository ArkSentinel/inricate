---
title: Decode Flow
description: Diseñador visual nativo de flujos de datos y ETL local-first para macOS, construido en Rust, Apache Arrow, DataFusion y SwiftUI.
---

**Decode Flow** (nombre clave interno `Trama`) es la aplicación nativa de macOS de Inricate para diseñar, ejecutar e inspeccionar flujos de datos repetibles sin nube ni telemetría.

## Aspectos destacados

- **183 herramientas ejecutables** en Preparation, Transform, Join, Parse, Data Investigation, Time Series, Prescriptive y Spatial.
- **221 funciones de catálogo** (215 invocables + 6 entradas de sintaxis).
- **Streaming con memoria acotada**: 10/10 pipelines de referencia release procesan 10M de filas x 20 columnas por debajo de 2 GiB RSS en Apple Silicon.
- **Formatos lectura/escritura**: CSV/TSV, JSON, Parquet, XLSX determinista y SQLite transaccional.
- **Conectores de bases de datos**: PostgreSQL, MySQL y SQL Server con verificación TLS estricta.
- **Keychain aislado**: las credenciales se guardan bajo `com.arksentinel.trama.credentials`, separadas de Decode BI (`com.prisma.bi.credentials`), y nunca se incluyen en el JSON del workflow.
- **CLI y servidor MCP unificado**: ejecución headless sobre el mismo motor Rust.

## Inicio rápido

1. Abre **Decode Flow** en macOS 14.0+ (Apple Silicon).
2. Gestiona contraseñas en **Ajustes -> Credentials (macOS Keychain)**.
3. Añade herramientas desde la paleta, conecta puertos, configura en el Inspector y ejecuta.
4. Revisa las filas y el perfil por columna directamente en el panel Preview.

## Límites conocidos de prelanzamiento (0.1.0)

- Los conectores PostgreSQL y MySQL exigen verificación TLS estricta (`VerifyCa`) frente a certificados autofirmados.
- La notarización para distribución externa completa el proceso tras la firma Developer ID local.
- La paridad empírica frente a Alteryx Designer (`EMP-001..054`) permanece sin ejecutar (`PENDING-NO-INSTALL`).
