---
title: "Compatibilidad de Power Query M"
description: "Qué funciones M puedes usar en Decode BI, qué significan las etiquetas y qué diferencias debes conocer."
sidebar:
  label: "Compatibilidad M"
---

Decode BI incluye un evaluador local de un subconjunto de **Power Query M** para preparar y transformar datos sin salir de la app. Esta guía explica qué puedes esperar y qué límites conviene conocer.

## Qué significan las etiquetas

| Etiqueta | Qué significa para ti |
|---|---|
| **Disponible** | Puedes usar la función en tus consultas de preparación de datos. |
| **Soporte parcial** | Funciona en los casos habituales; algunos argumentos opcionales o variantes avanzadas pueden ignorarse o no estar disponibles. |
| **Diferencia conocida** | Funciona, pero en algún caso concreto se comporta de forma distinta a Power Query M. La ficha de la función lo explica. |
| **No disponible** | La función aún no está implementada; devuelve un error si se invoca. |

Hay **93 funciones M** declaradas: la mayoría están disponibles para el trabajo diario (tablas, listas, texto, números, fechas y registros) y un grupo pequeño queda fuera o tiene diferencias documentadas.

## Diferencias que conviene conocer

| Función / caso | Qué ocurre en Decode BI | Qué hacer |
|---|---|---|
| `Table.FromRows` | Espera primero las columnas y después las filas (igual que `#table`) | Revisa el orden de los argumentos o usa `#table` |
| `Table.Join` | Solo distingue `Inner`, `LeftOuter`, `RightOuter` y `FullOuter`; los tipos `Semi`/`Anti` se comportan como `Inner` | Usa un filtro previo si necesitas semi/anti |
| `Table.NestedJoin` | Aplana las columnas de la tabla derecha en vez de crear una columna de tabla anidada | Usa `Table.Join` o prepara las columnas antes |
| `Record.Field` con campo inexistente | Devuelve un error en lugar de un valor capturable con `try … otherwise` | Comprueba que el campo exista antes de acceder |
| `Number.Round` | Redondea el 0,5 alejándose de cero; ignora el modo de redondeo opcional | Si necesitas redondeo bancario, ajusta el cálculo |
| `Table.ReplaceValue` | Acepta el cuarto argumento pero compara valores de forma simple | Prueba primero con una muestra |
| `Text.Range` | Ajusta desplazamientos fuera de rango en vez de lanzar un error | Revisa el resultado si el texto puede ser corto |
| `Table.Distinct`, `Table.Group`, `Table.Join` | Comparan claves como texto formateado, no con igualdad estructural exacta | Revisa tipos mixtos o decimales antes de agrupar |

## Funciones aún no disponibles

Estas funciones de la lista estándar todavía no están implementadas o no se pueden usar directamente en consultas M:

`Table.TransformColumns`, `Table.ReplaceErrorValues`, `Table.SplitColumn`, `Table.CombineColumns`, `Table.ExpandTableColumn`, `Table.ExpandListColumn`, `Table.Pivot`, `Table.Transpose`, `Replacer.ReplaceValue`, `Replacer.ReplaceText`.

Varias de ellas sí están disponibles como pasos del **editor visual de preparación de datos** (por ejemplo, dividir/expandir columnas, pivotar o transponer). Si necesitas una función no disponible, puedes plantear una alternativa con los pasos visuales o consultar con soporte.

## Construcciones no soportadas

- `try … catch` (la captura de errores con `catch` no está disponible).
- Acceso a una fila de tabla por clave `tabla{[Clave = 1]}`.
- Proyección de columnas `tabla[[A], [B]]`; usa **Seleccionar columnas** o `Table.SelectColumns`.
- Literales con `#datetimezone(...)` y `#binary(...)`.

> **Nota de transparencia:** Decode BI no está certificado por Microsoft ni afiliado a Power Query. Las referencias a Power Query M solo describen el lenguaje de fórmulas admitido.
