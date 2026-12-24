---
title: "#table"
description: "Construye una MTable respaldada por Arrow a partir de una lista de nombres de columna y una lista de filas."
sidebar:
  label: "#table"
---

## 1. Nombre
`#table`

## 2. Categoria
Table

## 3. Descripcion
Construye una MTable respaldada por Arrow a partir de una lista de nombres de columna y una lista de filas.

## 4. Sintaxis exacta
```powerquery
#table(columns as list, rows as list) as table
```

## 5. Parametros
- `columns` (list of text): Column names as text strings
- `rows` (list of list): Row values as list of cell lists

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
`MValue` dinamico (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Tipo de retorno
`table`

## 9. Semantica de evaluacion
Construye una MTable respaldada por Arrow a partir de una lista de nombres de columna y una lista de filas.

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
Only accepts a list of text column names for the first argument; Power Query table type expressions such as `type table [A = number]` are not supported.

## 16. Ejemplo basico
```powerquery
let
    Result = #table(columns, rows)
in
    Result
```

## 17. Ejemplo practico
```powerquery
let
    Result = #table(columns, rows)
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
Disponibilidad: `Soporte parcial`. Only accepts a list of text column names for the first argument; Power Query table type expressions such as `type table [A = number]` are not supported.

## 22. Funciones relacionadas
Consulte el [Indice de funciones M](../).

## 23. Estado de soporte
`Soporte parcial`

## 24. Version de introduccion
`0.1.0` (el motor de preparación de datos)

