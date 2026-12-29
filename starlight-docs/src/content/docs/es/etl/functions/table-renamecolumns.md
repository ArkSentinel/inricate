---
title: "Table.RenameColumns"
description: "Renombra columnas de una tabla mediante una lista de pares `{antiguo, nuevo}`."
sidebar:
  label: "Table.RenameColumns"
---

## 1. Nombre
`Table.RenameColumns`

## 2. Categoria
Table

## 3. Descripcion
Renombra columnas de una tabla mediante una lista de pares `{antiguo, nuevo}`.

## 4. Sintaxis exacta
```powerquery
Table.RenameColumns(table as table, renames as list) as table
```

## 5. Parametros
- `table` (table): Input table
- `renames` (list of list): Pairs of `{oldName, newName}`

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
`MValue` dinamico (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Tipo de retorno
`table`

## 9. Semantica de evaluacion
Renombra columnas de una tabla mediante una lista de pares `{antiguo, nuevo}`.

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
Optional `missingField` third parameter is ignored; entries not matching `{old, new}` text pairs are skipped.

## 16. Ejemplo basico
```powerquery
let
    Result = Table.RenameColumns(table, renames)
in
    Result
```

## 17. Ejemplo practico
```powerquery
let
    Result = Table.RenameColumns(table, renames)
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
Estado de compatibilidad: `PARTIAL`. Optional `missingField` third parameter is ignored; entries not matching `{old, new}` text pairs are skipped.

## 22. Funciones relacionadas
Consulte el [Indice de funciones M](../).

## 23. Estado de soporte
`PARTIAL` (Estado de implementacion: `implemented`, Validacion: `DECLARED_IMPLEMENTED`)

## 24. Version de introduccion
`0.1.0` (`etl-transform`)

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `Engines/ETL/crates/etl-transform/src/m_eval.rs:1735`
- Pruebas: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
