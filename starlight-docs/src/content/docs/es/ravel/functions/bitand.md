---
title: BITAND
description: "AND bit a bit de dos enteros dentro de +-(2^53-1)."
sidebar:
  label: BITAND
---

## 1. Nombre
`BITAND`

## 2. Categoria
Math

## 3. Descripcion
AND bit a bit de dos enteros dentro de +-(2^53-1).

## 4. Sintaxis exacta
```dax
BITAND(Number1, Number2)
```

## 5. Parametros
Number1, Number2

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
Number

## 8. Tipo de retorno
Number

## 9. Semantica de evaluacion
AND bit a bit de dos enteros dentro de +-(2^53-1).

## 10. Comportamiento con BLANK
BLANK se convierte a 0.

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
BITAND(13, 11)
```

## 17. Ejemplo practico
```dax
BITAND(6, 3)
```

## 18. Datos de entrada
`13, 11`

## 19. Resultado esperado
`9`

## 20. Casos limite
Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.

## 21. Diferencias conocidas respecto a Microsoft DAX
Acotado a enteros de 53 bits con error Domain ante desbordamiento.

## 22. Funciones relacionadas
Ninguna

## 23. Estado de soporte
`KNOWN_DIVERGENCE` (Estado de implementacion: `implemented`)

## 24. Version de introduccion
`0.4.0-alpha.1`

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `src/runtime/mod.rs:592`
- Pruebas: `tests/suite/bitwise.rs`
