---
title: "Replacer.ReplaceText"
description: "Stub declarado. Su invocación directa devuelve `Expression.Error`."
sidebar:
  label: "Replacer.ReplaceText"
---

## 1. Nombre
`Replacer.ReplaceText`

## 2. Categoria
Splitter/Combiner/Replacer/Error

## 3. Descripcion
Stub declarado. Su invocación directa devuelve `Expression.Error`.

## 4. Sintaxis exacta
```powerquery
Replacer.ReplaceText(text as nullable text, old as text, new as text) as nullable text
```

## 5. Parametros
- `text` (nullable text): Target text
- `old` (text): Old substring
- `new` (text): New substring

## 6. Parametros opcionales
Ninguno

## 7. Tipos admitidos
`MValue` dinamico (`Null`, `Logical`, `Int64`, `Decimal`, `Number`, `Text`, `Date`, `Time`, `DateTime`, `Duration`, `List`, `Record`, `Table`, `Function`, `Type`, `Error`).

## 8. Tipo de retorno
`nullable text`

## 9. Semantica de evaluacion
Registrada en BUILTINS como stub; su invocacion produce `Expression.Error` (`not implemented yet`).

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
Declared in `BUILTINS` (`m_eval.rs:493`) but not implemented in `invoke_builtin`; direct invocation returns `Expression.Error`.

## 16. Ejemplo basico
```powerquery
// Replacer.ReplaceText is declared in BUILTINS as a stub and raises Expression.Error at runtime.
```

## 17. Ejemplo practico
```powerquery
// Replacer.ReplaceText is declared in BUILTINS as a stub and raises Expression.Error at runtime.
```

## 18. Datos de entrada
Valores `MValue` en memoria acordes a la firma de parametros.

## 19. Resultado esperado
Expression.Error: built-in is not implemented yet

## 20. Casos limite
Consulte `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs` y `m_and_session.rs`.

## 21. Diferencias conocidas respecto a Microsoft Power Query M
Estado de compatibilidad: `UNSUPPORTED`. Declared in `BUILTINS` (`m_eval.rs:493`) but not implemented in `invoke_builtin`; direct invocation returns `Expression.Error`.

## 22. Funciones relacionadas
Consulte el [Indice de funciones M](../).

## 23. Estado de soporte
`UNSUPPORTED` (Estado de implementacion: `stub`, Validacion: `DECLARED_STUB`)

## 24. Version de introduccion
`0.1.0` (`etl-transform`)

## 25. Referencias internas a implementacion y pruebas
- Codigo fuente: `Engines/ETL/crates/etl-transform/src/m_eval.rs:493`
- Pruebas: `Engines/ETL/crates/etl-transform/tests/m_semantics_and_adversarial.rs`, `m_and_session.rs`
