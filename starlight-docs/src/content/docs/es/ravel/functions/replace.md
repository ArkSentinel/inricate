---
title: REPLACE
description: "Reemplaza parte de una cadena de texto segun posicion escalar Unicode basada en 1."
sidebar:
  label: REPLACE
---

## 1. Nombre
`REPLACE`

## 2. Categoria
Text

## 3. Descripcion
Reemplaza parte de una cadena de texto segun posicion escalar Unicode basada en 1.

## 4. Sintaxis exacta
```dax
REPLACE(OldText, StartNum, NumChars, NewText)
```

## 5. Parametros
OldText, StartNum, NumChars, NewText

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
Text + Number

## 8. Tipo de retorno
Text

## 9. Semantica de evaluacion
Reemplaza parte de una cadena de texto segun posicion escalar Unicode basada en 1.

## 10. Comportamiento con BLANK
BLANK se convierte a texto vacio / 0.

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
REPLACE("abcdef", 2, 3, "XY")
```

## 17. Ejemplo practico
```dax
REPLACE("2025-01", 1, 4, "2026")
```

## 18. Datos de entrada
`"abcdef", 2, 3, "XY"`

## 19. Resultado esperado
`"aXYef"`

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
- Codigo fuente: `src/runtime/mod.rs:478, src/runtime/text.rs:517`
- Pruebas: `tests/suite/replace.rs`
