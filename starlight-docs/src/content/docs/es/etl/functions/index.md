---
title: Referencia de funciones Power Query M de ETL
description: "Referencia de 93 funciones M declaradas en etl-transform (83 implementadas/parciales, 10 stubs)."
sidebar:
  label: Funciones M
---

Referencia de 93 funciones M declaradas en etl-transform (83 implementadas/parciales, 10 stubs).

## Date/DateTime (9)

| Funcion | Estado | Compatibilidad |
|---|---|---|
| [`Date.AddDays`](./date-adddays/) | `implemented` | `Disponible` |
| [`Date.AddMonths`](./date-addmonths/) | `implemented` | `Disponible` |
| [`Date.AddYears`](./date-addyears/) | `implemented` | `Disponible` |
| [`Date.Day`](./date-day/) | `implemented` | `Disponible` |
| [`Date.From`](./date-from/) | `implemented` | `Soporte parcial` |
| [`Date.Month`](./date-month/) | `implemented` | `Disponible` |
| [`Date.QuarterOfYear`](./date-quarterofyear/) | `implemented` | `Disponible` |
| [`Date.Year`](./date-year/) | `implemented` | `Disponible` |
| [`DateTime.From`](./datetime-from/) | `implemented` | `Soporte parcial` |

## List (13)

| Funcion | Estado | Compatibilidad |
|---|---|---|
| [`List.Average`](./list-average/) | `implemented` | `Soporte parcial` |
| [`List.Combine`](./list-combine/) | `implemented` | `Disponible` |
| [`List.Contains`](./list-contains/) | `implemented` | `Soporte parcial` |
| [`List.Count`](./list-count/) | `implemented` | `Disponible` |
| [`List.Distinct`](./list-distinct/) | `implemented` | `Soporte parcial` |
| [`List.FirstN`](./list-firstn/) | `implemented` | `Soporte parcial` |
| [`List.Max`](./list-max/) | `implemented` | `Soporte parcial` |
| [`List.Min`](./list-min/) | `implemented` | `Soporte parcial` |
| [`List.Select`](./list-select/) | `implemented` | `Disponible` |
| [`List.Skip`](./list-skip/) | `implemented` | `Soporte parcial` |
| [`List.Sort`](./list-sort/) | `implemented` | `Soporte parcial` |
| [`List.Sum`](./list-sum/) | `implemented` | `Soporte parcial` |
| [`List.Transform`](./list-transform/) | `implemented` | `Disponible` |

## Number/Decimal/Int64 (8)

| Funcion | Estado | Compatibilidad |
|---|---|---|
| [`Decimal.From`](./decimal-from/) | `implemented` | `Soporte parcial` |
| [`Int64.From`](./int64-from/) | `implemented` | `Soporte parcial` |
| [`Number.Abs`](./number-abs/) | `implemented` | `Disponible` |
| [`Number.Ceiling`](./number-ceiling/) | `implemented` | `Disponible` |
| [`Number.Floor`](./number-floor/) | `implemented` | `Disponible` |
| [`Number.From`](./number-from/) | `implemented` | `Soporte parcial` |
| [`Number.Mod`](./number-mod/) | `implemented` | `Soporte parcial` |
| [`Number.Round`](./number-round/) | `implemented` | `Soporte parcial` |

## Record (6)

| Funcion | Estado | Compatibilidad |
|---|---|---|
| [`Record.Combine`](./record-combine/) | `implemented` | `Disponible` |
| [`Record.Field`](./record-field/) | `implemented` | `Diferencia conocida` |
| [`Record.FieldNames`](./record-fieldnames/) | `implemented` | `Disponible` |
| [`Record.FieldOrDefault`](./record-fieldordefault/) | `implemented` | `Disponible` |
| [`Record.HasFields`](./record-hasfields/) | `implemented` | `Disponible` |
| [`Record.SelectFields`](./record-selectfields/) | `implemented` | `Soporte parcial` |

## Splitter/Combiner/Replacer/Error (5)

| Funcion | Estado | Compatibilidad |
|---|---|---|
| [`Combiner.CombineTextByDelimiter`](./combiner-combinetextbydelimiter/) | `implemented` | `Soporte parcial` |
| [`Error.Record`](./error-record/) | `implemented` | `Soporte parcial` |
| [`Replacer.ReplaceText`](./replacer-replacetext/) | `stub` | `No disponible` |
| [`Replacer.ReplaceValue`](./replacer-replacevalue/) | `stub` | `No disponible` |
| [`Splitter.SplitTextByDelimiter`](./splitter-splittextbydelimiter/) | `implemented` | `Soporte parcial` |

## Table (38)

| Funcion | Estado | Compatibilidad |
|---|---|---|
| [`#table`](./hash-table/) | `implemented` | `Soporte parcial` |
| [`Table.AddColumn`](./table-addcolumn/) | `implemented` | `Soporte parcial` |
| [`Table.AddIndexColumn`](./table-addindexcolumn/) | `implemented` | `Soporte parcial` |
| [`Table.ColumnNames`](./table-columnnames/) | `implemented` | `Disponible` |
| [`Table.Combine`](./table-combine/) | `implemented` | `Soporte parcial` |
| [`Table.CombineColumns`](./table-combinecolumns/) | `stub` | `No disponible` |
| [`Table.Distinct`](./table-distinct/) | `implemented` | `Soporte parcial` |
| [`Table.DuplicateColumn`](./table-duplicatecolumn/) | `implemented` | `Soporte parcial` |
| [`Table.ExpandListColumn`](./table-expandlistcolumn/) | `stub` | `No disponible` |
| [`Table.ExpandRecordColumn`](./table-expandrecordcolumn/) | `implemented` | `Disponible` |
| [`Table.ExpandTableColumn`](./table-expandtablecolumn/) | `stub` | `No disponible` |
| [`Table.FillDown`](./table-filldown/) | `implemented` | `Disponible` |
| [`Table.FillUp`](./table-fillup/) | `implemented` | `Disponible` |
| [`Table.FirstN`](./table-firstn/) | `implemented` | `Soporte parcial` |
| [`Table.FromRecords`](./table-fromrecords/) | `implemented` | `Soporte parcial` |
| [`Table.FromRows`](./table-fromrows/) | `implemented` | `Diferencia conocida` |
| [`Table.Group`](./table-group/) | `implemented` | `Soporte parcial` |
| [`Table.Join`](./table-join/) | `partial` | `Diferencia conocida` |
| [`Table.LastN`](./table-lastn/) | `implemented` | `Soporte parcial` |
| [`Table.NestedJoin`](./table-nestedjoin/) | `partial` | `Diferencia conocida` |
| [`Table.Pivot`](./table-pivot/) | `stub` | `No disponible` |
| [`Table.PromoteHeaders`](./table-promoteheaders/) | `implemented` | `Soporte parcial` |
| [`Table.RemoveColumns`](./table-removecolumns/) | `implemented` | `Soporte parcial` |
| [`Table.RenameColumns`](./table-renamecolumns/) | `implemented` | `Soporte parcial` |
| [`Table.ReorderColumns`](./table-reordercolumns/) | `implemented` | `Soporte parcial` |
| [`Table.ReplaceErrorValues`](./table-replaceerrorvalues/) | `stub` | `No disponible` |
| [`Table.ReplaceValue`](./table-replacevalue/) | `implemented` | `Soporte parcial` |
| [`Table.RowCount`](./table-rowcount/) | `implemented` | `Disponible` |
| [`Table.SelectColumns`](./table-selectcolumns/) | `implemented` | `Soporte parcial` |
| [`Table.SelectRows`](./table-selectrows/) | `implemented` | `Disponible` |
| [`Table.Skip`](./table-skip/) | `implemented` | `Soporte parcial` |
| [`Table.Sort`](./table-sort/) | `implemented` | `Soporte parcial` |
| [`Table.SplitColumn`](./table-splitcolumn/) | `stub` | `No disponible` |
| [`Table.TransformColumnTypes`](./table-transformcolumntypes/) | `implemented` | `Soporte parcial` |
| [`Table.TransformColumns`](./table-transformcolumns/) | `stub` | `No disponible` |
| [`Table.Transpose`](./table-transpose/) | `stub` | `No disponible` |
| [`Table.Unpivot`](./table-unpivot/) | `implemented` | `Disponible` |
| [`Table.UnpivotOtherColumns`](./table-unpivotothercolumns/) | `implemented` | `Disponible` |

## Text (14)

| Funcion | Estado | Compatibilidad |
|---|---|---|
| [`Text.Combine`](./text-combine/) | `implemented` | `Disponible` |
| [`Text.Contains`](./text-contains/) | `implemented` | `Soporte parcial` |
| [`Text.End`](./text-end/) | `implemented` | `Disponible` |
| [`Text.EndsWith`](./text-endswith/) | `implemented` | `Soporte parcial` |
| [`Text.From`](./text-from/) | `implemented` | `Soporte parcial` |
| [`Text.Length`](./text-length/) | `implemented` | `Disponible` |
| [`Text.Lower`](./text-lower/) | `implemented` | `Soporte parcial` |
| [`Text.Range`](./text-range/) | `implemented` | `Disponible` |
| [`Text.Replace`](./text-replace/) | `implemented` | `Disponible` |
| [`Text.Split`](./text-split/) | `implemented` | `Disponible` |
| [`Text.Start`](./text-start/) | `implemented` | `Disponible` |
| [`Text.StartsWith`](./text-startswith/) | `implemented` | `Soporte parcial` |
| [`Text.Trim`](./text-trim/) | `implemented` | `Soporte parcial` |
| [`Text.Upper`](./text-upper/) | `implemented` | `Soporte parcial` |
