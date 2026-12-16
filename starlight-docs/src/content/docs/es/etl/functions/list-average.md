---
title: "List.Average"
description: "Calcula la media aritmética en punto flotante de los elementos numéricos de una lista, o `null` si está vacía."
sidebar:
  label: "List.Average"
---

## 1. Nombre
`List.Average`

## 2. Categoria
List

## 3. Descripcion
Calcula la media aritmética en punto flotante de los elementos numéricos de una lista, o `null` si está vacía.

## 4. Sintaxis exacta
```powerquery
List.Average(list as list) as nullable number
```

## 5. Parametros
- `list` (list): List of numeric values

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
`MValue` dinamico (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Tipo de retorno
`nullable number`

## 9. Semantica de evaluacion
Calcula la media aritmética en punto flotante de los elementos numéricos de una lista, o `null` si está vacía.

## 10. Comportamiento con BLANK / null
Propaga `null` en funciones escalares anulables u omite `null` en agregaciones de lista segun `m_eval.rs`.

## 11. Tratamiento de valores nulos o vacios
Las listas y tablas vacias devuelven estructuras vacias o `0`/`null` segun la funcion.

## 12. Conversion de tipos
Tipado dinamico en tiempo de ejecucion (`MValue`); las funciones de conversion explicita no admiten el parametro `culture`.

## 13. Comportamiento ante errores
Produce `TransformError` / `Expression.Error` ante discrepancia de tipos, aridad o invocacion de stub.

## 14. Interaccion con contextos de evaluacion
Evaluada en memoria fila por fila dentro de `MContext` independiente; no conectada directamente a `TransformEngine` ni `etl-cli`.

## 15. Restricciones
Optional `precision` second argument is ignored; always computes an IEEE 754 `f64` (`MValue::Number`) average and skips non-numeric/null items.

## 16. Ejemplo basico
```powerquery
let
    Result = List.Average(list)
in
    Result
```

## 17. Ejemplo practico
```powerquery
let
    Result = List.Average(list)
in
    Result
```

## 18. Datos de entrada
Valores `MValue` en memoria acordes a la firma de parametros.

## 19. Resultado esperado
Value of type `nullable number` (verified in `m_eval.rs` unit/integration suite)

## 20. Casos limite
Consulte `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs` y `m_and_session.rs`.

## 21. Diferencias conocidas respecto a Microsoft Power Query M
Estado de compatibilidad: `PARTIAL`. Optional `precision` second argument is ignored; always computes an IEEE 754 `f64` (`MValue::Number`) average and skips non-numeric/null items.

## 22. Funciones relacionadas
Consulte el [Indice de funciones M](../).

## 23. Estado de soporte
`PARTIAL` (Estado de implementacion: `implemented`, Validacion: `DECLARED_IMPLEMENTED`)

## 24. Version de introduccion
`0.1.0` (`etl-transform`)

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2176`
- Pruebas: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
