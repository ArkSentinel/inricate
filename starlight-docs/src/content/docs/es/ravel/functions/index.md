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
| [`AVERAGE`](./average/) | `AVERAGE(Table[Column])` | `Disponible` |
| [`AVERAGEA`](./averagea/) | `AVERAGEA(Table[Column])` | `Disponible` |
| [`AVERAGEX`](./averagex/) | `AVERAGEX(Table, Expression)` | `Disponible` |
| [`CONCATENATEX`](./concatenatex/) | `CONCATENATEX(Table, Expression[, Delimiter][, OrderExpr, Order...])` | `Disponible` |
| [`CORREL`](./correl/) | `CORREL(Table[X], Table[Y])` | `Extensión de Decode BI` |
| [`COUNT`](./count/) | `COUNT(Table[Column])` | `Disponible` |
| [`COUNTA`](./counta/) | `COUNTA(Table[Column])` | `Disponible` |
| [`COUNTAX`](./countax/) | `COUNTAX(Table, Expression)` | `Disponible` |
| [`COUNTBLANK`](./countblank/) | `COUNTBLANK(Table[Column])` | `Disponible` |
| [`COUNTROWS`](./countrows/) | `COUNTROWS(Table)` | `Disponible` |
| [`COUNTX`](./countx/) | `COUNTX(Table, Expression)` | `Disponible` |
| [`DISTINCTCOUNT`](./distinctcount/) | `DISTINCTCOUNT(Table[Column])` | `Disponible` |
| [`DISTINCTCOUNTNOBLANK`](./distinctcountnoblank/) | `DISTINCTCOUNTNOBLANK(Table[Column])` | `Disponible` |
| [`FIRSTNONBLANK`](./firstnonblank/) | `FIRSTNONBLANK(Column, Expression)` | `Disponible` |
| [`FIRSTNONBLANKVALUE`](./firstnonblankvalue/) | `FIRSTNONBLANKVALUE(Column, Expression)` | `Disponible` |
| [`GEOMEAN`](./geomean/) | `GEOMEAN(Table[Column])` | `Disponible` |
| [`GEOMEANX`](./geomeanx/) | `GEOMEANX(Table, Expression)` | `Disponible` |
| [`HARMEAN`](./harmean/) | `HARMEAN(Table[Column])` | `Disponible` |
| [`HARMEANX`](./harmeanx/) | `HARMEANX(Table, Expression)` | `Disponible` |
| [`LASTNONBLANK`](./lastnonblank/) | `LASTNONBLANK(Column, Expression)` | `Disponible` |
| [`LASTNONBLANKVALUE`](./lastnonblankvalue/) | `LASTNONBLANKVALUE(Column, Expression)` | `Disponible` |
| [`MAX`](./max/) | `MAX(Table[Column]) or MAX(n1, ...)` | `Disponible` |
| [`MAXA`](./maxa/) | `MAXA(Table[Column])` | `Disponible` |
| [`MAXX`](./maxx/) | `MAXX(Table, Expression)` | `Disponible` |
| [`MEDIAN`](./median/) | `MEDIAN(Table[Column])` | `Disponible` |
| [`MEDIANX`](./medianx/) | `MEDIANX(Table, Expression)` | `Disponible` |
| [`MIN`](./min/) | `MIN(Table[Column]) or MIN(n1, ...)` | `Disponible` |
| [`MINA`](./mina/) | `MINA(Table[Column])` | `Disponible` |
| [`MINX`](./minx/) | `MINX(Table, Expression)` | `Disponible` |
| [`PERCENTILE.EXC`](./percentile-exc/) | `PERCENTILE.EXC(Table[Column], k)` | `Disponible` |
| [`PERCENTILE.INC`](./percentile-inc/) | `PERCENTILE.INC(Table[Column], k)` | `Disponible` |
| [`PRODUCT`](./product/) | `PRODUCT(Table[Column])` | `Disponible` |
| [`PRODUCTX`](./productx/) | `PRODUCTX(Table, Expression)` | `Disponible` |
| [`STDEV.P`](./stdev-p/) | `STDEV.P(Table[Column])` | `Disponible` |
| [`STDEV.S`](./stdev-s/) | `STDEV.S(Table[Column])` | `Disponible` |
| [`STDEVX.P`](./stdevx-p/) | `STDEVX.P(Table, Expression)` | `Disponible` |
| [`STDEVX.S`](./stdevx-s/) | `STDEVX.S(Table, Expression)` | `Disponible` |
| [`SUM`](./sum/) | `SUM(Table[Column]) or SUM(n1, ...)` | `Disponible` |
| [`SUMX`](./sumx/) | `SUMX(Table, Expression)` | `Disponible` |
| [`VAR.P`](./var-p/) | `VAR.P(Table[Column])` | `Disponible` |
| [`VAR.S`](./var-s/) | `VAR.S(Table[Column])` | `Disponible` |
| [`VARX.P`](./varx-p/) | `VARX.P(Table, Expression)` | `Disponible` |
| [`VARX.S`](./varx-s/) | `VARX.S(Table, Expression)` | `Disponible` |

## Calculation Groups (4)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`ISSELECTEDMEASURE`](./isselectedmeasure/) | `ISSELECTEDMEASURE(M1, ...)` | `Disponible` |
| [`SELECTEDMEASURE`](./selectedmeasure/) | `SELECTEDMEASURE()` | `Disponible` |
| [`SELECTEDMEASUREFORMATSTRING`](./selectedmeasureformatstring/) | `SELECTEDMEASUREFORMATSTRING()` | `Disponible` |
| [`SELECTEDMEASURENAME`](./selectedmeasurename/) | `SELECTEDMEASURENAME()` | `Disponible` |

## Conversion (3)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`CONVERT`](./convert/) | `CONVERT(Expression, Datatype)` | `Diferencia conocida` |
| [`CURRENCY`](./currency/) | `CURRENCY(Value)` | `Disponible` |
| [`VALUE`](./value/) | `VALUE(Text)` | `Diferencia conocida` |

## Date & Time (26)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`DATE`](./date/) | `DATE(Year, Month, Day)` | `Disponible` |
| [`DATEDIFF`](./datediff/) | `DATEDIFF(Date1, Date2, Interval)` | `Disponible` |
| [`DATETRUNC`](./datetrunc/) | `DATETRUNC(Date, Granularity)` | `Disponible` |
| [`DATEVALUE`](./datevalue/) | `DATEVALUE(DateText)` | `Diferencia conocida` |
| [`DAY`](./day/) | `DAY(Date)` | `Disponible` |
| [`EDATE`](./edate/) | `EDATE(StartDate, Months)` | `Disponible` |
| [`EOMONTH`](./eomonth/) | `EOMONTH(StartDate, Months)` | `Disponible` |
| [`HOUR`](./hour/) | `HOUR(DateTime)` | `Diferencia conocida` |
| [`MINUTE`](./minute/) | `MINUTE(DateTime)` | `Diferencia conocida` |
| [`MONTH`](./month/) | `MONTH(Date)` | `Disponible` |
| [`NETWORKDAYS`](./networkdays/) | `NETWORKDAYS(StartDate, EndDate[, Weekend][, Holidays])` | `Disponible` |
| [`NETWORKDAYS.INTL`](./networkdays-intl/) | `NETWORKDAYS.INTL(StartDate, EndDate[, Weekend][, Holidays])` | `Disponible` |
| [`NOW`](./now/) | `NOW()` | `Diferencia conocida` |
| [`QUARTER`](./quarter/) | `QUARTER(Date)` | `Disponible` |
| [`SECOND`](./second/) | `SECOND(DateTime)` | `Diferencia conocida` |
| [`TIME`](./time/) | `TIME(Hour, Minute, Second)` | `Disponible` |
| [`TIMEVALUE`](./timevalue/) | `TIMEVALUE(TimeText)` | `Diferencia conocida` |
| [`TODAY`](./today/) | `TODAY()` | `Diferencia conocida` |
| [`UTCNOW`](./utcnow/) | `UTCNOW()` | `Diferencia conocida` |
| [`UTCTODAY`](./utctoday/) | `UTCTODAY()` | `Diferencia conocida` |
| [`WEEKDAY`](./weekday/) | `WEEKDAY(Date[, ReturnType])` | `Disponible` |
| [`WEEKNUM`](./weeknum/) | `WEEKNUM(Date[, ReturnType])` | `Disponible` |
| [`WORKDAY`](./workday/) | `WORKDAY(StartDate, Days[, Weekend][, Holidays])` | `Disponible` |
| [`WORKDAY.INTL`](./workday-intl/) | `WORKDAY.INTL(StartDate, Days[, Weekend][, Holidays])` | `Disponible` |
| [`YEAR`](./year/) | `YEAR(Date)` | `Disponible` |
| [`YEARFRAC`](./yearfrac/) | `YEARFRAC(StartDate, EndDate[, Basis])` | `Disponible` |

## Filter & Context (22)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`ALL`](./all/) | `ALL([Table | Column, ...])` | `Disponible` |
| [`ALLCROSSFILTERED`](./allcrossfiltered/) | `ALLCROSSFILTERED(Table)` | `Soporte parcial` |
| [`ALLEXCEPT`](./allexcept/) | `ALLEXCEPT(Table, Column1, ...)` | `Disponible` |
| [`ALLNOBLANKROW`](./allnoblankrow/) | `ALLNOBLANKROW(Table | Column)` | `Disponible` |
| [`ALLSELECTED`](./allselected/) | `ALLSELECTED([Table | Column, ...])` | `Diferencia conocida` |
| [`CALCULATE`](./calculate/) | `CALCULATE(Expression[, Filter1, ...])` | `Disponible` |
| [`CALCULATETABLE`](./calculatetable/) | `CALCULATETABLE(Table[, Filter1, ...])` | `Disponible` |
| [`DISTINCT`](./distinct/) | `DISTINCT(Table | Column)` | `Disponible` |
| [`EARLIER`](./earlier/) | `EARLIER(Column[, Number])` | `Disponible` |
| [`EARLIEST`](./earliest/) | `EARLIEST(Column)` | `Disponible` |
| [`FILTERS`](./filters/) | `FILTERS(Column)` | `Disponible` |
| [`HASONEFILTER`](./hasonefilter/) | `HASONEFILTER(Column)` | `Disponible` |
| [`HASONEVALUE`](./hasonevalue/) | `HASONEVALUE(Column)` | `Disponible` |
| [`ISCROSSFILTERED`](./iscrossfiltered/) | `ISCROSSFILTERED(Table | Column)` | `Disponible` |
| [`ISFILTERED`](./isfiltered/) | `ISFILTERED(Table | Column)` | `Disponible` |
| [`ISINSCOPE`](./isinscope/) | `ISINSCOPE(Column)` | `Disponible` |
| [`ISSUBTOTAL`](./issubtotal/) | `ISSUBTOTAL(Column)` | `Disponible` |
| [`KEEPFILTERS`](./keepfilters/) | `KEEPFILTERS(Filter)` | `Disponible` |
| [`REMOVEFILTERS`](./removefilters/) | `REMOVEFILTERS([Table | Column, ...])` | `Disponible` |
| [`SELECTEDVALUE`](./selectedvalue/) | `SELECTEDVALUE(Column[, AlternateResult])` | `Disponible` |
| [`TREATAS`](./treatas/) | `TREATAS(Table, TargetColumn1, ...)` | `Disponible` |
| [`VALUES`](./values/) | `VALUES(Table | Column)` | `Disponible` |

## Financial (53)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`ACCRINT`](./accrint/) | `ACCRINT(Issue, FirstInterest, Settlement, Rate, Par, Frequency[, Basis][, CalcMethod])` | `Disponible` |
| [`ACCRINTM`](./accrintm/) | `ACCRINTM(Issue, Settlement, Rate, Par[, Basis])` | `Disponible` |
| [`AMORDEGRC`](./amordegrc/) | `AMORDEGRC(Cost, DatePurchased, FirstPeriod, Salvage, Period, Rate[, Basis])` | `Disponible` |
| [`AMORLINC`](./amorlinc/) | `AMORLINC(Cost, DatePurchased, FirstPeriod, Salvage, Period, Rate[, Basis])` | `Disponible` |
| [`COUPDAYBS`](./coupdaybs/) | `COUPDAYBS(Settlement, Maturity, Frequency[, Basis])` | `Disponible` |
| [`COUPDAYS`](./coupdays/) | `COUPDAYS(Settlement, Maturity, Frequency[, Basis])` | `Disponible` |
| [`COUPDAYSNC`](./coupdaysnc/) | `COUPDAYSNC(Settlement, Maturity, Frequency[, Basis])` | `Disponible` |
| [`COUPNCD`](./coupncd/) | `COUPNCD(Settlement, Maturity, Frequency[, Basis])` | `Disponible` |
| [`COUPNUM`](./coupnum/) | `COUPNUM(Settlement, Maturity, Frequency[, Basis])` | `Disponible` |
| [`COUPPCD`](./couppcd/) | `COUPPCD(Settlement, Maturity, Frequency[, Basis])` | `Disponible` |
| [`CUMIPMT`](./cumipmt/) | `CUMIPMT(Rate, Nper, Pv, StartPeriod, EndPeriod, Type)` | `Disponible` |
| [`CUMPRINC`](./cumprinc/) | `CUMPRINC(Rate, Nper, Pv, StartPeriod, EndPeriod, Type)` | `Disponible` |
| [`DB`](./db/) | `DB(Cost, Salvage, Life, Period[, Month])` | `Disponible` |
| [`DDB`](./ddb/) | `DDB(Cost, Salvage, Life, Period[, Factor])` | `Disponible` |
| [`DISC`](./disc/) | `DISC(Settlement, Maturity, Pr, Redemption[, Basis])` | `Disponible` |
| [`DOLLARDE`](./dollarde/) | `DOLLARDE(FractionalDollar, Fraction)` | `Disponible` |
| [`DOLLARFR`](./dollarfr/) | `DOLLARFR(DecimalDollar, Fraction)` | `Disponible` |
| [`DURATION`](./duration/) | `DURATION(Settlement, Maturity, Coupon, Yld, Frequency[, Basis])` | `Disponible` |
| [`EFFECT`](./effect/) | `EFFECT(NominalRate, Npery)` | `Disponible` |
| [`FV`](./fv/) | `FV(Rate, Nper, Pmt[, Pv][, Type])` | `Disponible` |
| [`INTRATE`](./intrate/) | `INTRATE(Settlement, Maturity, Investment, Redemption[, Basis])` | `Disponible` |
| [`IPMT`](./ipmt/) | `IPMT(Rate, Per, Nper, Pv[, Fv][, Type])` | `Disponible` |
| [`IRR`](./irr/) | `IRR(Table, Values[, Guess])` | `Extensión de Decode BI` |
| [`ISPMT`](./ispmt/) | `ISPMT(Rate, Per, Nper, Pv)` | `Disponible` |
| [`MDURATION`](./mduration/) | `MDURATION(Settlement, Maturity, Coupon, Yld, Frequency[, Basis])` | `Disponible` |
| [`NOMINAL`](./nominal/) | `NOMINAL(EffectRate, Npery)` | `Disponible` |
| [`NPER`](./nper/) | `NPER(Rate, Pmt, Pv[, Fv][, Type])` | `Disponible` |
| [`NPV`](./npv/) | `NPV(Table, Values, Rate)` | `Extensión de Decode BI` |
| [`ODDFPRICE`](./oddfprice/) | `ODDFPRICE(Settlement, Maturity, Issue, FirstCoupon, Rate, Yld, Redemption, Frequency[, Basis])` | `Disponible` |
| [`ODDFYIELD`](./oddfyield/) | `ODDFYIELD(Settlement, Maturity, Issue, FirstCoupon, Rate, Pr, Redemption, Frequency[, Basis])` | `Disponible` |
| [`ODDLPRICE`](./oddlprice/) | `ODDLPRICE(Settlement, Maturity, LastInterest, Rate, Yld, Redemption, Frequency[, Basis])` | `Disponible` |
| [`ODDLYIELD`](./oddlyield/) | `ODDLYIELD(Settlement, Maturity, LastInterest, Rate, Pr, Redemption, Frequency[, Basis])` | `Disponible` |
| [`PDURATION`](./pduration/) | `PDURATION(Rate, Pv, Fv)` | `Disponible` |
| [`PMT`](./pmt/) | `PMT(Rate, Nper, Pv[, Fv][, Type])` | `Disponible` |
| [`PPMT`](./ppmt/) | `PPMT(Rate, Per, Nper, Pv[, Fv][, Type])` | `Disponible` |
| [`PRICE`](./price/) | `PRICE(Settlement, Maturity, Rate, Yld, Redemption, Frequency[, Basis])` | `Disponible` |
| [`PRICEDISC`](./pricedisc/) | `PRICEDISC(Settlement, Maturity, Discount, Redemption[, Basis])` | `Disponible` |
| [`PRICEMAT`](./pricemat/) | `PRICEMAT(Settlement, Maturity, Issue, Rate, Yld[, Basis])` | `Disponible` |
| [`PV`](./pv/) | `PV(Rate, Nper, Pmt[, Fv][, Type])` | `Disponible` |
| [`RATE`](./rate/) | `RATE(Nper, Pmt, Pv[, Fv][, Type][, Guess])` | `Disponible` |
| [`RECEIVED`](./received/) | `RECEIVED(Settlement, Maturity, Investment, Discount[, Basis])` | `Disponible` |
| [`RRI`](./rri/) | `RRI(Nper, Pv, Fv)` | `Disponible` |
| [`SLN`](./sln/) | `SLN(Cost, Salvage, Life)` | `Disponible` |
| [`SYD`](./syd/) | `SYD(Cost, Salvage, Life, Per)` | `Disponible` |
| [`TBILLEQ`](./tbilleq/) | `TBILLEQ(Settlement, Maturity, Discount)` | `Disponible` |
| [`TBILLPRICE`](./tbillprice/) | `TBILLPRICE(Settlement, Maturity, Discount)` | `Disponible` |
| [`TBILLYIELD`](./tbillyield/) | `TBILLYIELD(Settlement, Maturity, Pr)` | `Disponible` |
| [`VDB`](./vdb/) | `VDB(Cost, Salvage, Life, StartPeriod, EndPeriod[, Factor][, NoSwitch])` | `Disponible` |
| [`XIRR`](./xirr/) | `XIRR(Table, Values, Dates[, Guess][, AltResult])` | `Disponible` |
| [`XNPV`](./xnpv/) | `XNPV(Table, Values, Dates, Rate)` | `Disponible` |
| [`YIELD`](./yield/) | `YIELD(Settlement, Maturity, Rate, Pr, Redemption, Frequency[, Basis])` | `Disponible` |
| [`YIELDDISC`](./yielddisc/) | `YIELDDISC(Settlement, Maturity, Pr, Redemption[, Basis])` | `Disponible` |
| [`YIELDMAT`](./yieldmat/) | `YIELDMAT(Settlement, Maturity, Issue, Rate, Pr[, Basis])` | `Disponible` |

## Hierarchies (5)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`PATH`](./path/) | `PATH(IdColumn, ParentColumn)` | `Disponible` |
| [`PATHCONTAINS`](./pathcontains/) | `PATHCONTAINS(Path, Item)` | `Disponible` |
| [`PATHITEM`](./pathitem/) | `PATHITEM(Path, Position[, Type])` | `Disponible` |
| [`PATHITEMREVERSE`](./pathitemreverse/) | `PATHITEMREVERSE(Path, Position[, Type])` | `Disponible` |
| [`PATHLENGTH`](./pathlength/) | `PATHLENGTH(Path)` | `Disponible` |

## Information (12)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`ISBLANK`](./isblank/) | `ISBLANK(Value)` | `Disponible` |
| [`ISBOOLEAN`](./isboolean/) | `ISBOOLEAN(Value)` | `Disponible` |
| [`ISDATETIME`](./isdatetime/) | `ISDATETIME(Value)` | `Disponible` |
| [`ISEMPTY`](./isempty/) | `ISEMPTY(Table)` | `Disponible` |
| [`ISEVEN`](./iseven/) | `ISEVEN(Number)` | `Disponible` |
| [`ISLOGICAL`](./islogical/) | `ISLOGICAL(Value)` | `Disponible` |
| [`ISNONTEXT`](./isnontext/) | `ISNONTEXT(Value)` | `Disponible` |
| [`ISNUMBER`](./isnumber/) | `ISNUMBER(Value)` | `Disponible` |
| [`ISNUMERIC`](./isnumeric/) | `ISNUMERIC(Value)` | `Disponible` |
| [`ISODD`](./isodd/) | `ISODD(Number)` | `Disponible` |
| [`ISSTRING`](./isstring/) | `ISSTRING(Value)` | `Disponible` |
| [`ISTEXT`](./istext/) | `ISTEXT(Value)` | `Disponible` |

## Logical (13)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`AND`](./and/) | `AND(Logical1, Logical2)` | `Disponible` |
| [`BLANK`](./blank/) | `BLANK()` | `Disponible` |
| [`COALESCE`](./coalesce/) | `COALESCE(Expr1, Expr2[, ...])` | `Disponible` |
| [`ERROR`](./error/) | `ERROR(Message)` | `Disponible` |
| [`FALSE`](./false/) | `FALSE()` | `Disponible` |
| [`IF`](./if/) | `IF(LogicalTest, ValueIfTrue[, ValueIfFalse])` | `Disponible` |
| [`IF.EAGER`](./if-eager/) | `IF.EAGER(LogicalTest, ValueIfTrue[, ValueIfFalse])` | `Disponible` |
| [`IFERROR`](./iferror/) | `IFERROR(Value, ValueIfError)` | `Disponible` |
| [`ISERROR`](./iserror/) | `ISERROR(Value)` | `Disponible` |
| [`NOT`](./not/) | `NOT(Logical)` | `Disponible` |
| [`OR`](./or/) | `OR(Logical1, Logical2)` | `Disponible` |
| [`SWITCH`](./switch/) | `SWITCH(Expression, Value1, Result1[, ...][, Else])` | `Disponible` |
| [`TRUE`](./true/) | `TRUE()` | `Disponible` |

## Math (55)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`ABS`](./abs/) | `ABS(Number)` | `Disponible` |
| [`ACOS`](./acos/) | `ACOS(Number)` | `Disponible` |
| [`ACOSH`](./acosh/) | `ACOSH(Number)` | `Disponible` |
| [`ACOT`](./acot/) | `ACOT(Number)` | `Disponible` |
| [`ACOTH`](./acoth/) | `ACOTH(Number)` | `Disponible` |
| [`ASIN`](./asin/) | `ASIN(Number)` | `Disponible` |
| [`ASINH`](./asinh/) | `ASINH(Number)` | `Disponible` |
| [`ATAN`](./atan/) | `ATAN(Number)` | `Disponible` |
| [`ATANH`](./atanh/) | `ATANH(Number)` | `Disponible` |
| [`BITAND`](./bitand/) | `BITAND(Number1, Number2)` | `Diferencia conocida` |
| [`BITLSHIFT`](./bitlshift/) | `BITLSHIFT(Number, ShiftAmount)` | `Diferencia conocida` |
| [`BITOR`](./bitor/) | `BITOR(Number1, Number2)` | `Diferencia conocida` |
| [`BITRSHIFT`](./bitrshift/) | `BITRSHIFT(Number, ShiftAmount)` | `Diferencia conocida` |
| [`BITXOR`](./bitxor/) | `BITXOR(Number1, Number2)` | `Diferencia conocida` |
| [`CEILING`](./ceiling/) | `CEILING(Number, Significance)` | `Disponible` |
| [`COMBIN`](./combin/) | `COMBIN(Number, NumberChosen)` | `Disponible` |
| [`COMBINA`](./combina/) | `COMBINA(Number, NumberChosen)` | `Disponible` |
| [`COS`](./cos/) | `COS(Number)` | `Disponible` |
| [`COSH`](./cosh/) | `COSH(Number)` | `Disponible` |
| [`COT`](./cot/) | `COT(Number)` | `Disponible` |
| [`COTH`](./coth/) | `COTH(Number)` | `Disponible` |
| [`DEGREES`](./degrees/) | `DEGREES(Angle)` | `Disponible` |
| [`DIVIDE`](./divide/) | `DIVIDE(Numerator, Denominator[, AlternateResult])` | `Disponible` |
| [`EVEN`](./even/) | `EVEN(Number)` | `Disponible` |
| [`EXP`](./exp/) | `EXP(Number)` | `Disponible` |
| [`FACT`](./fact/) | `FACT(Number)` | `Diferencia conocida` |
| [`FLOOR`](./floor/) | `FLOOR(Number, Significance)` | `Disponible` |
| [`GCD`](./gcd/) | `GCD(Number1, Number2)` | `Disponible` |
| [`INT`](./int/) | `INT(Number)` | `Disponible` |
| [`ISO.CEILING`](./iso-ceiling/) | `ISO.CEILING(Number[, Significance])` | `Disponible` |
| [`LCM`](./lcm/) | `LCM(Number1, Number2)` | `Disponible` |
| [`LN`](./ln/) | `LN(Number)` | `Disponible` |
| [`LOG`](./log/) | `LOG(Number[, Base])` | `Disponible` |
| [`LOG10`](./log10/) | `LOG10(Number)` | `Disponible` |
| [`MOD`](./mod/) | `MOD(Number, Divisor)` | `Disponible` |
| [`MROUND`](./mround/) | `MROUND(Number, Multiple)` | `Disponible` |
| [`ODD`](./odd/) | `ODD(Number)` | `Disponible` |
| [`PERMUT`](./permut/) | `PERMUT(Number, NumberChosen)` | `Disponible` |
| [`PI`](./pi/) | `PI()` | `Disponible` |
| [`POWER`](./power/) | `POWER(Number, Power)` | `Disponible` |
| [`QUOTIENT`](./quotient/) | `QUOTIENT(Numerator, Denominator)` | `Disponible` |
| [`RADIANS`](./radians/) | `RADIANS(Angle)` | `Disponible` |
| [`RAND`](./rand/) | `RAND()` | `Disponible` |
| [`RANDBETWEEN`](./randbetween/) | `RANDBETWEEN(Bottom, Top)` | `Disponible` |
| [`ROUND`](./round/) | `ROUND(Number, NumDigits)` | `Disponible` |
| [`ROUNDDOWN`](./rounddown/) | `ROUNDDOWN(Number, NumDigits)` | `Disponible` |
| [`ROUNDUP`](./roundup/) | `ROUNDUP(Number[, NumDigits])` | `Disponible` |
| [`SIGN`](./sign/) | `SIGN(Number)` | `Disponible` |
| [`SIN`](./sin/) | `SIN(Number)` | `Disponible` |
| [`SINH`](./sinh/) | `SINH(Number)` | `Disponible` |
| [`SQRT`](./sqrt/) | `SQRT(Number)` | `Disponible` |
| [`SQRTPI`](./sqrtpi/) | `SQRTPI(Number)` | `Disponible` |
| [`TAN`](./tan/) | `TAN(Number)` | `Disponible` |
| [`TANH`](./tanh/) | `TANH(Number)` | `Disponible` |
| [`TRUNC`](./trunc/) | `TRUNC(Number[, NumDigits])` | `Disponible` |

## Metadata (7)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`INFO.CALCULATIONGROUPS`](./info-calculationgroups/) | `INFO.CALCULATIONGROUPS()` | `Disponible` |
| [`INFO.CALCULATIONITEMS`](./info-calculationitems/) | `INFO.CALCULATIONITEMS()` | `Disponible` |
| [`INFO.COLUMNS`](./info-columns/) | `INFO.COLUMNS()` | `Disponible` |
| [`INFO.MEASURES`](./info-measures/) | `INFO.MEASURES()` | `Disponible` |
| [`INFO.RELATIONSHIPS`](./info-relationships/) | `INFO.RELATIONSHIPS()` | `Disponible` |
| [`INFO.ROLES`](./info-roles/) | `INFO.ROLES()` | `Disponible` |
| [`INFO.TABLES`](./info-tables/) | `INFO.TABLES()` | `Disponible` |

## Ranking & Window (9)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`INDEX`](./index-fn/) | `INDEX(Position[, Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])` | `Disponible` |
| [`MATCHBY`](./matchby/) | `MATCHBY(Column, ...)` | `Disponible` |
| [`OFFSET`](./offset/) | `OFFSET(Delta[, Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])` | `Disponible` |
| [`ORDERBY`](./orderby/) | `ORDERBY(Expr[, ASC|DESC], ...)` | `Disponible` |
| [`PARTITIONBY`](./partitionby/) | `PARTITIONBY(Column, ...)` | `Disponible` |
| [`RANK`](./rank/) | `RANK([Ties][, Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])` | `Disponible` |
| [`RANKX`](./rankx/) | `RANKX(Table, Expression[, Value][, Order][, Ties])` | `Disponible` |
| [`ROWNUMBER`](./rownumber/) | `ROWNUMBER([Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])` | `Disponible` |
| [`WINDOW`](./window/) | `WINDOW(From[, FromType], To[, ToType][, Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])` | `Disponible` |

## Relationship (4)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`CROSSFILTER`](./crossfilter/) | `CROSSFILTER(Column1, Column2, Direction)` | `Disponible` |
| [`RELATED`](./related/) | `RELATED(Table[Column])` | `Disponible` |
| [`RELATEDTABLE`](./relatedtable/) | `RELATEDTABLE(Table)` | `Disponible` |
| [`USERELATIONSHIP`](./userelationship/) | `USERELATIONSHIP(Column1, Column2)` | `Disponible` |

## Search & Lookup (3)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`CONTAINS`](./contains/) | `CONTAINS(Table, Column, Value, ...)` | `Disponible` |
| [`CONTAINSROW`](./containsrow/) | `CONTAINSROW(Table, Value, ...)` | `Disponible` |
| [`LOOKUPVALUE`](./lookupvalue/) | `LOOKUPVALUE(ResultCol, SearchCol, SearchVal, ...[, AltResult])` | `Disponible` |

## Security (2)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`USERNAME`](./username/) | `USERNAME()` | `Disponible` |
| [`USERPRINCIPALNAME`](./userprincipalname/) | `USERPRINCIPALNAME()` | `Disponible` |

## Table Manipulation (27)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`ADDCOLUMNS`](./addcolumns/) | `ADDCOLUMNS(Table, Name, Expression, ...)` | `Disponible` |
| [`ADDMISSINGITEMS`](./addmissingitems/) | `ADDMISSINGITEMS([ShowAllCol...], SummarizeColumnsExpr, ...)` | `Diferencia conocida` |
| [`CROSSJOIN`](./crossjoin/) | `CROSSJOIN(Table1, Table2, ...)` | `Disponible` |
| [`CURRENTGROUP`](./currentgroup/) | `CURRENTGROUP()` | `Disponible` |
| [`DATATABLE`](./datatable/) | `DATATABLE(ColName, Type, ..., {rows})` | `Diferencia conocida` |
| [`EXCEPT`](./except/) | `EXCEPT(Table1, Table2)` | `Disponible` |
| [`FILTER`](./filter/) | `FILTER(Table, Condition)` | `Disponible` |
| [`GENERATE`](./generate/) | `GENERATE(Table1, Table2)` | `Disponible` |
| [`GENERATEALL`](./generateall/) | `GENERATEALL(Table1, Table2)` | `Disponible` |
| [`GENERATESERIES`](./generateseries/) | `GENERATESERIES(Start, End[, Increment])` | `Disponible` |
| [`GROUPBY`](./groupby/) | `GROUPBY(Table[, GroupCol...][, Name, Expr(CURRENTGROUP())...])` | `Disponible` |
| [`IGNORE`](./ignore/) | `IGNORE(Expression)` | `Disponible` |
| [`INTERSECT`](./intersect/) | `INTERSECT(Table1, Table2)` | `Disponible` |
| [`NATURALINNERJOIN`](./naturalinnerjoin/) | `NATURALINNERJOIN(Left, Right)` | `Disponible` |
| [`NATURALLEFTOUTERJOIN`](./naturalleftouterjoin/) | `NATURALLEFTOUTERJOIN(Left, Right)` | `Disponible` |
| [`NONVISUAL`](./nonvisual/) | `NONVISUAL(FilterTable)` | `Disponible` |
| [`ROLLUP`](./rollup/) | `ROLLUP(Column, ...)` | `Disponible` |
| [`ROLLUPADDISSUBTOTAL`](./rollupaddissubtotal/) | `ROLLUPADDISSUBTOTAL([GrandTotalFilter,] Col, Name, ...)` | `Disponible` |
| [`ROLLUPGROUP`](./rollupgroup/) | `ROLLUPGROUP(Column, ...)` | `Disponible` |
| [`ROLLUPISSUBTOTAL`](./rollupissubtotal/) | `ROLLUPISSUBTOTAL(GroupCol, IsSubtotalCol, ...)` | `Diferencia conocida` |
| [`ROW`](./row/) | `ROW(Name, Expression, ...)` | `Diferencia conocida` |
| [`SELECTCOLUMNS`](./selectcolumns/) | `SELECTCOLUMNS(Table, Name, Expression, ...)` | `Disponible` |
| [`SUBSTITUTEWITHINDEX`](./substitutewithindex/) | `SUBSTITUTEWITHINDEX(Table, IndexColName, IndexTable[, OrderExpr, Dir...])` | `Disponible` |
| [`SUMMARIZE`](./summarize/) | `SUMMARIZE(Table[, GroupCol...][, ROLLUP(...)][, Name, Expr...])` | `Disponible` |
| [`SUMMARIZECOLUMNS`](./summarizecolumns/) | `SUMMARIZECOLUMNS([GroupCol...][, FilterTable...][, Name, Expr...])` | `Diferencia conocida` |
| [`TOPN`](./topn/) | `TOPN(N, Table[, OrderExpr, Order...])` | `Disponible` |
| [`UNION`](./union/) | `UNION(Table1, Table2, ...)` | `Disponible` |

## Text (21)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`COMBINEVALUES`](./combinevalues/) | `COMBINEVALUES(Delimiter, Expr1, Expr2[, ...])` | `Disponible` |
| [`CONCATENATE`](./concatenate/) | `CONCATENATE(Text1, Text2)` | `Disponible` |
| [`CONTAINSSTRING`](./containsstring/) | `CONTAINSSTRING(WithinText, FindText)` | `Disponible` |
| [`CONTAINSSTRINGEXACT`](./containsstringexact/) | `CONTAINSSTRINGEXACT(WithinText, FindText)` | `Disponible` |
| [`EXACT`](./exact/) | `EXACT(Text1, Text2)` | `Disponible` |
| [`FIND`](./find/) | `FIND(FindText, WithinText[, StartNum][, NotFoundValue])` | `Disponible` |
| [`FIXED`](./fixed/) | `FIXED(Number[, Decimals][, NoCommas])` | `Diferencia conocida` |
| [`FORMAT`](./format/) | `FORMAT(Value, FormatString[, LocaleName])` | `Diferencia conocida` |
| [`LEFT`](./left/) | `LEFT(Text[, NumChars])` | `Disponible` |
| [`LEN`](./len/) | `LEN(Text)` | `Disponible` |
| [`LOWER`](./lower/) | `LOWER(Text)` | `Disponible` |
| [`MID`](./mid/) | `MID(Text, StartNum, NumChars)` | `Disponible` |
| [`REPLACE`](./replace/) | `REPLACE(OldText, StartNum, NumChars, NewText)` | `Disponible` |
| [`REPT`](./rept/) | `REPT(Text, NumberTimes)` | `Disponible` |
| [`RIGHT`](./right/) | `RIGHT(Text[, NumChars])` | `Disponible` |
| [`SEARCH`](./search/) | `SEARCH(FindText, WithinText[, StartNum][, NotFoundValue])` | `Disponible` |
| [`SUBSTITUTE`](./substitute/) | `SUBSTITUTE(Text, OldText, NewText[, InstanceNum])` | `Disponible` |
| [`TRIM`](./trim/) | `TRIM(Text)` | `Disponible` |
| [`UNICHAR`](./unichar/) | `UNICHAR(Number)` | `Disponible` |
| [`UNICODE`](./unicode/) | `UNICODE(Text)` | `Disponible` |
| [`UPPER`](./upper/) | `UPPER(Text)` | `Disponible` |

## Time Intelligence (43)

| Funcion | Sintaxis | Compatibilidad |
|---|---|---|
| [`CALENDAR`](./calendar/) | `CALENDAR(StartDate, EndDate)` | `Disponible` |
| [`CALENDARAUTO`](./calendarauto/) | `CALENDARAUTO([FiscalYearEndMonth])` | `Disponible` |
| [`CLOSINGBALANCEMONTH`](./closingbalancemonth/) | `CLOSINGBALANCEMONTH(Expression, Dates[, Filter])` | `Diferencia conocida` |
| [`CLOSINGBALANCEQUARTER`](./closingbalancequarter/) | `CLOSINGBALANCEQUARTER(Expression, Dates[, Filter])` | `Diferencia conocida` |
| [`CLOSINGBALANCEWEEK`](./closingbalanceweek/) | `CLOSINGBALANCEWEEK(Expression, Dates[, Filter])` | `Diferencia conocida` |
| [`CLOSINGBALANCEYEAR`](./closingbalanceyear/) | `CLOSINGBALANCEYEAR(Expression, Dates[, Filter][, YearEndDate])` | `Diferencia conocida` |
| [`DATEADD`](./dateadd/) | `DATEADD(Dates, NumberOfIntervals, Interval)` | `Disponible` |
| [`DATESBETWEEN`](./datesbetween/) | `DATESBETWEEN(Dates, StartDate, EndDate)` | `Disponible` |
| [`DATESINPERIOD`](./datesinperiod/) | `DATESINPERIOD(Dates, StartDate, NumberOfIntervals, Interval)` | `Disponible` |
| [`DATESMTD`](./datesmtd/) | `DATESMTD(Dates)` | `Disponible` |
| [`DATESQTD`](./datesqtd/) | `DATESQTD(Dates)` | `Disponible` |
| [`DATESWTD`](./dateswtd/) | `DATESWTD(Dates)` | `Diferencia conocida` |
| [`DATESYTD`](./datesytd/) | `DATESYTD(Dates[, YearEndDate])` | `Disponible` |
| [`ENDOFMONTH`](./endofmonth/) | `ENDOFMONTH(Dates)` | `Disponible` |
| [`ENDOFQUARTER`](./endofquarter/) | `ENDOFQUARTER(Dates)` | `Disponible` |
| [`ENDOFWEEK`](./endofweek/) | `ENDOFWEEK(Dates)` | `Diferencia conocida` |
| [`ENDOFYEAR`](./endofyear/) | `ENDOFYEAR(Dates[, YearEndDate])` | `Disponible` |
| [`FIRSTDATE`](./firstdate/) | `FIRSTDATE(Dates)` | `Disponible` |
| [`LASTDATE`](./lastdate/) | `LASTDATE(Dates)` | `Disponible` |
| [`NEXTDAY`](./nextday/) | `NEXTDAY(Dates)` | `Disponible` |
| [`NEXTMONTH`](./nextmonth/) | `NEXTMONTH(Dates)` | `Disponible` |
| [`NEXTQUARTER`](./nextquarter/) | `NEXTQUARTER(Dates)` | `Disponible` |
| [`NEXTWEEK`](./nextweek/) | `NEXTWEEK(Dates)` | `Diferencia conocida` |
| [`NEXTYEAR`](./nextyear/) | `NEXTYEAR(Dates[, YearEndDate])` | `Disponible` |
| [`OPENINGBALANCEMONTH`](./openingbalancemonth/) | `OPENINGBALANCEMONTH(Expression, Dates[, Filter])` | `Diferencia conocida` |
| [`OPENINGBALANCEQUARTER`](./openingbalancequarter/) | `OPENINGBALANCEQUARTER(Expression, Dates[, Filter])` | `Diferencia conocida` |
| [`OPENINGBALANCEWEEK`](./openingbalanceweek/) | `OPENINGBALANCEWEEK(Expression, Dates[, Filter])` | `Diferencia conocida` |
| [`OPENINGBALANCEYEAR`](./openingbalanceyear/) | `OPENINGBALANCEYEAR(Expression, Dates[, Filter][, YearEndDate])` | `Diferencia conocida` |
| [`PARALLELPERIOD`](./parallelperiod/) | `PARALLELPERIOD(Dates, NumberOfIntervals, Interval)` | `Disponible` |
| [`PREVIOUSDAY`](./previousday/) | `PREVIOUSDAY(Dates)` | `Disponible` |
| [`PREVIOUSMONTH`](./previousmonth/) | `PREVIOUSMONTH(Dates)` | `Disponible` |
| [`PREVIOUSQUARTER`](./previousquarter/) | `PREVIOUSQUARTER(Dates)` | `Disponible` |
| [`PREVIOUSWEEK`](./previousweek/) | `PREVIOUSWEEK(Dates)` | `Diferencia conocida` |
| [`PREVIOUSYEAR`](./previousyear/) | `PREVIOUSYEAR(Dates[, YearEndDate])` | `Disponible` |
| [`SAMEPERIODLASTYEAR`](./sameperiodlastyear/) | `SAMEPERIODLASTYEAR(Dates)` | `Disponible` |
| [`STARTOFMONTH`](./startofmonth/) | `STARTOFMONTH(Dates)` | `Disponible` |
| [`STARTOFQUARTER`](./startofquarter/) | `STARTOFQUARTER(Dates)` | `Disponible` |
| [`STARTOFWEEK`](./startofweek/) | `STARTOFWEEK(Dates)` | `Diferencia conocida` |
| [`STARTOFYEAR`](./startofyear/) | `STARTOFYEAR(Dates[, YearEndDate])` | `Disponible` |
| [`TOTALMTD`](./totalmtd/) | `TOTALMTD(Expression, Dates[, Filter])` | `Disponible` |
| [`TOTALQTD`](./totalqtd/) | `TOTALQTD(Expression, Dates[, Filter])` | `Disponible` |
| [`TOTALWTD`](./totalwtd/) | `TOTALWTD(Expression, Dates[, Filter])` | `Disponible` |
| [`TOTALYTD`](./totalytd/) | `TOTALYTD(Expression, Dates[, Filter][, YearEndDate])` | `Disponible` |
