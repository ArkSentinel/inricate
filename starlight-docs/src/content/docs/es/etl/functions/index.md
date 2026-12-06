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
| [`Date.AddDays`](./date-adddays/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Date.AddMonths`](./date-addmonths/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Date.AddYears`](./date-addyears/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Date.Day`](./date-day/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Date.From`](./date-from/) | `implemented` | `PARTIAL` |
| [`Date.Month`](./date-month/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Date.QuarterOfYear`](./date-quarterofyear/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Date.Year`](./date-year/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`DateTime.From`](./datetime-from/) | `implemented` | `PARTIAL` |

## List (13)

| Funcion | Estado | Compatibilidad |
|---|---|---|
| [`List.Average`](./list-average/) | `implemented` | `PARTIAL` |
| [`List.Combine`](./list-combine/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`List.Contains`](./list-contains/) | `implemented` | `PARTIAL` |
| [`List.Count`](./list-count/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`List.Distinct`](./list-distinct/) | `implemented` | `PARTIAL` |
| [`List.FirstN`](./list-firstn/) | `implemented` | `PARTIAL` |
| [`List.Max`](./list-max/) | `implemented` | `PARTIAL` |
| [`List.Min`](./list-min/) | `implemented` | `PARTIAL` |
| [`List.Select`](./list-select/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`List.Skip`](./list-skip/) | `implemented` | `PARTIAL` |
| [`List.Sort`](./list-sort/) | `implemented` | `PARTIAL` |
| [`List.Sum`](./list-sum/) | `implemented` | `PARTIAL` |
| [`List.Transform`](./list-transform/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |

## Number/Decimal/Int64 (8)

| Funcion | Estado | Compatibilidad |
|---|---|---|
| [`Decimal.From`](./decimal-from/) | `implemented` | `PARTIAL` |
| [`Int64.From`](./int64-from/) | `implemented` | `PARTIAL` |
| [`Number.Abs`](./number-abs/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Number.Ceiling`](./number-ceiling/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Number.Floor`](./number-floor/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Number.From`](./number-from/) | `implemented` | `PARTIAL` |
| [`Number.Mod`](./number-mod/) | `implemented` | `PARTIAL` |
| [`Number.Round`](./number-round/) | `implemented` | `PARTIAL` |

## Record (6)

| Funcion | Estado | Compatibilidad |
|---|---|---|
| [`Record.Combine`](./record-combine/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Record.Field`](./record-field/) | `implemented` | `KNOWN_DIVERGENCE` |
| [`Record.FieldNames`](./record-fieldnames/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Record.FieldOrDefault`](./record-fieldordefault/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Record.HasFields`](./record-hasfields/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Record.SelectFields`](./record-selectfields/) | `implemented` | `PARTIAL` |

## Splitter/Combiner/Replacer/Error (5)

| Funcion | Estado | Compatibilidad |
|---|---|---|
| [`Combiner.CombineTextByDelimiter`](./combiner-combinetextbydelimiter/) | `implemented` | `PARTIAL` |
| [`Error.Record`](./error-record/) | `implemented` | `PARTIAL` |
| [`Replacer.ReplaceText`](./replacer-replacetext/) | `stub` | `UNSUPPORTED` |
| [`Replacer.ReplaceValue`](./replacer-replacevalue/) | `stub` | `UNSUPPORTED` |
| [`Splitter.SplitTextByDelimiter`](./splitter-splittextbydelimiter/) | `implemented` | `PARTIAL` |

## Table (38)

| Funcion | Estado | Compatibilidad |
|---|---|---|
| [`#table`](./hash-table/) | `implemented` | `PARTIAL` |
| [`Table.AddColumn`](./table-addcolumn/) | `implemented` | `PARTIAL` |
| [`Table.AddIndexColumn`](./table-addindexcolumn/) | `implemented` | `PARTIAL` |
| [`Table.ColumnNames`](./table-columnnames/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Table.Combine`](./table-combine/) | `implemented` | `PARTIAL` |
| [`Table.CombineColumns`](./table-combinecolumns/) | `stub` | `UNSUPPORTED` |
| [`Table.Distinct`](./table-distinct/) | `implemented` | `PARTIAL` |
| [`Table.DuplicateColumn`](./table-duplicatecolumn/) | `implemented` | `PARTIAL` |
| [`Table.ExpandListColumn`](./table-expandlistcolumn/) | `stub` | `UNSUPPORTED` |
| [`Table.ExpandRecordColumn`](./table-expandrecordcolumn/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Table.ExpandTableColumn`](./table-expandtablecolumn/) | `stub` | `UNSUPPORTED` |
| [`Table.FillDown`](./table-filldown/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Table.FillUp`](./table-fillup/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Table.FirstN`](./table-firstn/) | `implemented` | `PARTIAL` |
| [`Table.FromRecords`](./table-fromrecords/) | `implemented` | `PARTIAL` |
| [`Table.FromRows`](./table-fromrows/) | `implemented` | `KNOWN_DIVERGENCE` |
| [`Table.Group`](./table-group/) | `implemented` | `PARTIAL` |
| [`Table.Join`](./table-join/) | `partial` | `KNOWN_DIVERGENCE` |
| [`Table.LastN`](./table-lastn/) | `implemented` | `PARTIAL` |
| [`Table.NestedJoin`](./table-nestedjoin/) | `partial` | `KNOWN_DIVERGENCE` |
| [`Table.Pivot`](./table-pivot/) | `stub` | `UNSUPPORTED` |
| [`Table.PromoteHeaders`](./table-promoteheaders/) | `implemented` | `PARTIAL` |
| [`Table.RemoveColumns`](./table-removecolumns/) | `implemented` | `PARTIAL` |
| [`Table.RenameColumns`](./table-renamecolumns/) | `implemented` | `PARTIAL` |
| [`Table.ReorderColumns`](./table-reordercolumns/) | `implemented` | `PARTIAL` |
| [`Table.ReplaceErrorValues`](./table-replaceerrorvalues/) | `stub` | `UNSUPPORTED` |
| [`Table.ReplaceValue`](./table-replacevalue/) | `implemented` | `PARTIAL` |
| [`Table.RowCount`](./table-rowcount/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Table.SelectColumns`](./table-selectcolumns/) | `implemented` | `PARTIAL` |
| [`Table.SelectRows`](./table-selectrows/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Table.Skip`](./table-skip/) | `implemented` | `PARTIAL` |
| [`Table.Sort`](./table-sort/) | `implemented` | `PARTIAL` |
| [`Table.SplitColumn`](./table-splitcolumn/) | `stub` | `UNSUPPORTED` |
| [`Table.TransformColumnTypes`](./table-transformcolumntypes/) | `implemented` | `PARTIAL` |
| [`Table.TransformColumns`](./table-transformcolumns/) | `stub` | `UNSUPPORTED` |
| [`Table.Transpose`](./table-transpose/) | `stub` | `UNSUPPORTED` |
| [`Table.Unpivot`](./table-unpivot/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Table.UnpivotOtherColumns`](./table-unpivotothercolumns/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |

## Text (14)

| Funcion | Estado | Compatibilidad |
|---|---|---|
| [`Text.Combine`](./text-combine/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Text.Contains`](./text-contains/) | `implemented` | `PARTIAL` |
| [`Text.End`](./text-end/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Text.EndsWith`](./text-endswith/) | `implemented` | `PARTIAL` |
| [`Text.From`](./text-from/) | `implemented` | `PARTIAL` |
| [`Text.Length`](./text-length/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Text.Lower`](./text-lower/) | `implemented` | `PARTIAL` |
| [`Text.Range`](./text-range/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Text.Replace`](./text-replace/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Text.Split`](./text-split/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Text.Start`](./text-start/) | `implemented` | `SUPPORTED_LOCAL_ONLY` |
| [`Text.StartsWith`](./text-startswith/) | `implemented` | `PARTIAL` |
| [`Text.Trim`](./text-trim/) | `implemented` | `PARTIAL` |
| [`Text.Upper`](./text-upper/) | `implemented` | `PARTIAL` |
