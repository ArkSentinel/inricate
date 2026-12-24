---
title: "List.Transform"
description: "Aplica `transform` a cada elemento de `list`, propagando de inmediato cualquier error M."
sidebar:
  label: "List.Transform"
---

## 1. Nombre
`List.Transform`

## 2. Categoria
List

## 3. Descripcion
Aplica `transform` a cada elemento de `list`, propagando de inmediato cualquier error M.

## 4. Sintaxis exacta
```powerquery
List.Transform(list as list, transform as function) as list
```

## 5. Parametros
- `list` (list): Input list
- `transform` (function): Unary transform function

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
`MValue` dinamico (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Tipo de retorno
`list`

## 9. Semantica de evaluacion
Aplica `transform` a cada elemento de `list`, propagando de inmediato cualquier error M.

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
Ninguna documentada.

## 16. Ejemplo basico
```powerquery
let
    Result = List.Transform(list, transform)
in
    Result
```

## 17. Ejemplo practico
```powerquery
let
    Result = List.Transform(list, transform)
in
    Result
```

## 18. Datos de entrada
Valores `MValue` en memoria acordes a la firma de parametros.

## 19. Resultado esperado
Value of type `list` 

## 20. Casos limite
El comportamiento en casos límite sigue la documentación de compatibilidad M.

## 21. Diferencias conocidas respecto a Microsoft Power Query M
Disponibilidad: `Disponible`. Ninguna documentada.

## 22. Funciones relacionadas
Consulte el [Indice de funciones M](../).

## 23. Estado de soporte
`Disponible`

## 24. Version de introduccion
`0.1.0` (el motor de preparación de datos)

