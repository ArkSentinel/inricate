---
title: "Table.CombineColumns"
description: "Stub declarado en `MContext`. Invocar `Table.CombineColumns` devuelve `Expression.Error`."
sidebar:
  label: "Table.CombineColumns"
---

## 1. Nombre
`Table.CombineColumns`

## 2. Categoria
Table

## 3. Descripcion
Stub declarado en `MContext`. Invocar `Table.CombineColumns` devuelve `Expression.Error`.

## 4. Sintaxis exacta
```powerquery
Table.CombineColumns(table as table, sourceColumns as list, combiner as function, column as text) as table
```

## 5. Parametros
- `table` (table): Input table
- `sourceColumns` (list): Source columns
- `combiner` (function): Not implemented in M evaluator
- `column` (text): Output column name

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
`MValue` dinamico (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Tipo de retorno
`table`

## 9. Semantica de evaluacion
Registrada en BUILTINS como stub; su invocacion produce `Expression.Error` (`not implemented yet`).

## 10. Comportamiento con BLANK / null
Propaga `null` en funciones escalares anulables u omite `null` en agregaciones de lista segun el motor M local.

## 11. Tratamiento de valores nulos o vacios
Las listas y tablas vacias devuelven estructuras vacias o `0`/`null` segun la funcion.

## 12. Conversion de tipos
Tipado dinamico en tiempo de ejecucion (`MValue`); las funciones de conversion explicita no admiten el parametro `culture`.

## 13. Comportamiento ante errores
Produce `TransformError` / `Expression.Error` ante discrepancia de tipos, aridad o invocacion de stub.

## 14. Interaccion con contextos de evaluacion
Evaluada en memoria fila por fila dentro de `MContext` independiente; no conectada directamente a `TransformEngine` ni `etl-cli`.

## 15. Restricciones
Declared in `BUILTINS` (`m_eval.rs:427`) but not implemented in `invoke_builtin`. Use IR `TransformOp::CombineColumns` in DAG pipelines.

## 16. Ejemplo basico
```powerquery
// Table.CombineColumns is declared in BUILTINS as a stub and raises Expression.Error at runtime.
```

## 17. Ejemplo practico
```powerquery
// Table.CombineColumns is declared in BUILTINS as a stub and raises Expression.Error at runtime.
```

## 18. Datos de entrada
Valores `MValue` en memoria acordes a la firma de parametros.

## 19. Resultado esperado
Expression.Error: built-in is not implemented yet

## 20. Casos limite
El comportamiento en casos límite sigue la documentación de compatibilidad M.

## 21. Diferencias conocidas respecto a Microsoft Power Query M
Disponibilidad: `No disponible`. Declared in `BUILTINS` (`m_eval.rs:427`) but not implemented in `invoke_builtin`. Use IR `TransformOp::CombineColumns` in DAG pipelines.

## 22. Funciones relacionadas
Consulte el [Indice de funciones M](../).

## 23. Estado de soporte
`No disponible`

## 24. Version de introduccion
`0.1.0` (el motor de preparación de datos)

