---
title: "Text.Range"
description: "Extrae una subcadena desde la posición base 0 `offset` con longitud opcional `count`."
sidebar:
  label: "Text.Range"
---

## 1. Nombre
`Text.Range`

## 2. Categoria
Text

## 3. Descripcion
Extrae una subcadena desde la posición base 0 `offset` con longitud opcional `count`.

## 4. Sintaxis exacta
```powerquery
Text.Range(text as nullable text, offset as number, optional count as number) as nullable text
```

## 5. Parametros
- `text` (nullable text): Input text
- `offset` (number): 0-based character offset

## 6. Parametros opcionales
- `count` (number): Optional character count

## 7. Tipos admitidos
`MValue` dinamico (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Tipo de retorno
`nullable text`

## 9. Semantica de evaluacion
Extrae una subcadena desde la posición base 0 `offset` con longitud opcional `count`.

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
Out-of-bounds offset or count clamps cleanly to empty/available characters rather than raising `Expression.Error`.

## 16. Ejemplo basico
```powerquery
let
    Result = Text.Range(text, offset, count)
in
    Result
```

## 17. Ejemplo practico
```powerquery
let
    Result = Text.Range(text, offset, count)
in
    Result
```

## 18. Datos de entrada
Valores `MValue` en memoria acordes a la firma de parametros.

## 19. Resultado esperado
Value of type `nullable text` (verified in `m_eval.rs` unit/integration suite)

## 20. Casos limite
Consulte `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs` y `m_and_session.rs`.

## 21. Diferencias conocidas respecto a Microsoft Power Query M
Estado de compatibilidad: `SUPPORTED_LOCAL_ONLY`. Out-of-bounds offset or count clamps cleanly to empty/available characters rather than raising `Expression.Error`.

## 22. Funciones relacionadas
Consulte el [Indice de funciones M](../).

## 23. Estado de soporte
`SUPPORTED_LOCAL_ONLY` (Estado de implementacion: `implemented`, Validacion: `TESTED_IN_SUITE`)

## 24. Version de introduccion
`0.1.0` (`etl-transform`)

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2548`
- Pruebas: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
