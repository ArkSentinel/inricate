---
title: OPENINGBALANCEYEAR
description: "Evalua Expression en la ultima fecha no BLANK del anio anterior."
sidebar:
  label: OPENINGBALANCEYEAR
---

## 1. Nombre
`OPENINGBALANCEYEAR`

## 2. Categoria
Time Intelligence

## 3. Descripcion
Evalua Expression en la ultima fecha no BLANK del anio anterior.

## 4. Sintaxis exacta
```dax
OPENINGBALANCEYEAR(Expression, Dates[, Filter][, YearEndDate])
```

## 5. Parametros
Dates

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
Marked Date Column

## 8. Tipo de retorno
Date Table or Scalar

## 9. Semantica de evaluacion
Evalua Expression en la ultima fecha no BLANK del anio anterior.

## 10. Comportamiento con BLANK
Requiere Model::mark_date_table; devuelve BLANK si no hay fechas.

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
OPENINGBALANCEYEAR(Expression, Dates[, Filter][, YearEndDate])
```

## 17. Ejemplo practico
```dax
OPENINGBALANCEYEAR(Expression, Dates[, Filter][, YearEndDate])
```

## 18. Datos de entrada
`Marked Date table`

## 19. Resultado esperado
`Date period or scalar`

## 20. Casos limite
Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.

## 21. Diferencias conocidas respecto a Microsoft DAX
Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.

## 22. Funciones relacionadas
Ninguna

## 23. Estado de soporte
`KNOWN_DIVERGENCE` (Estado de implementacion: `implemented`)

## 24. Version de introduccion
`0.4.0-alpha.1`

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `src/model/time_intelligence/`
- Pruebas: `tests/suite/time_intelligence.rs`
