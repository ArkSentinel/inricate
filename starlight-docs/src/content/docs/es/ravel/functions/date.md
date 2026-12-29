---
title: DATE
description: "Construye un valor Date nativo (1900-03-01..9999-12-31) con mapeo de anios cortos DAX y normalizacion de desbordamiento positivo."
sidebar:
  label: DATE
---

## 1. Nombre
`DATE`

## 2. Categoria
Date & Time

## 3. Descripcion
Construye un valor Date nativo (1900-03-01..9999-12-31) con mapeo de anios cortos DAX y normalizacion de desbordamiento positivo.

## 4. Sintaxis exacta
```dax
DATE(Year, Month, Day)
```

## 5. Parametros
Year, Month, Day

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
Number

## 8. Tipo de retorno
Date

## 9. Semantica de evaluacion
Construye un valor Date nativo (1900-03-01..9999-12-31) con mapeo de anios cortos DAX y normalizacion de desbordamiento positivo.

## 10. Comportamiento con BLANK
Componentes BLANK se convierten a 0.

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
YEAR(DATE(2025, 3, 15))
```

## 17. Ejemplo practico
```dax
DATE(2025, 13, 1)
```

## 18. Datos de entrada
`2025, 3, 15`

## 19. Resultado esperado
`2025-03-15`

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
- Codigo fuente: `src/runtime/mod.rs:498, src/runtime/datetime/calls.rs:148`
- Pruebas: `tests/suite/date_function.rs`
