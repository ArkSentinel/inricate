---
title: VALUE
description: "Convierte una cadena de texto a Number usando la sintaxis invariante con punto decimal '.' de Ravel."
sidebar:
  label: VALUE
---

## 1. Nombre
`VALUE`

## 2. Categoria
Conversion

## 3. Descripcion
Convierte una cadena de texto a Number usando la sintaxis invariante con punto decimal '.' de Ravel.

## 4. Sintaxis exacta
```dax
VALUE(Text)
```

## 5. Parametros
Text

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
Text

## 8. Tipo de retorno
Number

## 9. Semantica de evaluacion
Convierte una cadena de texto a Number usando la sintaxis invariante con punto decimal '.' de Ravel.

## 10. Comportamiento con BLANK
BLANK devuelve BLANK o error segun la ruta; rechaza tipos no texto.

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
VALUE("123.45")
```

## 17. Ejemplo practico
```dax
VALUE("1.5E3")
```

## 18. Datos de entrada
`"123.45"`

## 19. Resultado esperado
`123.45`

## 20. Casos limite
Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.

## 21. Diferencias conocidas respecto a Microsoft DAX
Solo decimal '.' invariante a la configuracion regional; rechaza formatos regionales, fechas y horas.

## 22. Funciones relacionadas
[`CONVERT`](../convert/), [`FORMAT`](../format/)

## 23. Estado de soporte
`KNOWN_DIVERGENCE` (Estado de implementacion: `implemented`)

## 24. Version de introduccion
`0.4.0-alpha.1`

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `src/runtime/mod.rs:522, src/runtime/convert.rs:8`
- Pruebas: `tests/suite/convert.rs`
