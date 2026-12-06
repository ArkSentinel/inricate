---
title: Referencia de funciones DAX de Ravel
description: "Referencia completa de 352 funciones DAX implementadas y extensiones de Ravel."
sidebar:
  label: Funciones
---

Referencia completa de 352 funciones DAX implementadas y extensiones de Ravel.

## Aggregation & Statistical (43)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`AVERAGE`](./average/) | `AVERAGE(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`AVERAGEA`](./averagea/) | `AVERAGEA(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`AVERAGEX`](./averagex/) | `AVERAGEX(Table, Expression)` | `SUPPORTED_VERIFIED` |
| [`CONCATENATEX`](./concatenatex/) | `CONCATENATEX(Table, Expression[, Delimiter][, OrderExpr, Order...])` | `SUPPORTED_VERIFIED` |
| [`CORREL`](./correl/) | `CORREL(Table[X], Table[Y])` | `RAVEL_EXTENSION` |
| [`COUNT`](./count/) | `COUNT(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`COUNTA`](./counta/) | `COUNTA(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`COUNTAX`](./countax/) | `COUNTAX(Table, Expression)` | `SUPPORTED_VERIFIED` |
| [`COUNTBLANK`](./countblank/) | `COUNTBLANK(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`COUNTROWS`](./countrows/) | `COUNTROWS(Table)` | `SUPPORTED_VERIFIED` |
| [`COUNTX`](./countx/) | `COUNTX(Table, Expression)` | `SUPPORTED_VERIFIED` |
| [`DISTINCTCOUNT`](./distinctcount/) | `DISTINCTCOUNT(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`DISTINCTCOUNTNOBLANK`](./distinctcountnoblank/) | `DISTINCTCOUNTNOBLANK(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`FIRSTNONBLANK`](./firstnonblank/) | `FIRSTNONBLANK(Column, Expression)` | `SUPPORTED_LOCAL_ONLY` |
| [`FIRSTNONBLANKVALUE`](./firstnonblankvalue/) | `FIRSTNONBLANKVALUE(Column, Expression)` | `SUPPORTED_LOCAL_ONLY` |
| [`GEOMEAN`](./geomean/) | `GEOMEAN(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`GEOMEANX`](./geomeanx/) | `GEOMEANX(Table, Expression)` | `SUPPORTED_VERIFIED` |
| [`HARMEAN`](./harmean/) | `HARMEAN(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`HARMEANX`](./harmeanx/) | `HARMEANX(Table, Expression)` | `SUPPORTED_VERIFIED` |
| [`LASTNONBLANK`](./lastnonblank/) | `LASTNONBLANK(Column, Expression)` | `SUPPORTED_LOCAL_ONLY` |
| [`LASTNONBLANKVALUE`](./lastnonblankvalue/) | `LASTNONBLANKVALUE(Column, Expression)` | `SUPPORTED_LOCAL_ONLY` |
| [`MAX`](./max/) | `MAX(Table[Column]) or MAX(n1, ...)` | `SUPPORTED_VERIFIED` |
| [`MAXA`](./maxa/) | `MAXA(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`MAXX`](./maxx/) | `MAXX(Table, Expression)` | `SUPPORTED_VERIFIED` |
| [`MEDIAN`](./median/) | `MEDIAN(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`MEDIANX`](./medianx/) | `MEDIANX(Table, Expression)` | `SUPPORTED_VERIFIED` |
| [`MIN`](./min/) | `MIN(Table[Column]) or MIN(n1, ...)` | `SUPPORTED_VERIFIED` |
| [`MINA`](./mina/) | `MINA(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`MINX`](./minx/) | `MINX(Table, Expression)` | `SUPPORTED_VERIFIED` |
| [`PERCENTILE.EXC`](./percentile-exc/) | `PERCENTILE.EXC(Table[Column], k)` | `SUPPORTED_VERIFIED` |
| [`PERCENTILE.INC`](./percentile-inc/) | `PERCENTILE.INC(Table[Column], k)` | `SUPPORTED_VERIFIED` |
| [`PRODUCT`](./product/) | `PRODUCT(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`PRODUCTX`](./productx/) | `PRODUCTX(Table, Expression)` | `SUPPORTED_VERIFIED` |
| [`STDEV.P`](./stdev-p/) | `STDEV.P(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`STDEV.S`](./stdev-s/) | `STDEV.S(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`STDEVX.P`](./stdevx-p/) | `STDEVX.P(Table, Expression)` | `SUPPORTED_VERIFIED` |
| [`STDEVX.S`](./stdevx-s/) | `STDEVX.S(Table, Expression)` | `SUPPORTED_VERIFIED` |
| [`SUM`](./sum/) | `SUM(Table[Column]) or SUM(n1, ...)` | `SUPPORTED_VERIFIED` |
| [`SUMX`](./sumx/) | `SUMX(Table, Expression)` | `SUPPORTED_VERIFIED` |
| [`VAR.P`](./var-p/) | `VAR.P(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`VAR.S`](./var-s/) | `VAR.S(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`VARX.P`](./varx-p/) | `VARX.P(Table, Expression)` | `SUPPORTED_VERIFIED` |
| [`VARX.S`](./varx-s/) | `VARX.S(Table, Expression)` | `SUPPORTED_VERIFIED` |

## Calculation Groups (4)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`ISSELECTEDMEASURE`](./isselectedmeasure/) | `ISSELECTEDMEASURE(M1, ...)` | `SUPPORTED_LOCAL_ONLY` |
| [`SELECTEDMEASURE`](./selectedmeasure/) | `SELECTEDMEASURE()` | `SUPPORTED_LOCAL_ONLY` |
| [`SELECTEDMEASUREFORMATSTRING`](./selectedmeasureformatstring/) | `SELECTEDMEASUREFORMATSTRING()` | `SUPPORTED_LOCAL_ONLY` |
| [`SELECTEDMEASURENAME`](./selectedmeasurename/) | `SELECTEDMEASURENAME()` | `SUPPORTED_LOCAL_ONLY` |

## Conversion (3)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`CONVERT`](./convert/) | `CONVERT(Expression, Datatype)` | `KNOWN_DIVERGENCE` |
| [`CURRENCY`](./currency/) | `CURRENCY(Value)` | `SUPPORTED_LOCAL_ONLY` |
| [`VALUE`](./value/) | `VALUE(Text)` | `KNOWN_DIVERGENCE` |

## Date & Time (26)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`DATE`](./date/) | `DATE(Year, Month, Day)` | `SUPPORTED_VERIFIED` |
| [`DATEDIFF`](./datediff/) | `DATEDIFF(Date1, Date2, Interval)` | `SUPPORTED_VERIFIED` |
| [`DATETRUNC`](./datetrunc/) | `DATETRUNC(Date, Granularity)` | `SUPPORTED_LOCAL_ONLY` |
| [`DATEVALUE`](./datevalue/) | `DATEVALUE(DateText)` | `KNOWN_DIVERGENCE` |
| [`DAY`](./day/) | `DAY(Date)` | `SUPPORTED_VERIFIED` |
| [`EDATE`](./edate/) | `EDATE(StartDate, Months)` | `SUPPORTED_VERIFIED` |
| [`EOMONTH`](./eomonth/) | `EOMONTH(StartDate, Months)` | `SUPPORTED_VERIFIED` |
| [`HOUR`](./hour/) | `HOUR(DateTime)` | `KNOWN_DIVERGENCE` |
| [`MINUTE`](./minute/) | `MINUTE(DateTime)` | `KNOWN_DIVERGENCE` |
| [`MONTH`](./month/) | `MONTH(Date)` | `SUPPORTED_VERIFIED` |
| [`NETWORKDAYS`](./networkdays/) | `NETWORKDAYS(StartDate, EndDate[, Weekend][, Holidays])` | `SUPPORTED_VERIFIED` |
| [`NETWORKDAYS.INTL`](./networkdays-intl/) | `NETWORKDAYS.INTL(StartDate, EndDate[, Weekend][, Holidays])` | `SUPPORTED_VERIFIED` |
| [`NOW`](./now/) | `NOW()` | `KNOWN_DIVERGENCE` |
| [`QUARTER`](./quarter/) | `QUARTER(Date)` | `SUPPORTED_VERIFIED` |
| [`SECOND`](./second/) | `SECOND(DateTime)` | `KNOWN_DIVERGENCE` |
| [`TIME`](./time/) | `TIME(Hour, Minute, Second)` | `SUPPORTED_VERIFIED` |
| [`TIMEVALUE`](./timevalue/) | `TIMEVALUE(TimeText)` | `KNOWN_DIVERGENCE` |
| [`TODAY`](./today/) | `TODAY()` | `KNOWN_DIVERGENCE` |
| [`UTCNOW`](./utcnow/) | `UTCNOW()` | `KNOWN_DIVERGENCE` |
| [`UTCTODAY`](./utctoday/) | `UTCTODAY()` | `KNOWN_DIVERGENCE` |
| [`WEEKDAY`](./weekday/) | `WEEKDAY(Date[, ReturnType])` | `SUPPORTED_VERIFIED` |
| [`WEEKNUM`](./weeknum/) | `WEEKNUM(Date[, ReturnType])` | `SUPPORTED_VERIFIED` |
| [`WORKDAY`](./workday/) | `WORKDAY(StartDate, Days[, Weekend][, Holidays])` | `SUPPORTED_LOCAL_ONLY` |
| [`WORKDAY.INTL`](./workday-intl/) | `WORKDAY.INTL(StartDate, Days[, Weekend][, Holidays])` | `SUPPORTED_LOCAL_ONLY` |
| [`YEAR`](./year/) | `YEAR(Date)` | `SUPPORTED_VERIFIED` |
| [`YEARFRAC`](./yearfrac/) | `YEARFRAC(StartDate, EndDate[, Basis])` | `SUPPORTED_VERIFIED` |

## Filter & Context (22)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`ALL`](./all/) | `ALL([Table | Column, ...])` | `SUPPORTED_VERIFIED` |
| [`ALLCROSSFILTERED`](./allcrossfiltered/) | `ALLCROSSFILTERED(Table)` | `PARTIAL` |
| [`ALLEXCEPT`](./allexcept/) | `ALLEXCEPT(Table, Column1, ...)` | `SUPPORTED_VERIFIED` |
| [`ALLNOBLANKROW`](./allnoblankrow/) | `ALLNOBLANKROW(Table | Column)` | `SUPPORTED_LOCAL_ONLY` |
| [`ALLSELECTED`](./allselected/) | `ALLSELECTED([Table | Column, ...])` | `KNOWN_DIVERGENCE` |
| [`CALCULATE`](./calculate/) | `CALCULATE(Expression[, Filter1, ...])` | `SUPPORTED_VERIFIED` |
| [`CALCULATETABLE`](./calculatetable/) | `CALCULATETABLE(Table[, Filter1, ...])` | `SUPPORTED_VERIFIED` |
| [`DISTINCT`](./distinct/) | `DISTINCT(Table | Column)` | `SUPPORTED_VERIFIED` |
| [`EARLIER`](./earlier/) | `EARLIER(Column[, Number])` | `SUPPORTED_LOCAL_ONLY` |
| [`EARLIEST`](./earliest/) | `EARLIEST(Column)` | `SUPPORTED_LOCAL_ONLY` |
| [`FILTERS`](./filters/) | `FILTERS(Column)` | `SUPPORTED_LOCAL_ONLY` |
| [`HASONEFILTER`](./hasonefilter/) | `HASONEFILTER(Column)` | `SUPPORTED_LOCAL_ONLY` |
| [`HASONEVALUE`](./hasonevalue/) | `HASONEVALUE(Column)` | `SUPPORTED_VERIFIED` |
| [`ISCROSSFILTERED`](./iscrossfiltered/) | `ISCROSSFILTERED(Table | Column)` | `SUPPORTED_VERIFIED` |
| [`ISFILTERED`](./isfiltered/) | `ISFILTERED(Table | Column)` | `SUPPORTED_VERIFIED` |
| [`ISINSCOPE`](./isinscope/) | `ISINSCOPE(Column)` | `SUPPORTED_LOCAL_ONLY` |
| [`ISSUBTOTAL`](./issubtotal/) | `ISSUBTOTAL(Column)` | `SUPPORTED_LOCAL_ONLY` |
| [`KEEPFILTERS`](./keepfilters/) | `KEEPFILTERS(Filter)` | `SUPPORTED_VERIFIED` |
| [`REMOVEFILTERS`](./removefilters/) | `REMOVEFILTERS([Table | Column, ...])` | `SUPPORTED_VERIFIED` |
| [`SELECTEDVALUE`](./selectedvalue/) | `SELECTEDVALUE(Column[, AlternateResult])` | `SUPPORTED_VERIFIED` |
| [`TREATAS`](./treatas/) | `TREATAS(Table, TargetColumn1, ...)` | `SUPPORTED_LOCAL_ONLY` |
| [`VALUES`](./values/) | `VALUES(Table | Column)` | `SUPPORTED_VERIFIED` |

## Financial (53)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`ACCRINT`](./accrint/) | `ACCRINT(Issue, FirstInterest, Settlement, Rate, Par, Frequency[, Basis][, CalcMethod])` | `SUPPORTED_LOCAL_ONLY` |
| [`ACCRINTM`](./accrintm/) | `ACCRINTM(Issue, Settlement, Rate, Par[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`AMORDEGRC`](./amordegrc/) | `AMORDEGRC(Cost, DatePurchased, FirstPeriod, Salvage, Period, Rate[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`AMORLINC`](./amorlinc/) | `AMORLINC(Cost, DatePurchased, FirstPeriod, Salvage, Period, Rate[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`COUPDAYBS`](./coupdaybs/) | `COUPDAYBS(Settlement, Maturity, Frequency[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`COUPDAYS`](./coupdays/) | `COUPDAYS(Settlement, Maturity, Frequency[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`COUPDAYSNC`](./coupdaysnc/) | `COUPDAYSNC(Settlement, Maturity, Frequency[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`COUPNCD`](./coupncd/) | `COUPNCD(Settlement, Maturity, Frequency[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`COUPNUM`](./coupnum/) | `COUPNUM(Settlement, Maturity, Frequency[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`COUPPCD`](./couppcd/) | `COUPPCD(Settlement, Maturity, Frequency[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`CUMIPMT`](./cumipmt/) | `CUMIPMT(Rate, Nper, Pv, StartPeriod, EndPeriod, Type)` | `SUPPORTED_LOCAL_ONLY` |
| [`CUMPRINC`](./cumprinc/) | `CUMPRINC(Rate, Nper, Pv, StartPeriod, EndPeriod, Type)` | `SUPPORTED_LOCAL_ONLY` |
| [`DB`](./db/) | `DB(Cost, Salvage, Life, Period[, Month])` | `SUPPORTED_LOCAL_ONLY` |
| [`DDB`](./ddb/) | `DDB(Cost, Salvage, Life, Period[, Factor])` | `SUPPORTED_LOCAL_ONLY` |
| [`DISC`](./disc/) | `DISC(Settlement, Maturity, Pr, Redemption[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`DOLLARDE`](./dollarde/) | `DOLLARDE(FractionalDollar, Fraction)` | `SUPPORTED_LOCAL_ONLY` |
| [`DOLLARFR`](./dollarfr/) | `DOLLARFR(DecimalDollar, Fraction)` | `SUPPORTED_LOCAL_ONLY` |
| [`DURATION`](./duration/) | `DURATION(Settlement, Maturity, Coupon, Yld, Frequency[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`EFFECT`](./effect/) | `EFFECT(NominalRate, Npery)` | `SUPPORTED_LOCAL_ONLY` |
| [`FV`](./fv/) | `FV(Rate, Nper, Pmt[, Pv][, Type])` | `SUPPORTED_LOCAL_ONLY` |
| [`INTRATE`](./intrate/) | `INTRATE(Settlement, Maturity, Investment, Redemption[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`IPMT`](./ipmt/) | `IPMT(Rate, Per, Nper, Pv[, Fv][, Type])` | `SUPPORTED_LOCAL_ONLY` |
| [`IRR`](./irr/) | `IRR(Table, Values[, Guess])` | `RAVEL_EXTENSION` |
| [`ISPMT`](./ispmt/) | `ISPMT(Rate, Per, Nper, Pv)` | `SUPPORTED_LOCAL_ONLY` |
| [`MDURATION`](./mduration/) | `MDURATION(Settlement, Maturity, Coupon, Yld, Frequency[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`NOMINAL`](./nominal/) | `NOMINAL(EffectRate, Npery)` | `SUPPORTED_LOCAL_ONLY` |
| [`NPER`](./nper/) | `NPER(Rate, Pmt, Pv[, Fv][, Type])` | `SUPPORTED_LOCAL_ONLY` |
| [`NPV`](./npv/) | `NPV(Table, Values, Rate)` | `RAVEL_EXTENSION` |
| [`ODDFPRICE`](./oddfprice/) | `ODDFPRICE(Settlement, Maturity, Issue, FirstCoupon, Rate, Yld, Redemption, Frequency[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`ODDFYIELD`](./oddfyield/) | `ODDFYIELD(Settlement, Maturity, Issue, FirstCoupon, Rate, Pr, Redemption, Frequency[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`ODDLPRICE`](./oddlprice/) | `ODDLPRICE(Settlement, Maturity, LastInterest, Rate, Yld, Redemption, Frequency[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`ODDLYIELD`](./oddlyield/) | `ODDLYIELD(Settlement, Maturity, LastInterest, Rate, Pr, Redemption, Frequency[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`PDURATION`](./pduration/) | `PDURATION(Rate, Pv, Fv)` | `SUPPORTED_LOCAL_ONLY` |
| [`PMT`](./pmt/) | `PMT(Rate, Nper, Pv[, Fv][, Type])` | `SUPPORTED_LOCAL_ONLY` |
| [`PPMT`](./ppmt/) | `PPMT(Rate, Per, Nper, Pv[, Fv][, Type])` | `SUPPORTED_LOCAL_ONLY` |
| [`PRICE`](./price/) | `PRICE(Settlement, Maturity, Rate, Yld, Redemption, Frequency[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`PRICEDISC`](./pricedisc/) | `PRICEDISC(Settlement, Maturity, Discount, Redemption[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`PRICEMAT`](./pricemat/) | `PRICEMAT(Settlement, Maturity, Issue, Rate, Yld[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`PV`](./pv/) | `PV(Rate, Nper, Pmt[, Fv][, Type])` | `SUPPORTED_LOCAL_ONLY` |
| [`RATE`](./rate/) | `RATE(Nper, Pmt, Pv[, Fv][, Type][, Guess])` | `SUPPORTED_LOCAL_ONLY` |
| [`RECEIVED`](./received/) | `RECEIVED(Settlement, Maturity, Investment, Discount[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`RRI`](./rri/) | `RRI(Nper, Pv, Fv)` | `SUPPORTED_LOCAL_ONLY` |
| [`SLN`](./sln/) | `SLN(Cost, Salvage, Life)` | `SUPPORTED_LOCAL_ONLY` |
| [`SYD`](./syd/) | `SYD(Cost, Salvage, Life, Per)` | `SUPPORTED_LOCAL_ONLY` |
| [`TBILLEQ`](./tbilleq/) | `TBILLEQ(Settlement, Maturity, Discount)` | `SUPPORTED_LOCAL_ONLY` |
| [`TBILLPRICE`](./tbillprice/) | `TBILLPRICE(Settlement, Maturity, Discount)` | `SUPPORTED_LOCAL_ONLY` |
| [`TBILLYIELD`](./tbillyield/) | `TBILLYIELD(Settlement, Maturity, Pr)` | `SUPPORTED_LOCAL_ONLY` |
| [`VDB`](./vdb/) | `VDB(Cost, Salvage, Life, StartPeriod, EndPeriod[, Factor][, NoSwitch])` | `SUPPORTED_LOCAL_ONLY` |
| [`XIRR`](./xirr/) | `XIRR(Table, Values, Dates[, Guess][, AltResult])` | `SUPPORTED_LOCAL_ONLY` |
| [`XNPV`](./xnpv/) | `XNPV(Table, Values, Dates, Rate)` | `SUPPORTED_LOCAL_ONLY` |
| [`YIELD`](./yield/) | `YIELD(Settlement, Maturity, Rate, Pr, Redemption, Frequency[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`YIELDDISC`](./yielddisc/) | `YIELDDISC(Settlement, Maturity, Pr, Redemption[, Basis])` | `SUPPORTED_LOCAL_ONLY` |
| [`YIELDMAT`](./yieldmat/) | `YIELDMAT(Settlement, Maturity, Issue, Rate, Pr[, Basis])` | `SUPPORTED_LOCAL_ONLY` |

## Hierarchies (5)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`PATH`](./path/) | `PATH(IdColumn, ParentColumn)` | `SUPPORTED_LOCAL_ONLY` |
| [`PATHCONTAINS`](./pathcontains/) | `PATHCONTAINS(Path, Item)` | `SUPPORTED_LOCAL_ONLY` |
| [`PATHITEM`](./pathitem/) | `PATHITEM(Path, Position[, Type])` | `SUPPORTED_LOCAL_ONLY` |
| [`PATHITEMREVERSE`](./pathitemreverse/) | `PATHITEMREVERSE(Path, Position[, Type])` | `SUPPORTED_LOCAL_ONLY` |
| [`PATHLENGTH`](./pathlength/) | `PATHLENGTH(Path)` | `SUPPORTED_LOCAL_ONLY` |

## Information (12)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`ISBLANK`](./isblank/) | `ISBLANK(Value)` | `SUPPORTED_VERIFIED` |
| [`ISBOOLEAN`](./isboolean/) | `ISBOOLEAN(Value)` | `SUPPORTED_VERIFIED` |
| [`ISDATETIME`](./isdatetime/) | `ISDATETIME(Value)` | `SUPPORTED_LOCAL_ONLY` |
| [`ISEMPTY`](./isempty/) | `ISEMPTY(Table)` | `SUPPORTED_VERIFIED` |
| [`ISEVEN`](./iseven/) | `ISEVEN(Number)` | `SUPPORTED_VERIFIED` |
| [`ISLOGICAL`](./islogical/) | `ISLOGICAL(Value)` | `SUPPORTED_VERIFIED` |
| [`ISNONTEXT`](./isnontext/) | `ISNONTEXT(Value)` | `SUPPORTED_VERIFIED` |
| [`ISNUMBER`](./isnumber/) | `ISNUMBER(Value)` | `SUPPORTED_VERIFIED` |
| [`ISNUMERIC`](./isnumeric/) | `ISNUMERIC(Value)` | `SUPPORTED_VERIFIED` |
| [`ISODD`](./isodd/) | `ISODD(Number)` | `SUPPORTED_VERIFIED` |
| [`ISSTRING`](./isstring/) | `ISSTRING(Value)` | `SUPPORTED_VERIFIED` |
| [`ISTEXT`](./istext/) | `ISTEXT(Value)` | `SUPPORTED_VERIFIED` |

## Logical (13)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`AND`](./and/) | `AND(Logical1, Logical2)` | `SUPPORTED_VERIFIED` |
| [`BLANK`](./blank/) | `BLANK()` | `SUPPORTED_VERIFIED` |
| [`COALESCE`](./coalesce/) | `COALESCE(Expr1, Expr2[, ...])` | `SUPPORTED_VERIFIED` |
| [`ERROR`](./error/) | `ERROR(Message)` | `SUPPORTED_LOCAL_ONLY` |
| [`FALSE`](./false/) | `FALSE()` | `SUPPORTED_VERIFIED` |
| [`IF`](./if/) | `IF(LogicalTest, ValueIfTrue[, ValueIfFalse])` | `SUPPORTED_VERIFIED` |
| [`IF.EAGER`](./if-eager/) | `IF.EAGER(LogicalTest, ValueIfTrue[, ValueIfFalse])` | `SUPPORTED_LOCAL_ONLY` |
| [`IFERROR`](./iferror/) | `IFERROR(Value, ValueIfError)` | `SUPPORTED_VERIFIED` |
| [`ISERROR`](./iserror/) | `ISERROR(Value)` | `SUPPORTED_VERIFIED` |
| [`NOT`](./not/) | `NOT(Logical)` | `SUPPORTED_VERIFIED` |
| [`OR`](./or/) | `OR(Logical1, Logical2)` | `SUPPORTED_VERIFIED` |
| [`SWITCH`](./switch/) | `SWITCH(Expression, Value1, Result1[, ...][, Else])` | `SUPPORTED_VERIFIED` |
| [`TRUE`](./true/) | `TRUE()` | `SUPPORTED_VERIFIED` |

## Math (55)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`ABS`](./abs/) | `ABS(Number)` | `SUPPORTED_VERIFIED` |
| [`ACOS`](./acos/) | `ACOS(Number)` | `SUPPORTED_VERIFIED` |
| [`ACOSH`](./acosh/) | `ACOSH(Number)` | `SUPPORTED_LOCAL_ONLY` |
| [`ACOT`](./acot/) | `ACOT(Number)` | `SUPPORTED_LOCAL_ONLY` |
| [`ACOTH`](./acoth/) | `ACOTH(Number)` | `SUPPORTED_LOCAL_ONLY` |
| [`ASIN`](./asin/) | `ASIN(Number)` | `SUPPORTED_VERIFIED` |
| [`ASINH`](./asinh/) | `ASINH(Number)` | `SUPPORTED_LOCAL_ONLY` |
| [`ATAN`](./atan/) | `ATAN(Number)` | `SUPPORTED_VERIFIED` |
| [`ATANH`](./atanh/) | `ATANH(Number)` | `SUPPORTED_LOCAL_ONLY` |
| [`BITAND`](./bitand/) | `BITAND(Number1, Number2)` | `KNOWN_DIVERGENCE` |
| [`BITLSHIFT`](./bitlshift/) | `BITLSHIFT(Number, ShiftAmount)` | `KNOWN_DIVERGENCE` |
| [`BITOR`](./bitor/) | `BITOR(Number1, Number2)` | `KNOWN_DIVERGENCE` |
| [`BITRSHIFT`](./bitrshift/) | `BITRSHIFT(Number, ShiftAmount)` | `KNOWN_DIVERGENCE` |
| [`BITXOR`](./bitxor/) | `BITXOR(Number1, Number2)` | `KNOWN_DIVERGENCE` |
| [`CEILING`](./ceiling/) | `CEILING(Number, Significance)` | `SUPPORTED_VERIFIED` |
| [`COMBIN`](./combin/) | `COMBIN(Number, NumberChosen)` | `SUPPORTED_VERIFIED` |
| [`COMBINA`](./combina/) | `COMBINA(Number, NumberChosen)` | `SUPPORTED_LOCAL_ONLY` |
| [`COS`](./cos/) | `COS(Number)` | `SUPPORTED_VERIFIED` |
| [`COSH`](./cosh/) | `COSH(Number)` | `SUPPORTED_LOCAL_ONLY` |
| [`COT`](./cot/) | `COT(Number)` | `SUPPORTED_LOCAL_ONLY` |
| [`COTH`](./coth/) | `COTH(Number)` | `SUPPORTED_LOCAL_ONLY` |
| [`DEGREES`](./degrees/) | `DEGREES(Angle)` | `SUPPORTED_VERIFIED` |
| [`DIVIDE`](./divide/) | `DIVIDE(Numerator, Denominator[, AlternateResult])` | `SUPPORTED_VERIFIED` |
| [`EVEN`](./even/) | `EVEN(Number)` | `SUPPORTED_VERIFIED` |
| [`EXP`](./exp/) | `EXP(Number)` | `SUPPORTED_VERIFIED` |
| [`FACT`](./fact/) | `FACT(Number)` | `KNOWN_DIVERGENCE` |
| [`FLOOR`](./floor/) | `FLOOR(Number, Significance)` | `SUPPORTED_VERIFIED` |
| [`GCD`](./gcd/) | `GCD(Number1, Number2)` | `SUPPORTED_LOCAL_ONLY` |
| [`INT`](./int/) | `INT(Number)` | `SUPPORTED_VERIFIED` |
| [`ISO.CEILING`](./iso-ceiling/) | `ISO.CEILING(Number[, Significance])` | `SUPPORTED_VERIFIED` |
| [`LCM`](./lcm/) | `LCM(Number1, Number2)` | `SUPPORTED_LOCAL_ONLY` |
| [`LN`](./ln/) | `LN(Number)` | `SUPPORTED_VERIFIED` |
| [`LOG`](./log/) | `LOG(Number[, Base])` | `SUPPORTED_VERIFIED` |
| [`LOG10`](./log10/) | `LOG10(Number)` | `SUPPORTED_VERIFIED` |
| [`MOD`](./mod/) | `MOD(Number, Divisor)` | `SUPPORTED_VERIFIED` |
| [`MROUND`](./mround/) | `MROUND(Number, Multiple)` | `SUPPORTED_VERIFIED` |
| [`ODD`](./odd/) | `ODD(Number)` | `SUPPORTED_VERIFIED` |
| [`PERMUT`](./permut/) | `PERMUT(Number, NumberChosen)` | `SUPPORTED_VERIFIED` |
| [`PI`](./pi/) | `PI()` | `SUPPORTED_VERIFIED` |
| [`POWER`](./power/) | `POWER(Number, Power)` | `SUPPORTED_VERIFIED` |
| [`QUOTIENT`](./quotient/) | `QUOTIENT(Numerator, Denominator)` | `SUPPORTED_VERIFIED` |
| [`RADIANS`](./radians/) | `RADIANS(Angle)` | `SUPPORTED_VERIFIED` |
| [`RAND`](./rand/) | `RAND()` | `SUPPORTED_LOCAL_ONLY` |
| [`RANDBETWEEN`](./randbetween/) | `RANDBETWEEN(Bottom, Top)` | `SUPPORTED_LOCAL_ONLY` |
| [`ROUND`](./round/) | `ROUND(Number, NumDigits)` | `SUPPORTED_VERIFIED` |
| [`ROUNDDOWN`](./rounddown/) | `ROUNDDOWN(Number, NumDigits)` | `SUPPORTED_VERIFIED` |
| [`ROUNDUP`](./roundup/) | `ROUNDUP(Number[, NumDigits])` | `SUPPORTED_VERIFIED` |
| [`SIGN`](./sign/) | `SIGN(Number)` | `SUPPORTED_VERIFIED` |
| [`SIN`](./sin/) | `SIN(Number)` | `SUPPORTED_VERIFIED` |
| [`SINH`](./sinh/) | `SINH(Number)` | `SUPPORTED_LOCAL_ONLY` |
| [`SQRT`](./sqrt/) | `SQRT(Number)` | `SUPPORTED_VERIFIED` |
| [`SQRTPI`](./sqrtpi/) | `SQRTPI(Number)` | `SUPPORTED_LOCAL_ONLY` |
| [`TAN`](./tan/) | `TAN(Number)` | `SUPPORTED_VERIFIED` |
| [`TANH`](./tanh/) | `TANH(Number)` | `SUPPORTED_LOCAL_ONLY` |
| [`TRUNC`](./trunc/) | `TRUNC(Number[, NumDigits])` | `SUPPORTED_VERIFIED` |

## Metadata (7)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`INFO.CALCULATIONGROUPS`](./info-calculationgroups/) | `INFO.CALCULATIONGROUPS()` | `SUPPORTED_LOCAL_ONLY` |
| [`INFO.CALCULATIONITEMS`](./info-calculationitems/) | `INFO.CALCULATIONITEMS()` | `SUPPORTED_LOCAL_ONLY` |
| [`INFO.COLUMNS`](./info-columns/) | `INFO.COLUMNS()` | `SUPPORTED_LOCAL_ONLY` |
| [`INFO.MEASURES`](./info-measures/) | `INFO.MEASURES()` | `SUPPORTED_LOCAL_ONLY` |
| [`INFO.RELATIONSHIPS`](./info-relationships/) | `INFO.RELATIONSHIPS()` | `SUPPORTED_LOCAL_ONLY` |
| [`INFO.ROLES`](./info-roles/) | `INFO.ROLES()` | `SUPPORTED_LOCAL_ONLY` |
| [`INFO.TABLES`](./info-tables/) | `INFO.TABLES()` | `SUPPORTED_LOCAL_ONLY` |

## Ranking & Window (9)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`INDEX`](./index-fn/) | `INDEX(Position[, Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])` | `SUPPORTED_LOCAL_ONLY` |
| [`MATCHBY`](./matchby/) | `MATCHBY(Column, ...)` | `SUPPORTED_LOCAL_ONLY` |
| [`OFFSET`](./offset/) | `OFFSET(Delta[, Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])` | `SUPPORTED_LOCAL_ONLY` |
| [`ORDERBY`](./orderby/) | `ORDERBY(Expr[, ASC|DESC], ...)` | `SUPPORTED_LOCAL_ONLY` |
| [`PARTITIONBY`](./partitionby/) | `PARTITIONBY(Column, ...)` | `SUPPORTED_LOCAL_ONLY` |
| [`RANK`](./rank/) | `RANK([Ties][, Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])` | `SUPPORTED_LOCAL_ONLY` |
| [`RANKX`](./rankx/) | `RANKX(Table, Expression[, Value][, Order][, Ties])` | `SUPPORTED_VERIFIED` |
| [`ROWNUMBER`](./rownumber/) | `ROWNUMBER([Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])` | `SUPPORTED_LOCAL_ONLY` |
| [`WINDOW`](./window/) | `WINDOW(From[, FromType], To[, ToType][, Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])` | `SUPPORTED_LOCAL_ONLY` |

## Relationship (4)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`CROSSFILTER`](./crossfilter/) | `CROSSFILTER(Column1, Column2, Direction)` | `SUPPORTED_VERIFIED` |
| [`RELATED`](./related/) | `RELATED(Table[Column])` | `SUPPORTED_VERIFIED` |
| [`RELATEDTABLE`](./relatedtable/) | `RELATEDTABLE(Table)` | `SUPPORTED_VERIFIED` |
| [`USERELATIONSHIP`](./userelationship/) | `USERELATIONSHIP(Column1, Column2)` | `SUPPORTED_LOCAL_ONLY` |

## Search & Lookup (3)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`CONTAINS`](./contains/) | `CONTAINS(Table, Column, Value, ...)` | `SUPPORTED_LOCAL_ONLY` |
| [`CONTAINSROW`](./containsrow/) | `CONTAINSROW(Table, Value, ...)` | `SUPPORTED_LOCAL_ONLY` |
| [`LOOKUPVALUE`](./lookupvalue/) | `LOOKUPVALUE(ResultCol, SearchCol, SearchVal, ...[, AltResult])` | `SUPPORTED_LOCAL_ONLY` |

## Security (2)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`USERNAME`](./username/) | `USERNAME()` | `SUPPORTED_LOCAL_ONLY` |
| [`USERPRINCIPALNAME`](./userprincipalname/) | `USERPRINCIPALNAME()` | `SUPPORTED_LOCAL_ONLY` |

## Table Manipulation (27)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`ADDCOLUMNS`](./addcolumns/) | `ADDCOLUMNS(Table, Name, Expression, ...)` | `SUPPORTED_LOCAL_ONLY` |
| [`ADDMISSINGITEMS`](./addmissingitems/) | `ADDMISSINGITEMS([ShowAllCol...], SummarizeColumnsExpr, ...)` | `KNOWN_DIVERGENCE` |
| [`CROSSJOIN`](./crossjoin/) | `CROSSJOIN(Table1, Table2, ...)` | `SUPPORTED_LOCAL_ONLY` |
| [`CURRENTGROUP`](./currentgroup/) | `CURRENTGROUP()` | `SUPPORTED_LOCAL_ONLY` |
| [`DATATABLE`](./datatable/) | `DATATABLE(ColName, Type, ..., {rows})` | `KNOWN_DIVERGENCE` |
| [`EXCEPT`](./except/) | `EXCEPT(Table1, Table2)` | `SUPPORTED_LOCAL_ONLY` |
| [`FILTER`](./filter/) | `FILTER(Table, Condition)` | `SUPPORTED_VERIFIED` |
| [`GENERATE`](./generate/) | `GENERATE(Table1, Table2)` | `SUPPORTED_LOCAL_ONLY` |
| [`GENERATEALL`](./generateall/) | `GENERATEALL(Table1, Table2)` | `SUPPORTED_LOCAL_ONLY` |
| [`GENERATESERIES`](./generateseries/) | `GENERATESERIES(Start, End[, Increment])` | `SUPPORTED_LOCAL_ONLY` |
| [`GROUPBY`](./groupby/) | `GROUPBY(Table[, GroupCol...][, Name, Expr(CURRENTGROUP())...])` | `SUPPORTED_LOCAL_ONLY` |
| [`IGNORE`](./ignore/) | `IGNORE(Expression)` | `SUPPORTED_LOCAL_ONLY` |
| [`INTERSECT`](./intersect/) | `INTERSECT(Table1, Table2)` | `SUPPORTED_LOCAL_ONLY` |
| [`NATURALINNERJOIN`](./naturalinnerjoin/) | `NATURALINNERJOIN(Left, Right)` | `SUPPORTED_LOCAL_ONLY` |
| [`NATURALLEFTOUTERJOIN`](./naturalleftouterjoin/) | `NATURALLEFTOUTERJOIN(Left, Right)` | `SUPPORTED_LOCAL_ONLY` |
| [`NONVISUAL`](./nonvisual/) | `NONVISUAL(FilterTable)` | `SUPPORTED_LOCAL_ONLY` |
| [`ROLLUP`](./rollup/) | `ROLLUP(Column, ...)` | `SUPPORTED_LOCAL_ONLY` |
| [`ROLLUPADDISSUBTOTAL`](./rollupaddissubtotal/) | `ROLLUPADDISSUBTOTAL([GrandTotalFilter,] Col, Name, ...)` | `SUPPORTED_LOCAL_ONLY` |
| [`ROLLUPGROUP`](./rollupgroup/) | `ROLLUPGROUP(Column, ...)` | `SUPPORTED_LOCAL_ONLY` |
| [`ROLLUPISSUBTOTAL`](./rollupissubtotal/) | `ROLLUPISSUBTOTAL(GroupCol, IsSubtotalCol, ...)` | `KNOWN_DIVERGENCE` |
| [`ROW`](./row/) | `ROW(Name, Expression, ...)` | `KNOWN_DIVERGENCE` |
| [`SELECTCOLUMNS`](./selectcolumns/) | `SELECTCOLUMNS(Table, Name, Expression, ...)` | `SUPPORTED_LOCAL_ONLY` |
| [`SUBSTITUTEWITHINDEX`](./substitutewithindex/) | `SUBSTITUTEWITHINDEX(Table, IndexColName, IndexTable[, OrderExpr, Dir...])` | `SUPPORTED_LOCAL_ONLY` |
| [`SUMMARIZE`](./summarize/) | `SUMMARIZE(Table[, GroupCol...][, ROLLUP(...)][, Name, Expr...])` | `SUPPORTED_LOCAL_ONLY` |
| [`SUMMARIZECOLUMNS`](./summarizecolumns/) | `SUMMARIZECOLUMNS([GroupCol...][, FilterTable...][, Name, Expr...])` | `KNOWN_DIVERGENCE` |
| [`TOPN`](./topn/) | `TOPN(N, Table[, OrderExpr, Order...])` | `SUPPORTED_LOCAL_ONLY` |
| [`UNION`](./union/) | `UNION(Table1, Table2, ...)` | `SUPPORTED_LOCAL_ONLY` |

## Text (21)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`COMBINEVALUES`](./combinevalues/) | `COMBINEVALUES(Delimiter, Expr1, Expr2[, ...])` | `SUPPORTED_VERIFIED` |
| [`CONCATENATE`](./concatenate/) | `CONCATENATE(Text1, Text2)` | `SUPPORTED_VERIFIED` |
| [`CONTAINSSTRING`](./containsstring/) | `CONTAINSSTRING(WithinText, FindText)` | `SUPPORTED_VERIFIED` |
| [`CONTAINSSTRINGEXACT`](./containsstringexact/) | `CONTAINSSTRINGEXACT(WithinText, FindText)` | `SUPPORTED_VERIFIED` |
| [`EXACT`](./exact/) | `EXACT(Text1, Text2)` | `SUPPORTED_VERIFIED` |
| [`FIND`](./find/) | `FIND(FindText, WithinText[, StartNum][, NotFoundValue])` | `SUPPORTED_VERIFIED` |
| [`FIXED`](./fixed/) | `FIXED(Number[, Decimals][, NoCommas])` | `KNOWN_DIVERGENCE` |
| [`FORMAT`](./format/) | `FORMAT(Value, FormatString[, LocaleName])` | `KNOWN_DIVERGENCE` |
| [`LEFT`](./left/) | `LEFT(Text[, NumChars])` | `SUPPORTED_VERIFIED` |
| [`LEN`](./len/) | `LEN(Text)` | `SUPPORTED_VERIFIED` |
| [`LOWER`](./lower/) | `LOWER(Text)` | `SUPPORTED_VERIFIED` |
| [`MID`](./mid/) | `MID(Text, StartNum, NumChars)` | `SUPPORTED_VERIFIED` |
| [`REPLACE`](./replace/) | `REPLACE(OldText, StartNum, NumChars, NewText)` | `SUPPORTED_VERIFIED` |
| [`REPT`](./rept/) | `REPT(Text, NumberTimes)` | `SUPPORTED_VERIFIED` |
| [`RIGHT`](./right/) | `RIGHT(Text[, NumChars])` | `SUPPORTED_VERIFIED` |
| [`SEARCH`](./search/) | `SEARCH(FindText, WithinText[, StartNum][, NotFoundValue])` | `SUPPORTED_VERIFIED` |
| [`SUBSTITUTE`](./substitute/) | `SUBSTITUTE(Text, OldText, NewText[, InstanceNum])` | `SUPPORTED_VERIFIED` |
| [`TRIM`](./trim/) | `TRIM(Text)` | `SUPPORTED_VERIFIED` |
| [`UNICHAR`](./unichar/) | `UNICHAR(Number)` | `SUPPORTED_VERIFIED` |
| [`UNICODE`](./unicode/) | `UNICODE(Text)` | `SUPPORTED_VERIFIED` |
| [`UPPER`](./upper/) | `UPPER(Text)` | `SUPPORTED_VERIFIED` |

## Time Intelligence (43)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`CALENDAR`](./calendar/) | `CALENDAR(StartDate, EndDate)` | `SUPPORTED_VERIFIED` |
| [`CALENDARAUTO`](./calendarauto/) | `CALENDARAUTO([FiscalYearEndMonth])` | `SUPPORTED_VERIFIED` |
| [`CLOSINGBALANCEMONTH`](./closingbalancemonth/) | `CLOSINGBALANCEMONTH(Expression, Dates[, Filter])` | `KNOWN_DIVERGENCE` |
| [`CLOSINGBALANCEQUARTER`](./closingbalancequarter/) | `CLOSINGBALANCEQUARTER(Expression, Dates[, Filter])` | `KNOWN_DIVERGENCE` |
| [`CLOSINGBALANCEWEEK`](./closingbalanceweek/) | `CLOSINGBALANCEWEEK(Expression, Dates[, Filter])` | `KNOWN_DIVERGENCE` |
| [`CLOSINGBALANCEYEAR`](./closingbalanceyear/) | `CLOSINGBALANCEYEAR(Expression, Dates[, Filter][, YearEndDate])` | `KNOWN_DIVERGENCE` |
| [`DATEADD`](./dateadd/) | `DATEADD(Dates, NumberOfIntervals, Interval)` | `SUPPORTED_VERIFIED` |
| [`DATESBETWEEN`](./datesbetween/) | `DATESBETWEEN(Dates, StartDate, EndDate)` | `SUPPORTED_VERIFIED` |
| [`DATESINPERIOD`](./datesinperiod/) | `DATESINPERIOD(Dates, StartDate, NumberOfIntervals, Interval)` | `SUPPORTED_VERIFIED` |
| [`DATESMTD`](./datesmtd/) | `DATESMTD(Dates)` | `SUPPORTED_VERIFIED` |
| [`DATESQTD`](./datesqtd/) | `DATESQTD(Dates)` | `SUPPORTED_VERIFIED` |
| [`DATESWTD`](./dateswtd/) | `DATESWTD(Dates)` | `KNOWN_DIVERGENCE` |
| [`DATESYTD`](./datesytd/) | `DATESYTD(Dates[, YearEndDate])` | `SUPPORTED_VERIFIED` |
| [`ENDOFMONTH`](./endofmonth/) | `ENDOFMONTH(Dates)` | `SUPPORTED_VERIFIED` |
| [`ENDOFQUARTER`](./endofquarter/) | `ENDOFQUARTER(Dates)` | `SUPPORTED_VERIFIED` |
| [`ENDOFWEEK`](./endofweek/) | `ENDOFWEEK(Dates)` | `KNOWN_DIVERGENCE` |
| [`ENDOFYEAR`](./endofyear/) | `ENDOFYEAR(Dates[, YearEndDate])` | `SUPPORTED_VERIFIED` |
| [`FIRSTDATE`](./firstdate/) | `FIRSTDATE(Dates)` | `SUPPORTED_VERIFIED` |
| [`LASTDATE`](./lastdate/) | `LASTDATE(Dates)` | `SUPPORTED_VERIFIED` |
| [`NEXTDAY`](./nextday/) | `NEXTDAY(Dates)` | `SUPPORTED_VERIFIED` |
| [`NEXTMONTH`](./nextmonth/) | `NEXTMONTH(Dates)` | `SUPPORTED_VERIFIED` |
| [`NEXTQUARTER`](./nextquarter/) | `NEXTQUARTER(Dates)` | `SUPPORTED_VERIFIED` |
| [`NEXTWEEK`](./nextweek/) | `NEXTWEEK(Dates)` | `KNOWN_DIVERGENCE` |
| [`NEXTYEAR`](./nextyear/) | `NEXTYEAR(Dates[, YearEndDate])` | `SUPPORTED_VERIFIED` |
| [`OPENINGBALANCEMONTH`](./openingbalancemonth/) | `OPENINGBALANCEMONTH(Expression, Dates[, Filter])` | `KNOWN_DIVERGENCE` |
| [`OPENINGBALANCEQUARTER`](./openingbalancequarter/) | `OPENINGBALANCEQUARTER(Expression, Dates[, Filter])` | `KNOWN_DIVERGENCE` |
| [`OPENINGBALANCEWEEK`](./openingbalanceweek/) | `OPENINGBALANCEWEEK(Expression, Dates[, Filter])` | `KNOWN_DIVERGENCE` |
| [`OPENINGBALANCEYEAR`](./openingbalanceyear/) | `OPENINGBALANCEYEAR(Expression, Dates[, Filter][, YearEndDate])` | `KNOWN_DIVERGENCE` |
| [`PARALLELPERIOD`](./parallelperiod/) | `PARALLELPERIOD(Dates, NumberOfIntervals, Interval)` | `SUPPORTED_VERIFIED` |
| [`PREVIOUSDAY`](./previousday/) | `PREVIOUSDAY(Dates)` | `SUPPORTED_VERIFIED` |
| [`PREVIOUSMONTH`](./previousmonth/) | `PREVIOUSMONTH(Dates)` | `SUPPORTED_VERIFIED` |
| [`PREVIOUSQUARTER`](./previousquarter/) | `PREVIOUSQUARTER(Dates)` | `SUPPORTED_VERIFIED` |
| [`PREVIOUSWEEK`](./previousweek/) | `PREVIOUSWEEK(Dates)` | `KNOWN_DIVERGENCE` |
| [`PREVIOUSYEAR`](./previousyear/) | `PREVIOUSYEAR(Dates[, YearEndDate])` | `SUPPORTED_VERIFIED` |
| [`SAMEPERIODLASTYEAR`](./sameperiodlastyear/) | `SAMEPERIODLASTYEAR(Dates)` | `SUPPORTED_VERIFIED` |
| [`STARTOFMONTH`](./startofmonth/) | `STARTOFMONTH(Dates)` | `SUPPORTED_VERIFIED` |
| [`STARTOFQUARTER`](./startofquarter/) | `STARTOFQUARTER(Dates)` | `SUPPORTED_VERIFIED` |
| [`STARTOFWEEK`](./startofweek/) | `STARTOFWEEK(Dates)` | `KNOWN_DIVERGENCE` |
| [`STARTOFYEAR`](./startofyear/) | `STARTOFYEAR(Dates[, YearEndDate])` | `SUPPORTED_VERIFIED` |
| [`TOTALMTD`](./totalmtd/) | `TOTALMTD(Expression, Dates[, Filter])` | `SUPPORTED_LOCAL_ONLY` |
| [`TOTALQTD`](./totalqtd/) | `TOTALQTD(Expression, Dates[, Filter])` | `SUPPORTED_LOCAL_ONLY` |
| [`TOTALWTD`](./totalwtd/) | `TOTALWTD(Expression, Dates[, Filter])` | `SUPPORTED_LOCAL_ONLY` |
| [`TOTALYTD`](./totalytd/) | `TOTALYTD(Expression, Dates[, Filter][, YearEndDate])` | `SUPPORTED_LOCAL_ONLY` |
