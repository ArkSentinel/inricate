---
title: CONVERT
description: "Convierte Expression a BOOLEAN/LOGICAL, DOUBLE, INTEGER/INT64, STRING/TEXT, CURRENCY/DECIMAL o DATETIME."
sidebar:
  label: CONVERT
---

## 1. Nombre
`CONVERT`

## 2. Categoria
Conversion

## 3. Descripcion
Convierte Expression a BOOLEAN/LOGICAL, DOUBLE, INTEGER/INT64, STRING/TEXT, CURRENCY/DECIMAL o DATETIME.

## 4. Sintaxis exacta
```dax
CONVERT(Expression, Datatype)
```

## 5. Parametros
Expression, Datatype

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
Any + unquoted Datatype token

## 8. Tipo de retorno
Target Datatype

## 9. Semantica de evaluacion
Convierte Expression a BOOLEAN/LOGICAL, DOUBLE, INTEGER/INT64, STRING/TEXT, CURRENCY/DECIMAL o DATETIME.

## 10. Comportamiento con BLANK
BLANK se convierte a BLANK para INTEGER/CURRENCY/DECIMAL/DATETIME y "" para STRING; rechazado para BOOLEAN y DOUBLE.

## 11. Tratamiento de valores nulos o vacios
Ravel representa los valores nulos o ausentes como BLANK; las cadenas vacias ("") son distintas de BLANK.

## 12. Conversion de tipos
Los argumentos numericos convierten BLANK a 0 y Boolean TRUE/FALSE a 1/0 cuando aplica coercion numerica; las funciones numericas escalares rechazan texto no numerico.

## 13. Comportamiento ante errores
Produce EvalError (Arity, TypeMismatch, Domain, NonFinite, DivisionByZero) o ModelError ante entradas invalidas.

## 14. Interaccion con contextos de evaluacion
Las funciones escalares se evaluan en el contexto de fila/filtro activo; las funciones de modelo interactuan con la propagacion de filtros y transicion de contexto segun especificacion.

## 15. Restricciones
Sujeto al perfil de tipos de Ravel (Number f64, Decimal escala 4, Date 1900-03-01..9999-12-31, Text UTF-8).

## 16. Ejemplo basico
```dax
CONVERT("42.5", DOUBLE)
```

## 17. Ejemplo practico
```dax
CONVERT("12.3456", CURRENCY)
```

## 18. Datos de entrada
`"42.5", DOUBLE`

## 19. Resultado esperado
`42.5`

## 20. Casos limite
Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.

## 21. Diferencias conocidas respecto a Microsoft DAX
Se rechaza VARIANT (ADR 0026); utiliza formato invariante en-US.

## 22. Funciones relacionadas
[`VALUE`](../value/), [`CURRENCY`](../currency/)

## 23. Estado de soporte
`KNOWN_DIVERGENCE` (Estado de implementacion: `implemented`)

## 24. Version de introduccion
`0.4.0-alpha.1`

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `src/runtime/mod.rs:523, src/runtime/convert.rs:42`
- Pruebas: `tests/suite/convert_matrix.rs`
