---
title: CORREL
description: "Coeficiente de correlacion de Pearson (extension Ravel, ADR 0012)."
sidebar:
  label: CORREL
---

## 1. Nombre
`CORREL`

## 2. Categoria
Aggregation & Statistical

## 3. Descripcion
Coeficiente de correlacion de Pearson (extension Ravel, ADR 0012).

## 4. Sintaxis exacta
```dax
CORREL(Table[X], Table[Y])
```

## 5. Parametros
Table[X], Table[Y]

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
Two numeric columns of same table

## 8. Tipo de retorno
Number

## 9. Semantica de evaluacion
Coeficiente de correlacion de Pearson (extension Ravel, ADR 0012).

## 10. Comportamiento con BLANK
Descarta pares con BLANK en cualquiera de los lados.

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
CORREL(Sales[Quantity], Sales[Amount])
```

## 17. Ejemplo practico
```dax
CORREL(Financial[UnitsSold], Financial[Profit])
```

## 18. Datos de entrada
`Same-table X, Y`

## 19. Resultado esperado
`Number in [-1, 1]`

## 20. Casos limite
Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.

## 21. Diferencias conocidas respecto a Microsoft DAX
Extension especifica de Ravel; no es funcion DAX estandar.

## 22. Funciones relacionadas
Ninguna

## 23. Estado de soporte
`RAVEL_EXTENSION` (Estado de implementacion: `implemented`)

## 24. Version de introduccion
`0.4.0-alpha.1`

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `src/model/eval_scoped/aggregates.rs:25,361`
- Pruebas: `tests/suite/correl.rs`
