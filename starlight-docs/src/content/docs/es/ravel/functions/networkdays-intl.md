---
title: NETWORKDAYS.INTL
description: "Variante de NETWORKDAYS que admite codigos de fin de semana y mascaras de 7 caracteres."
sidebar:
  label: NETWORKDAYS.INTL
---

## 1. Nombre
`NETWORKDAYS.INTL`

## 2. Categoria
Date & Time

## 3. Descripcion
Variante de NETWORKDAYS que admite codigos de fin de semana y mascaras de 7 caracteres.

## 4. Sintaxis exacta
```dax
NETWORKDAYS.INTL(StartDate, EndDate[, Weekend][, Holidays])
```

## 5. Parametros
StartDate, EndDate

## 6. Parametros opcionales
Weekend, Holidays

## 7. Tipos admitidos
Date + Weekend + Table

## 8. Tipo de retorno
Number

## 9. Semantica de evaluacion
Variante de NETWORKDAYS que admite codigos de fin de semana y mascaras de 7 caracteres.

## 10. Comportamiento con BLANK
Igual que NETWORKDAYS.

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
NETWORKDAYS.INTL(DATE(2025, 1, 1), DATE(2025, 1, 7), "0000011")
```

## 17. Ejemplo practico
```dax
NETWORKDAYS.INTL(DATE(2025, 1, 1), DATE(2025, 1, 7), 1)
```

## 18. Datos de entrada
`2025-01-01..2025-01-07`

## 19. Resultado esperado
`5`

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
- Codigo fuente: `src/model/call_dispatch.rs:279,305`
- Pruebas: `tests/suite/workday.rs`
