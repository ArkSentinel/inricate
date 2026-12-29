---
title: "Date.AddDays"
description: "Suma un número entero con signo de días a un valor `Date`."
sidebar:
  label: "Date.AddDays"
---

## 1. Nombre
`Date.AddDays`

## 2. Categoria
Date/DateTime

## 3. Descripcion
Suma un número entero con signo de días a un valor `Date`.

## 4. Sintaxis exacta
```powerquery
Date.AddDays(dateTime as nullable date, numberOfDays as number) as nullable date
```

## 5. Parametros
- `dateTime` (nullable date): Base Date value
- `numberOfDays` (number): Signed integer day offset

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
`MValue` dinamico (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Tipo de retorno
`nullable date`

## 9. Semantica de evaluacion
Suma un número entero con signo de días a un valor `Date`.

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
Requires `MValue::Date` (does not accept `MValue::DateTime`).

## 16. Ejemplo basico
```powerquery
let
    Result = Date.AddDays(dateTime, numberOfDays)
in
    Result
```

## 17. Ejemplo practico
```powerquery
let
    Result = Date.AddDays(dateTime, numberOfDays)
in
    Result
```

## 18. Datos de entrada
Valores `MValue` en memoria acordes a la firma de parametros.

## 19. Resultado esperado
Value of type `nullable date` (verified in `m_eval.rs` unit/integration suite)

## 20. Casos limite
Consulte `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs` y `m_and_session.rs`.

## 21. Diferencias conocidas respecto a Microsoft Power Query M
Estado de compatibilidad: `SUPPORTED_LOCAL_ONLY`. Requires `MValue::Date` (does not accept `MValue::DateTime`).

## 22. Funciones relacionadas
Consulte el [Indice de funciones M](../).

## 23. Estado de soporte
`SUPPORTED_LOCAL_ONLY` (Estado de implementacion: `implemented`, Validacion: `TESTED_IN_SUITE`)

## 24. Version de introduccion
`0.1.0` (`etl-transform`)

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2399`
- Pruebas: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
