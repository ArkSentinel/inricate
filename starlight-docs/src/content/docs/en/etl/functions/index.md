---
title: ETL Power Query M Function Reference
description: "Reference of 93 declared M functions in etl-transform (83 implemented/partial, 10 stubs)."
sidebar:
  label: M Functions
---

Reference of 93 declared M functions in etl-transform (83 implemented/partial, 10 stubs).

## Date/DateTime (9)

| Function | Status | Compatibility |
|---|---|---|
| [`Date.AddDays`](./date-adddays/) | `implemented` | `Available` |
| [`Date.AddMonths`](./date-addmonths/) | `implemented` | `Available` |
| [`Date.AddYears`](./date-addyears/) | `implemented` | `Available` |
| [`Date.Day`](./date-day/) | `implemented` | `Available` |
| [`Date.From`](./date-from/) | `implemented` | `Partial support` |
| [`Date.Month`](./date-month/) | `implemented` | `Available` |
| [`Date.QuarterOfYear`](./date-quarterofyear/) | `implemented` | `Available` |
| [`Date.Year`](./date-year/) | `implemented` | `Available` |
| [`DateTime.From`](./datetime-from/) | `implemented` | `Partial support` |

## List (13)

| Function | Status | Compatibility |
|---|---|---|
| [`List.Average`](./list-average/) | `implemented` | `Partial support` |
| [`List.Combine`](./list-combine/) | `implemented` | `Available` |
| [`List.Contains`](./list-contains/) | `implemented` | `Partial support` |
| [`List.Count`](./list-count/) | `implemented` | `Available` |
| [`List.Distinct`](./list-distinct/) | `implemented` | `Partial support` |
| [`List.FirstN`](./list-firstn/) | `implemented` | `Partial support` |
| [`List.Max`](./list-max/) | `implemented` | `Partial support` |
| [`List.Min`](./list-min/) | `implemented` | `Partial support` |
| [`List.Select`](./list-select/) | `implemented` | `Available` |
| [`List.Skip`](./list-skip/) | `implemented` | `Partial support` |
| [`List.Sort`](./list-sort/) | `implemented` | `Partial support` |
| [`List.Sum`](./list-sum/) | `implemented` | `Partial support` |
| [`List.Transform`](./list-transform/) | `implemented` | `Available` |

## Number/Decimal/Int64 (8)

| Function | Status | Compatibility |
|---|---|---|
| [`Decimal.From`](./decimal-from/) | `implemented` | `Partial support` |
| [`Int64.From`](./int64-from/) | `implemented` | `Partial support` |
| [`Number.Abs`](./number-abs/) | `implemented` | `Available` |
| [`Number.Ceiling`](./number-ceiling/) | `implemented` | `Available` |
| [`Number.Floor`](./number-floor/) | `implemented` | `Available` |
| [`Number.From`](./number-from/) | `implemented` | `Partial support` |
| [`Number.Mod`](./number-mod/) | `implemented` | `Partial support` |
| [`Number.Round`](./number-round/) | `implemented` | `Partial support` |

## Record (6)

| Function | Status | Compatibility |
|---|---|---|
| [`Record.Combine`](./record-combine/) | `implemented` | `Available` |
| [`Record.Field`](./record-field/) | `implemented` | `Known difference` |
| [`Record.FieldNames`](./record-fieldnames/) | `implemented` | `Available` |
| [`Record.FieldOrDefault`](./record-fieldordefault/) | `implemented` | `Available` |
| [`Record.HasFields`](./record-hasfields/) | `implemented` | `Available` |
| [`Record.SelectFields`](./record-selectfields/) | `implemented` | `Partial support` |

## Splitter/Combiner/Replacer/Error (5)

| Function | Status | Compatibility |
|---|---|---|
| [`Combiner.CombineTextByDelimiter`](./combiner-combinetextbydelimiter/) | `implemented` | `Partial support` |
| [`Error.Record`](./error-record/) | `implemented` | `Partial support` |
| [`Replacer.ReplaceText`](./replacer-replacetext/) | `stub` | `Not available` |
| [`Replacer.ReplaceValue`](./replacer-replacevalue/) | `stub` | `Not available` |
| [`Splitter.SplitTextByDelimiter`](./splitter-splittextbydelimiter/) | `implemented` | `Partial support` |

## Table (38)

| Function | Status | Compatibility |
|---|---|---|
| [`#table`](./hash-table/) | `implemented` | `Partial support` |
| [`Table.AddColumn`](./table-addcolumn/) | `implemented` | `Partial support` |
| [`Table.AddIndexColumn`](./table-addindexcolumn/) | `implemented` | `Partial support` |
| [`Table.ColumnNames`](./table-columnnames/) | `implemented` | `Available` |
| [`Table.Combine`](./table-combine/) | `implemented` | `Partial support` |
| [`Table.CombineColumns`](./table-combinecolumns/) | `stub` | `Not available` |
| [`Table.Distinct`](./table-distinct/) | `implemented` | `Partial support` |
| [`Table.DuplicateColumn`](./table-duplicatecolumn/) | `implemented` | `Partial support` |
| [`Table.ExpandListColumn`](./table-expandlistcolumn/) | `stub` | `Not available` |
| [`Table.ExpandRecordColumn`](./table-expandrecordcolumn/) | `implemented` | `Available` |
| [`Table.ExpandTableColumn`](./table-expandtablecolumn/) | `stub` | `Not available` |
| [`Table.FillDown`](./table-filldown/) | `implemented` | `Available` |
| [`Table.FillUp`](./table-fillup/) | `implemented` | `Available` |
| [`Table.FirstN`](./table-firstn/) | `implemented` | `Partial support` |
| [`Table.FromRecords`](./table-fromrecords/) | `implemented` | `Partial support` |
| [`Table.FromRows`](./table-fromrows/) | `implemented` | `Known difference` |
| [`Table.Group`](./table-group/) | `implemented` | `Partial support` |
| [`Table.Join`](./table-join/) | `partial` | `Known difference` |
| [`Table.LastN`](./table-lastn/) | `implemented` | `Partial support` |
| [`Table.NestedJoin`](./table-nestedjoin/) | `partial` | `Known difference` |
| [`Table.Pivot`](./table-pivot/) | `stub` | `Not available` |
| [`Table.PromoteHeaders`](./table-promoteheaders/) | `implemented` | `Partial support` |
| [`Table.RemoveColumns`](./table-removecolumns/) | `implemented` | `Partial support` |
| [`Table.RenameColumns`](./table-renamecolumns/) | `implemented` | `Partial support` |
| [`Table.ReorderColumns`](./table-reordercolumns/) | `implemented` | `Partial support` |
| [`Table.ReplaceErrorValues`](./table-replaceerrorvalues/) | `stub` | `Not available` |
| [`Table.ReplaceValue`](./table-replacevalue/) | `implemented` | `Partial support` |
| [`Table.RowCount`](./table-rowcount/) | `implemented` | `Available` |
| [`Table.SelectColumns`](./table-selectcolumns/) | `implemented` | `Partial support` |
| [`Table.SelectRows`](./table-selectrows/) | `implemented` | `Available` |
| [`Table.Skip`](./table-skip/) | `implemented` | `Partial support` |
| [`Table.Sort`](./table-sort/) | `implemented` | `Partial support` |
| [`Table.SplitColumn`](./table-splitcolumn/) | `stub` | `Not available` |
| [`Table.TransformColumnTypes`](./table-transformcolumntypes/) | `implemented` | `Partial support` |
| [`Table.TransformColumns`](./table-transformcolumns/) | `stub` | `Not available` |
| [`Table.Transpose`](./table-transpose/) | `stub` | `Not available` |
| [`Table.Unpivot`](./table-unpivot/) | `implemented` | `Available` |
| [`Table.UnpivotOtherColumns`](./table-unpivotothercolumns/) | `implemented` | `Available` |

## Text (14)

| Function | Status | Compatibility |
|---|---|---|
| [`Text.Combine`](./text-combine/) | `implemented` | `Available` |
| [`Text.Contains`](./text-contains/) | `implemented` | `Partial support` |
| [`Text.End`](./text-end/) | `implemented` | `Available` |
| [`Text.EndsWith`](./text-endswith/) | `implemented` | `Partial support` |
| [`Text.From`](./text-from/) | `implemented` | `Partial support` |
| [`Text.Length`](./text-length/) | `implemented` | `Available` |
| [`Text.Lower`](./text-lower/) | `implemented` | `Partial support` |
| [`Text.Range`](./text-range/) | `implemented` | `Available` |
| [`Text.Replace`](./text-replace/) | `implemented` | `Available` |
| [`Text.Split`](./text-split/) | `implemented` | `Available` |
| [`Text.Start`](./text-start/) | `implemented` | `Available` |
| [`Text.StartsWith`](./text-startswith/) | `implemented` | `Partial support` |
| [`Text.Trim`](./text-trim/) | `implemented` | `Partial support` |
| [`Text.Upper`](./text-upper/) | `implemented` | `Partial support` |
