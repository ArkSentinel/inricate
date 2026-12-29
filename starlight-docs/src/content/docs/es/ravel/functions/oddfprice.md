---
title: ODDFPRICE
description: "Devuelve el precio por cada $100 de un valor con primer periodo irregular."
sidebar:
  label: ODDFPRICE
---

## 1. Nombre
`ODDFPRICE`

## 2. Categoria
Financial

## 3. Descripcion
Devuelve el precio por cada $100 de un valor con primer periodo irregular.

## 4. Sintaxis exacta
```dax
ODDFPRICE(Settlement, Maturity, Issue, FirstCoupon, Rate, Yld, Redemption, Frequency[, Basis])
```

## 5. Parametros
Settlement, Maturity, Issue, FirstCoupon, Rate, Yld, Redemption, Frequency, Basis

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
Number / Date

## 8. Tipo de retorno
Number

## 9. Semantica de evaluacion
Devuelve el precio por cada $100 de un valor con primer periodo irregular.

## 10. Comportamiento con BLANK
Blancos numericos se convierten a 0; fechas requeridas en blanco producen error.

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
ODDFPRICE(DATE(2025,2,1), DATE(2026,1,1), DATE(2025,1,1), DATE(2025,7,1), 0.06, 0.05, 100, 2, 0)
```

## 17. Ejemplo practico
```dax
ODDFPRICE(DATE(2025,2,1), DATE(2026,1,1), DATE(2025,1,1), DATE(2025,7,1), 0.06, 0.05, 100, 2, 0)
```

## 18. Datos de entrada
`ODDFPRICE(DATE(2025,2,1), DATE(2026,1,1), DATE(2025,1,1), DATE(2025,7,1), 0.06, 0.05, 100, 2, 0)`

## 19. Resultado esperado
`Numeric price`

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
- Codigo fuente: `src/runtime/mod.rs:511,561-569, src/runtime/financial.rs`
- Pruebas: `tests/suite/financial.rs`
