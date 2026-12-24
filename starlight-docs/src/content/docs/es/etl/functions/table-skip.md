---
title: "Table.Skip"
description: "Omite las primeras `count` filas de una tabla y devuelve las restantes."
sidebar:
  label: "Table.Skip"
---

## 1. Nombre
`Table.Skip`

## 2. Categoria
Table

## 3. Descripcion
Omite las primeras `count` filas de una tabla y devuelve las restantes.

## 4. Sintaxis exacta
```powerquery
Table.Skip(table as table, count as number) as table
```

## 5. Parametros
- `table` (table): Input table
- `count` (number): Number of leading rows to skip

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
`MValue` dinamico (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Tipo de retorno
`table`

## 9. Semantica de evaluacion
Omite las primeras `count` filas de una tabla y devuelve las restantes.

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
Predicate condition functions as the second argument are not supported.

## 16. Ejemplo basico
```powerquery
let
    Result = Table.Skip(table, count)
in
    Result
```

## 17. Ejemplo practico
```powerquery
let
    Result = Table.Skip(table, count)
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
Disponibilidad: `Soporte parcial`. Predicate condition functions as the second argument are not supported.

## 22. Funciones relacionadas
Consulte el [Indice de funciones M](../).

## 23. Estado de soporte
`Soporte parcial`

## 24. Version de introduccion
`0.1.0` (el motor de preparación de datos)

