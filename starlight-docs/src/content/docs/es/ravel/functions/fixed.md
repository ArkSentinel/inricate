---
title: FIXED
description: "Redondea Number a Decimals (por defecto 2) y devuelve texto formateado."
sidebar:
  label: FIXED
---

## 1. Nombre
`FIXED`

## 2. Categoria
Text

## 3. Descripcion
Redondea Number a Decimals (por defecto 2) y devuelve texto formateado.

## 4. Sintaxis exacta
```dax
FIXED(Number[, Decimals][, NoCommas])
```

## 5. Parametros
Number

## 6. Parametros opcionales
Decimals, NoCommas

## 7. Tipos admitidos
Number / Decimal

## 8. Tipo de retorno
Text

## 9. Semantica de evaluacion
Redondea Number a Decimals (por defecto 2) y devuelve texto formateado.

## 10. Comportamiento con BLANK
Number BLANK se muestra como "0.00" (con decimales por defecto).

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
FIXED(1234.567, 2)
```

## 17. Ejemplo practico
```dax
FIXED(1234.5, 1, TRUE())
```

## 18. Datos de entrada
`1234.567, 2`

## 19. Resultado esperado
`"1,234.57"`

## 20. Casos limite
Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.

## 21. Diferencias conocidas respecto a Microsoft DAX
Usa separadores fijos en-US.

## 22. Funciones relacionadas
Ninguna

## 23. Estado de soporte
`KNOWN_DIVERGENCE` (Estado de implementacion: `implemented`)

## 24. Version de introduccion
`0.4.0-alpha.1`

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `src/runtime/mod.rs:471, src/runtime/text.rs:374`
- Pruebas: `tests/suite/fixed.rs`
