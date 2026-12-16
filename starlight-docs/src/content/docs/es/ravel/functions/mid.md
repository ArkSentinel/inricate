---
title: MID
description: "Devuelve una subcadena desde la posicion UTF-16 basada en 1 StartNum."
sidebar:
  label: MID
---

## 1. Nombre
`MID`

## 2. Categoria
Text

## 3. Descripcion
Devuelve una subcadena desde la posicion UTF-16 basada en 1 StartNum.

## 4. Sintaxis exacta
```dax
MID(Text, StartNum, NumChars)
```

## 5. Parametros
Text, StartNum, NumChars

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
Text + Number

## 8. Tipo de retorno
Text

## 9. Semantica de evaluacion
Devuelve una subcadena desde la posicion UTF-16 basada en 1 StartNum.

## 10. Comportamiento con BLANK
Text BLANK devuelve "".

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
MID("Decode BI", 2, 4)
```

## 17. Ejemplo practico
```dax
MID("2025-03-15", 6, 2)
```

## 18. Datos de entrada
`"Decode BI", 2, 4`

## 19. Resultado esperado
`"rism"`

## 20. Casos limite
Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.

## 21. Diferencias conocidas respecto a Microsoft DAX
Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.

## 22. Funciones relacionadas
Ninguna

## 23. Estado de soporte
`SUPPORTED_VERIFIED` (Estado de implementacion: `implemented`)

## 24. Version de introduccion
`0.4.0-alpha.1`

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `src/runtime/mod.rs:484, src/runtime/text.rs:595`
- Pruebas: `tests/suite/text_fold_pairs.rs`
