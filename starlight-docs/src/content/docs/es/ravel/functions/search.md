---
title: SEARCH
description: "Busqueda insensible a mayusculas con comodines * y ?; devuelve indice UTF-16 basado en 1."
sidebar:
  label: SEARCH
---

## 1. Nombre
`SEARCH`

## 2. Categoria
Text

## 3. Descripcion
Busqueda insensible a mayusculas con comodines * y ?; devuelve indice UTF-16 basado en 1.

## 4. Sintaxis exacta
```dax
SEARCH(FindText, WithinText[, StartNum][, NotFoundValue])
```

## 5. Parametros
FindText, WithinText

## 6. Parametros opcionales
StartNum, NotFoundValue

## 7. Tipos admitidos
Text + Number

## 8. Tipo de retorno
Number / Any

## 9. Semantica de evaluacion
Busqueda insensible a mayusculas con comodines * y ?; devuelve indice UTF-16 basado en 1.

## 10. Comportamiento con BLANK
Devuelve NotFoundValue o produce error si no encuentra coincidencia.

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
SEARCH("pro", "Laptop Pro", 1, -1)
```

## 17. Ejemplo practico
```dax
SEARCH("xyz", "Laptop Pro", 1, 0)
```

## 18. Datos de entrada
`"pro", "Laptop Pro", 1, -1`

## 19. Resultado esperado
`8`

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
- Codigo fuente: `src/runtime/mod.rs:485, src/runtime/text.rs:609`
- Pruebas: `tests/suite/text_fold_pairs.rs`
