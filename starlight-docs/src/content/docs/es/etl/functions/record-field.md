---
title: "Record.Field"
description: "Devuelve el valor de `field` en `record`. Diverge de Power Query M porque un campo faltante produce un `TransformError` no capturable con `try ... otherwise`."
sidebar:
  label: "Record.Field"
---

## 1. Nombre
`Record.Field`

## 2. Categoria
Record

## 3. Descripcion
Devuelve el valor de `field` en `record`. Diverge de Power Query M porque un campo faltante produce un `TransformError` no capturable con `try ... otherwise`.

## 4. Sintaxis exacta
```powerquery
Record.Field(record as record, field as text) as any
```

## 5. Parametros
- `record` (record): Source record
- `field` (text): Field name to look up

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
`MValue` dinamico (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Tipo de retorno
`any`

## 9. Semantica de evaluacion
Devuelve el valor de `field` en `record`. Diverge de Power Query M porque un campo faltante produce un `TransformError` no capturable con `try ... otherwise`.

## 10. Comportamiento con BLANK / null
Propaga `null` en funciones escalares anulables u omite `null` en agregaciones de lista segun `m_eval.rs`.

## 11. Tratamiento de valores nulos o vacios
Las listas y tablas vacias devuelven estructuras vacias o `0`/`null` segun la funcion.

## 12. Conversion de tipos
Tipado dinamico en tiempo de ejecucion (`MValue`); las funciones de conversion explicita no admiten el parametro `culture`.

## 13. Comportamiento ante errores
Produce `TransformError` / `Expression.Error` ante discrepancia de tipos, aridad o invocacion de stub.

## 14. Interaccion con contextos de evaluacion
Evaluada en memoria fila por fila dentro de `MContext` independiente; no conectada directamente a `TransformEngine` ni `etl-cli`.

## 15. Restricciones
When `field` is missing from `record`, returns `Err(TransformError::InvalidInput)` rather than `MValue::Error`, so `try Record.Field(...) otherwise ...` does NOT catch a missing-field lookup.

## 16. Ejemplo basico
```powerquery
let
    Result = Record.Field(record, field)
in
    Result
```

## 17. Ejemplo practico
```powerquery
let
    Result = Record.Field(record, field)
in
    Result
```

## 18. Datos de entrada
Valores `MValue` en memoria acordes a la firma de parametros.

## 19. Resultado esperado
Value of type `any` (verified in `m_eval.rs` unit/integration suite)

## 20. Casos limite
Consulte `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs` y `m_and_session.rs`.

## 21. Diferencias conocidas respecto a Microsoft Power Query M
Estado de compatibilidad: `KNOWN_DIVERGENCE`. When `field` is missing from `record`, returns `Err(TransformError::InvalidInput)` rather than `MValue::Error`, so `try Record.Field(...) otherwise ...` does NOT catch a missing-field lookup.

## 22. Funciones relacionadas
Consulte el [Indice de funciones M](../).

## 23. Estado de soporte
`KNOWN_DIVERGENCE` (Estado de implementacion: `implemented`, Validacion: `TESTED_IN_SUITE`)

## 24. Version de introduccion
`0.1.0` (`etl-transform`)

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2580`
- Pruebas: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
