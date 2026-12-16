---
title: "Table.ReplaceValue"
description: "Reemplaza apariciones de `oldValue` por `newValue` en las columnas indicadas mediante igualdad exacta."
sidebar:
  label: "Table.ReplaceValue"
---

## 1. Nombre
`Table.ReplaceValue`

## 2. Categoria
Table

## 3. Descripcion
Reemplaza apariciones de `oldValue` por `newValue` en las columnas indicadas mediante igualdad exacta.

## 4. Sintaxis exacta
```powerquery
Table.ReplaceValue(table as table, oldValue as any, newValue as any, replacer as function, columnsToSearch as list) as table
```

## 5. Parametros
- `table` (table): Input table
- `oldValue` (any): Value to match
- `newValue` (any): Replacement value
- `replacer` (function): Accepted for signature compatibility but ignored by evaluator
- `columnsToSearch` (list of text): Column names to update

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
`MValue` dinamico (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Tipo de retorno
`table`

## 9. Semantica de evaluacion
Reemplaza apariciones de `oldValue` por `newValue` en las columnas indicadas mediante igualdad exacta.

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
The `replacer` fourth argument (e.g. `Replacer.ReplaceValue` or `Replacer.ReplaceText`) is ignored; always performs exact value equality (`mvalue_eq`) replacement.

## 16. Ejemplo basico
```powerquery
let
    Result = Table.ReplaceValue(table, oldValue, newValue, replacer, columnsToSearch)
in
    Result
```

## 17. Ejemplo practico
```powerquery
let
    Result = Table.ReplaceValue(table, oldValue, newValue, replacer, columnsToSearch)
in
    Result
```

## 18. Datos de entrada
Valores `MValue` en memoria acordes a la firma de parametros.

## 19. Resultado esperado
Value of type `table` (verified in `m_eval.rs` unit/integration suite)

## 20. Casos limite
Consulte `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs` y `m_and_session.rs`.

## 21. Diferencias conocidas respecto a Microsoft Power Query M
Estado de compatibilidad: `PARTIAL`. The `replacer` fourth argument (e.g. `Replacer.ReplaceValue` or `Replacer.ReplaceText`) is ignored; always performs exact value equality (`mvalue_eq`) replacement.

## 22. Funciones relacionadas
Consulte el [Indice de funciones M](../).

## 23. Estado de soporte
`PARTIAL` (Estado de implementacion: `implemented`, Validacion: `TESTED_IN_SUITE`)

## 24. Version de introduccion
`0.1.0` (`etl-transform`)

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2782`
- Pruebas: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
