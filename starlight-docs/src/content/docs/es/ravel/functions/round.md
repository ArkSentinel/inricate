---
title: ROUND
description: "Redondea Number a NumDigits decimales (empates alejandose de cero)."
sidebar:
  label: ROUND
---

## 1. Nombre
`ROUND`

## 2. Categoria
Math

## 3. Descripcion
Redondea Number a NumDigits decimales (empates alejandose de cero).

## 4. Sintaxis exacta
```dax
ROUND(Number, NumDigits)
```

## 5. Parametros
Number, NumDigits

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
Number

## 8. Tipo de retorno
Number

## 9. Semantica de evaluacion
Redondea Number a NumDigits decimales (empates alejandose de cero).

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
ROUND(2.345, 2)
```

## 17. Ejemplo practico
```dax
ROUND(1234, -2)
```

## 18. Datos de entrada
`2.345, 2`

## 19. Resultado esperado
`2.35`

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
- Codigo fuente: `src/runtime/mod.rs:586`
- Pruebas: `tests/suite/round_edges.rs`
