---
title: "Table.Join"
description: "Une dos tablas por columnas clave. Soporta Inner, LeftOuter, RightOuter y FullOuter; los tipos Semi/Anti degradan silenciosamente a Inner."
sidebar:
  label: "Table.Join"
---

## 1. Nombre
`Table.Join`

## 2. Categoria
Table

## 3. Descripcion
Une dos tablas por columnas clave. Soporta Inner, LeftOuter, RightOuter y FullOuter; los tipos Semi/Anti degradan silenciosamente a Inner.

## 4. Sintaxis exacta
```powerquery
Table.Join(table1 as table, key1 as list, table2 as table, key2 as list, optional joinKind as number) as table
```

## 5. Parametros
- `table1` (table): Left table
- `key1` (list of text): Left key column names
- `table2` (table): Right table
- `key2` (list of text): Right key column names

## 6. Parametros opcionales
- `joinKind` (number): Defaults to `JoinKind.Inner` (0); only 0..=3 are distinct

## 7. Tipos admitidos
`MValue` dinamico (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Tipo de retorno
`table`

## 9. Semantica de evaluacion
Une dos tablas por columnas clave. Soporta Inner, LeftOuter, RightOuter y FullOuter; los tipos Semi/Anti degradan silenciosamente a Inner.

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
Only `JoinKind.Inner` (0), `JoinKind.LeftOuter` (1), `JoinKind.RightOuter` (2), and `JoinKind.FullOuter` (3) are handled; `LeftAnti` (4), `RightAnti` (5), `LeftSemi` (6), and `RightSemi` (7) silently fall back to `Inner`.; Colliding right column names are automatically prefixed with `right.` instead of raising an error; `joinAlgorithm` and `keyEqualityComparers` are ignored.

## 16. Ejemplo basico
```powerquery
let
    Result = Table.Join(table1, key1, table2, key2, joinKind)
in
    Result
```

## 17. Ejemplo practico
```powerquery
let
    Result = Table.Join(table1, key1, table2, key2, joinKind)
in
    Result
```

## 18. Datos de entrada
Valores `MValue` en memoria acordes a la firma de parametros.

## 19. Resultado esperado
Value of type `table` 

## 20. Casos limite
El comportamiento en casos límite sigue la documentación de compatibilidad M.

## 21. Diferencias conocidas respecto a Microsoft Power Query M
Disponibilidad: `Diferencia conocida`. Only `JoinKind.Inner` (0), `JoinKind.LeftOuter` (1), `JoinKind.RightOuter` (2), and `JoinKind.FullOuter` (3) are handled; `LeftAnti` (4), `RightAnti` (5), `LeftSemi` (6), and `RightSemi` (7) silently fall back to `Inner`.; Colliding right column names are automatically prefixed with `right.` instead of raising an error; `joinAlgorithm` and `keyEqualityComparers` are ignored.

## 22. Funciones relacionadas
Consulte el [Indice de funciones M](../).

## 23. Estado de soporte
`Diferencia conocida`

## 24. Version de introduccion
`0.1.0` (el motor de preparación de datos)

