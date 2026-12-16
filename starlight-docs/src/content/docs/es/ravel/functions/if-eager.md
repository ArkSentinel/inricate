---
title: IF.EAGER
description: "Evalua ambas ramas de resultado antes de evaluar LogicalTest y devuelve la rama seleccionada."
sidebar:
  label: IF.EAGER
---

## 1. Nombre
`IF.EAGER`

## 2. Categoria
Logical

## 3. Descripcion
Evalua ambas ramas de resultado antes de evaluar LogicalTest y devuelve la rama seleccionada.

## 4. Sintaxis exacta
```dax
IF.EAGER(LogicalTest, ValueIfTrue[, ValueIfFalse])
```

## 5. Parametros
LogicalTest, ValueIfTrue

## 6. Parametros opcionales
ValueIfFalse

## 7. Tipos admitidos
Any

## 8. Tipo de retorno
Any

## 9. Semantica de evaluacion
Evalua ambas ramas de resultado antes de evaluar LogicalTest y devuelve la rama seleccionada.

## 10. Comportamiento con BLANK
Misma semantica de resultado que IF, pero ambas ramas se evaluan de forma ansiosa.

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
IF.EAGER(10 > 5, 1, 2)
```

## 17. Ejemplo practico
```dax
IF.EAGER([Flag], [MeasureA], [MeasureB])
```

## 18. Datos de entrada
`10 > 5`

## 19. Resultado esperado
`1`

## 20. Casos limite
Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.

## 21. Diferencias conocidas respecto a Microsoft DAX
Sin certificacion en vivo contra Power BI/SSAS; comportamiento verificado mediante pruebas de Ravel y especificaciones DAX documentadas.

## 22. Funciones relacionadas
[`IF`](../if/), [`SWITCH`](../switch/)

## 23. Estado de soporte
`SUPPORTED_LOCAL_ONLY` (Estado de implementacion: `implemented`)

## 24. Version de introduccion
`0.4.0-alpha.1`

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `src/runtime/mod.rs:463, src/runtime/logic.rs:79`
- Pruebas: `tests/suite/dax_syntax.rs`
