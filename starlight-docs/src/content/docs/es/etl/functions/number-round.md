---
title: "Number.Round"
description: "Redondea un número a `digits` decimales como `Number` (`f64`)."
sidebar:
  label: "Number.Round"
---

## 1. Nombre
`Number.Round`

## 2. Categoria
Number/Decimal/Int64

## 3. Descripcion
Redondea un número a `digits` decimales como `Number` (`f64`).

## 4. Sintaxis exacta
```powerquery
Number.Round(number as nullable number, optional digits as number) as nullable number
```

## 5. Parametros
- `number` (nullable number): Numeric value

## 6. Parametros opcionales
- `digits` (number): Decimal digits; defaults to 0

## 7. Tipos admitidos
`MValue` dinamico (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Tipo de retorno
`nullable number`

## 9. Semantica de evaluacion
Redondea un número a `digits` decimales como `Number` (`f64`).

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
Optional `roundingMode` third parameter is ignored; always uses Rust `f64::round` (half away from zero) rather than M's default `RoundingMode.ToEven`.

## 16. Ejemplo basico
```powerquery
let
    Result = Number.Round(number, digits)
in
    Result
```

## 17. Ejemplo practico
```powerquery
let
    Result = Number.Round(number, digits)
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
Estado de compatibilidad: `PARTIAL`. Optional `roundingMode` third parameter is ignored; always uses Rust `f64::round` (half away from zero) rather than M's default `RoundingMode.ToEven`.

## 22. Funciones relacionadas
Consulte el [Indice de funciones M](../).

## 23. Estado de soporte
`PARTIAL` (Estado de implementacion: `implemented`, Validacion: `DECLARED_IMPLEMENTED`)

## 24. Version de introduccion
`0.1.0` (`etl-transform`)

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `Engines/ETL/crates/etl-transform/src/m_eval.rs:2280`
- Pruebas: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
