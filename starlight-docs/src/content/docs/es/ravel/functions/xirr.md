---
title: XIRR
description: "Tasa interna de retorno para flujos de caja irregulares."
sidebar:
  label: XIRR
---

## 1. Nombre
`XIRR`

## 2. Categoria
Financial

## 3. Descripcion
Tasa interna de retorno para flujos de caja irregulares.

## 4. Sintaxis exacta
```dax
XIRR(Table, Values, Dates[, Guess][, AltResult])
```

## 5. Parametros
Table, Values, Dates

## 6. Parametros opcionales
Guess, AltResult

## 7. Tipos admitidos
Table + Expressions

## 8. Tipo de retorno
Number

## 9. Semantica de evaluacion
Tasa interna de retorno para flujos de caja irregulares.

## 10. Comportamiento con BLANK
Omite BLANK.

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
XIRR(CashFlows, CashFlows[Amt], CashFlows[Date])
```

## 17. Ejemplo practico
```dax
XIRR(CashFlows, CashFlows[Amt], CashFlows[Date], 0.1, BLANK())
```

## 18. Datos de entrada
`CashFlows`

## 19. Resultado esperado
`Numeric rate`

## 20. Casos limite
Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.

## 21. Diferencias conocidas respecto a Microsoft DAX
Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.

## 22. Funciones relacionadas
Ninguna

## 23. Estado de soporte
`SUPPORTED_LOCAL_ONLY` (Estado de implementacion: `implemented`)

## 24. Version de introduccion
`0.4.0-alpha.1`

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `src/model/eval_scoped/iterators.rs:677`
- Pruebas: `tests/suite/financial.rs`
