---
title: ISERROR
description: "Devuelve TRUE si la evaluacion de Value produce un error, de lo contrario FALSE."
sidebar:
  label: ISERROR
---

## 1. Nombre
`ISERROR`

## 2. Categoria
Logical

## 3. Descripcion
Devuelve TRUE si la evaluacion de Value produce un error, de lo contrario FALSE.

## 4. Sintaxis exacta
```dax
ISERROR(Value)
```

## 5. Parametros
Value

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
Any

## 8. Tipo de retorno
Boolean

## 9. Semantica de evaluacion
Devuelve TRUE si la evaluacion de Value produce un error, de lo contrario FALSE.

## 10. Comportamiento con BLANK
BLANK no es un error y devuelve FALSE.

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
ISERROR(1 / 0)
```

## 17. Ejemplo practico
```dax
ISERROR(ERROR("bad"))
```

## 18. Datos de entrada
`1 / 0`

## 19. Resultado esperado
`TRUE`

## 20. Casos limite
Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.

## 21. Diferencias conocidas respecto a Microsoft DAX
Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.

## 22. Funciones relacionadas
[`IFERROR`](../iferror/), [`ERROR`](../error/)

## 23. Estado de soporte
`SUPPORTED_VERIFIED` (Estado de implementacion: `implemented`)

## 24. Version de introduccion
`0.4.0-alpha.1`

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `src/runtime/mod.rs:468, src/runtime/logic.rs:170`
- Pruebas: `tests/suite/structured_errors.rs`
