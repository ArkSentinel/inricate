---
title: UTCTODAY
description: "Devuelve la fecha de evaluacion del host a medianoche (identica a TODAY en Ravel)."
sidebar:
  label: UTCTODAY
---

## 1. Nombre
`UTCTODAY`

## 2. Categoria
Date & Time

## 3. Descripcion
Devuelve la fecha de evaluacion del host a medianoche (identica a TODAY en Ravel).

## 4. Sintaxis exacta
```dax
UTCTODAY()
```

## 5. Parametros
Ninguno

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
None

## 8. Tipo de retorno
DateTime

## 9. Semantica de evaluacion
Devuelve la fecha de evaluacion del host a medianoche (identica a TODAY en Ravel).

## 10. Comportamiento con BLANK
Sin argumentos.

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
UTCTODAY()
```

## 17. Ejemplo practico
```dax
YEAR(UTCTODAY())
```

## 18. Datos de entrada
`Model::set_evaluation_timestamp(2025-01-15T10:00:00)`

## 19. Resultado esperado
`2025-01-15`

## 20. Casos limite
Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.

## 21. Diferencias conocidas respecto a Microsoft DAX
Nunca lee el reloj del sistema operativo; requiere Model::set_evaluation_timestamp; UTC equivale a local.

## 22. Funciones relacionadas
Ninguna

## 23. Estado de soporte
`KNOWN_DIVERGENCE` (Estado de implementacion: `implemented`)

## 24. Version de introduccion
`0.4.0-alpha.1`

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `src/runtime/mod.rs:510, src/model/call_dispatch.rs:255`
- Pruebas: `tests/suite/date_catalogue_rest.rs`
