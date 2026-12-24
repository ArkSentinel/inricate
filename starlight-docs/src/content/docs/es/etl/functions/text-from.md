---
title: "Text.From"
description: "Formatea un valor M como texto UTF-8, devolviendo `null` para `null`."
sidebar:
  label: "Text.From"
---

## 1. Nombre
`Text.From`

## 2. Categoria
Text

## 3. Descripcion
Formatea un valor M como texto UTF-8, devolviendo `null` para `null`.

## 4. Sintaxis exacta
```powerquery
Text.From(value as any) as nullable text
```

## 5. Parametros
- `value` (any): Value to convert to text

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
`MValue` dinamico (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Tipo de retorno
`nullable text`

## 9. Semantica de evaluacion
Formatea un valor M como texto UTF-8, devolviendo `null` para `null`.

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
Optional `culture` second parameter is ignored; uses `format_mvalue_text`.

## 16. Ejemplo basico
```powerquery
let
    Result = Text.From(value)
in
    Result
```

## 17. Ejemplo practico
```powerquery
let
    Result = Text.From(value)
in
    Result
```

## 18. Datos de entrada
Valores `MValue` en memoria acordes a la firma de parametros.

## 19. Resultado esperado
Value of type `nullable text` 

## 20. Casos limite
El comportamiento en casos límite sigue la documentación de compatibilidad M.

## 21. Diferencias conocidas respecto a Microsoft Power Query M
Disponibilidad: `Soporte parcial`. Optional `culture` second parameter is ignored; uses `format_mvalue_text`.

## 22. Funciones relacionadas
Consulte el [Indice de funciones M](../).

## 23. Estado de soporte
`Soporte parcial`

## 24. Version de introduccion
`0.1.0` (el motor de preparación de datos)

