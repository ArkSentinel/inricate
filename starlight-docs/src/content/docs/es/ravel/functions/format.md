---
title: FORMAT
description: "Formatea Value como texto usando patrones numericos o de fecha predefinidos o personalizados."
sidebar:
  label: FORMAT
---

## 1. Nombre
`FORMAT`

## 2. Categoria
Text

## 3. Descripcion
Formatea Value como texto usando patrones numericos o de fecha predefinidos o personalizados.

## 4. Sintaxis exacta
```dax
FORMAT(Value, FormatString[, LocaleName])
```

## 5. Parametros
Value, FormatString

## 6. Parametros opcionales
LocaleName

## 7. Tipos admitidos
Any + Text

## 8. Tipo de retorno
Text

## 9. Semantica de evaluacion
Formatea Value como texto usando patrones numericos o de fecha predefinidos o personalizados.

## 10. Comportamiento con BLANK
Value BLANK devuelve ""; FormatString BLANK usa General Number / General Date.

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
FORMAT(1234.5, "#,##0.00")
```

## 17. Ejemplo practico
```dax
FORMAT(DATE(2025, 3, 15), "yyyy-mm-dd")
```

## 18. Datos de entrada
`1234.5, "#,##0.00"`

## 19. Resultado esperado
`"1,234.50"`

## 20. Casos limite
Consulte las pruebas unitarias y de integracion de Ravel para el comportamiento en limites.

## 21. Diferencias conocidas respecto a Microsoft DAX
Perfil fijo en-US unicamente; rechaza configuraciones regionales distintas de "en-US".

## 22. Funciones relacionadas
Ninguna

## 23. Estado de soporte
`KNOWN_DIVERGENCE` (Estado de implementacion: `implemented`)

## 24. Version de introduccion
`0.4.0-alpha.1`

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `src/runtime/mod.rs:470, src/runtime/text.rs:392`
- Pruebas: `tests/suite/format.rs`
