---
title: Ravel DAX Function Reference
description: "Complete reference of 352 implemented DAX and Ravel extension functions."
sidebar:
  label: Functions
---

Complete reference of 352 implemented DAX and Ravel extension functions.

## Aggregation & Statistical (43)

| Function | Signature | Compatibility |
|---|---|---|
| [`AVERAGE`](./average/) | `AVERAGE(Table[Column])` | `Available` |
| [`AVERAGEA`](./averagea/) | `AVERAGEA(Table[Column])` | `Available` |
| [`AVERAGEX`](./averagex/) | `AVERAGEX(Table, Expression)` | `Available` |
| [`CONCATENATEX`](./concatenatex/) | `CONCATENATEX(Table, Expression[, Delimiter][, OrderExpr, Order...])` | `Available` |
| [`CORREL`](./correl/) | `CORREL(Table[X], Table[Y])` | `Decode BI extension` |
| [`COUNT`](./count/) | `COUNT(Table[Column])` | `Available` |
| [`COUNTA`](./counta/) | `COUNTA(Table[Column])` | `Available` |
| [`COUNTAX`](./countax/) | `COUNTAX(Table, Expression)` | `Available` |
| [`COUNTBLANK`](./countblank/) | `COUNTBLANK(Table[Column])` | `Available` |
| [`COUNTROWS`](./countrows/) | `COUNTROWS(Table)` | `Available` |
| [`COUNTX`](./countx/) | `COUNTX(Table, Expression)` | `Available` |
| [`DISTINCTCOUNT`](./distinctcount/) | `DISTINCTCOUNT(Table[Column])` | `Available` |
| [`DISTINCTCOUNTNOBLANK`](./distinctcountnoblank/) | `DISTINCTCOUNTNOBLANK(Table[Column])` | `Available` |
| [`FIRSTNONBLANK`](./firstnonblank/) | `FIRSTNONBLANK(Column, Expression)` | `Available` |
| [`FIRSTNONBLANKVALUE`](./firstnonblankvalue/) | `FIRSTNONBLANKVALUE(Column, Expression)` | `Available` |
| [`GEOMEAN`](./geomean/) | `GEOMEAN(Table[Column])` | `Available` |
| [`GEOMEANX`](./geomeanx/) | `GEOMEANX(Table, Expression)` | `Available` |
| [`HARMEAN`](./harmean/) | `HARMEAN(Table[Column])` | `Available` |
| [`HARMEANX`](./harmeanx/) | `HARMEANX(Table, Expression)` | `Available` |
| [`LASTNONBLANK`](./lastnonblank/) | `LASTNONBLANK(Column, Expression)` | `Available` |
| [`LASTNONBLANKVALUE`](./lastnonblankvalue/) | `LASTNONBLANKVALUE(Column, Expression)` | `Available` |
| [`MAX`](./max/) | `MAX(Table[Column]) or MAX(n1, ...)` | `Available` |
| [`MAXA`](./maxa/) | `MAXA(Table[Column])` | `Available` |
| [`MAXX`](./maxx/) | `MAXX(Table, Expression)` | `Available` |
| [`MEDIAN`](./median/) | `MEDIAN(Table[Column])` | `Available` |
| [`MEDIANX`](./medianx/) | `MEDIANX(Table, Expression)` | `Available` |
| [`MIN`](./min/) | `MIN(Table[Column]) or MIN(n1, ...)` | `Available` |
| [`MINA`](./mina/) | `MINA(Table[Column])` | `Available` |
| [`MINX`](./minx/) | `MINX(Table, Expression)` | `Available` |
| [`PERCENTILE.EXC`](./percentile-exc/) | `PERCENTILE.EXC(Table[Column], k)` | `Available` |
| [`PERCENTILE.INC`](./percentile-inc/) | `PERCENTILE.INC(Table[Column], k)` | `Available` |
| [`PRODUCT`](./product/) | `PRODUCT(Table[Column])` | `Available` |
| [`PRODUCTX`](./productx/) | `PRODUCTX(Table, Expression)` | `Available` |
| [`STDEV.P`](./stdev-p/) | `STDEV.P(Table[Column])` | `Available` |
| [`STDEV.S`](./stdev-s/) | `STDEV.S(Table[Column])` | `Available` |
| [`STDEVX.P`](./stdevx-p/) | `STDEVX.P(Table, Expression)` | `Available` |
| [`STDEVX.S`](./stdevx-s/) | `STDEVX.S(Table, Expression)` | `Available` |
| [`SUM`](./sum/) | `SUM(Table[Column]) or SUM(n1, ...)` | `Available` |
| [`SUMX`](./sumx/) | `SUMX(Table, Expression)` | `Available` |
| [`VAR.P`](./var-p/) | `VAR.P(Table[Column])` | `Available` |
| [`VAR.S`](./var-s/) | `VAR.S(Table[Column])` | `Available` |
| [`VARX.P`](./varx-p/) | `VARX.P(Table, Expression)` | `Available` |
| [`VARX.S`](./varx-s/) | `VARX.S(Table, Expression)` | `Available` |

## Calculation Groups (4)

| Function | Signature | Compatibility |
|---|---|---|
| [`ISSELECTEDMEASURE`](./isselectedmeasure/) | `ISSELECTEDMEASURE(M1, ...)` | `Available` |
| [`SELECTEDMEASURE`](./selectedmeasure/) | `SELECTEDMEASURE()` | `Available` |
| [`SELECTEDMEASUREFORMATSTRING`](./selectedmeasureformatstring/) | `SELECTEDMEASUREFORMATSTRING()` | `Available` |
| [`SELECTEDMEASURENAME`](./selectedmeasurename/) | `SELECTEDMEASURENAME()` | `Available` |

## Conversion (3)

| Function | Signature | Compatibility |
|---|---|---|
| [`CONVERT`](./convert/) | `CONVERT(Expression, Datatype)` | `Known difference` |
| [`CURRENCY`](./currency/) | `CURRENCY(Value)` | `Available` |
| [`VALUE`](./value/) | `VALUE(Text)` | `Known difference` |

## Date & Time (26)

| Function | Signature | Compatibility |
|---|---|---|
| [`DATE`](./date/) | `DATE(Year, Month, Day)` | `Available` |
| [`DATEDIFF`](./datediff/) | `DATEDIFF(Date1, Date2, Interval)` | `Available` |
| [`DATETRUNC`](./datetrunc/) | `DATETRUNC(Date, Granularity)` | `Available` |
| [`DATEVALUE`](./datevalue/) | `DATEVALUE(DateText)` | `Known difference` |
| [`DAY`](./day/) | `DAY(Date)` | `Available` |
| [`EDATE`](./edate/) | `EDATE(StartDate, Months)` | `Available` |
| [`EOMONTH`](./eomonth/) | `EOMONTH(StartDate, Months)` | `Available` |
| [`HOUR`](./hour/) | `HOUR(DateTime)` | `Known difference` |
| [`MINUTE`](./minute/) | `MINUTE(DateTime)` | `Known difference` |
| [`MONTH`](./month/) | `MONTH(Date)` | `Available` |
| [`NETWORKDAYS`](./networkdays/) | `NETWORKDAYS(StartDate, EndDate[, Weekend][, Holidays])` | `Available` |
| [`NETWORKDAYS.INTL`](./networkdays-intl/) | `NETWORKDAYS.INTL(StartDate, EndDate[, Weekend][, Holidays])` | `Available` |
| [`NOW`](./now/) | `NOW()` | `Known difference` |
| [`QUARTER`](./quarter/) | `QUARTER(Date)` | `Available` |
| [`SECOND`](./second/) | `SECOND(DateTime)` | `Known difference` |
| [`TIME`](./time/) | `TIME(Hour, Minute, Second)` | `Available` |
| [`TIMEVALUE`](./timevalue/) | `TIMEVALUE(TimeText)` | `Known difference` |
| [`TODAY`](./today/) | `TODAY()` | `Known difference` |
| [`UTCNOW`](./utcnow/) | `UTCNOW()` | `Known difference` |
| [`UTCTODAY`](./utctoday/) | `UTCTODAY()` | `Known difference` |
| [`WEEKDAY`](./weekday/) | `WEEKDAY(Date[, ReturnType])` | `Available` |
| [`WEEKNUM`](./weeknum/) | `WEEKNUM(Date[, ReturnType])` | `Available` |
| [`WORKDAY`](./workday/) | `WORKDAY(StartDate, Days[, Weekend][, Holidays])` | `Available` |
| [`WORKDAY.INTL`](./workday-intl/) | `WORKDAY.INTL(StartDate, Days[, Weekend][, Holidays])` | `Available` |
| [`YEAR`](./year/) | `YEAR(Date)` | `Available` |
| [`YEARFRAC`](./yearfrac/) | `YEARFRAC(StartDate, EndDate[, Basis])` | `Available` |

## Filter & Context (22)

| Function | Signature | Compatibility |
|---|---|---|
| [`ALL`](./all/) | `ALL([Table | Column, ...])` | `Available` |
| [`ALLCROSSFILTERED`](./allcrossfiltered/) | `ALLCROSSFILTERED(Table)` | `Partial support` |
| [`ALLEXCEPT`](./allexcept/) | `ALLEXCEPT(Table, Column1, ...)` | `Available` |
| [`ALLNOBLANKROW`](./allnoblankrow/) | `ALLNOBLANKROW(Table | Column)` | `Available` |
| [`ALLSELECTED`](./allselected/) | `ALLSELECTED([Table | Column, ...])` | `Known difference` |
| [`CALCULATE`](./calculate/) | `CALCULATE(Expression[, Filter1, ...])` | `Available` |
| [`CALCULATETABLE`](./calculatetable/) | `CALCULATETABLE(Table[, Filter1, ...])` | `Available` |
| [`DISTINCT`](./distinct/) | `DISTINCT(Table | Column)` | `Available` |
| [`EARLIER`](./earlier/) | `EARLIER(Column[, Number])` | `Available` |
| [`EARLIEST`](./earliest/) | `EARLIEST(Column)` | `Available` |
| [`FILTERS`](./filters/) | `FILTERS(Column)` | `Available` |
| [`HASONEFILTER`](./hasonefilter/) | `HASONEFILTER(Column)` | `Available` |
| [`HASONEVALUE`](./hasonevalue/) | `HASONEVALUE(Column)` | `Available` |
| [`ISCROSSFILTERED`](./iscrossfiltered/) | `ISCROSSFILTERED(Table | Column)` | `Available` |
| [`ISFILTERED`](./isfiltered/) | `ISFILTERED(Table | Column)` | `Available` |
| [`ISINSCOPE`](./isinscope/) | `ISINSCOPE(Column)` | `Available` |
| [`ISSUBTOTAL`](./issubtotal/) | `ISSUBTOTAL(Column)` | `Available` |
| [`KEEPFILTERS`](./keepfilters/) | `KEEPFILTERS(Filter)` | `Available` |
| [`REMOVEFILTERS`](./removefilters/) | `REMOVEFILTERS([Table | Column, ...])` | `Available` |
| [`SELECTEDVALUE`](./selectedvalue/) | `SELECTEDVALUE(Column[, AlternateResult])` | `Available` |
| [`TREATAS`](./treatas/) | `TREATAS(Table, TargetColumn1, ...)` | `Available` |
| [`VALUES`](./values/) | `VALUES(Table | Column)` | `Available` |

## Financial (53)

| Function | Signature | Compatibility |
|---|---|---|
| [`ACCRINT`](./accrint/) | `ACCRINT(Issue, FirstInterest, Settlement, Rate, Par, Frequency[, Basis][, CalcMethod])` | `Available` |
| [`ACCRINTM`](./accrintm/) | `ACCRINTM(Issue, Settlement, Rate, Par[, Basis])` | `Available` |
| [`AMORDEGRC`](./amordegrc/) | `AMORDEGRC(Cost, DatePurchased, FirstPeriod, Salvage, Period, Rate[, Basis])` | `Available` |
| [`AMORLINC`](./amorlinc/) | `AMORLINC(Cost, DatePurchased, FirstPeriod, Salvage, Period, Rate[, Basis])` | `Available` |
| [`COUPDAYBS`](./coupdaybs/) | `COUPDAYBS(Settlement, Maturity, Frequency[, Basis])` | `Available` |
| [`COUPDAYS`](./coupdays/) | `COUPDAYS(Settlement, Maturity, Frequency[, Basis])` | `Available` |
| [`COUPDAYSNC`](./coupdaysnc/) | `COUPDAYSNC(Settlement, Maturity, Frequency[, Basis])` | `Available` |
| [`COUPNCD`](./coupncd/) | `COUPNCD(Settlement, Maturity, Frequency[, Basis])` | `Available` |
| [`COUPNUM`](./coupnum/) | `COUPNUM(Settlement, Maturity, Frequency[, Basis])` | `Available` |
| [`COUPPCD`](./couppcd/) | `COUPPCD(Settlement, Maturity, Frequency[, Basis])` | `Available` |
| [`CUMIPMT`](./cumipmt/) | `CUMIPMT(Rate, Nper, Pv, StartPeriod, EndPeriod, Type)` | `Available` |
| [`CUMPRINC`](./cumprinc/) | `CUMPRINC(Rate, Nper, Pv, StartPeriod, EndPeriod, Type)` | `Available` |
| [`DB`](./db/) | `DB(Cost, Salvage, Life, Period[, Month])` | `Available` |
| [`DDB`](./ddb/) | `DDB(Cost, Salvage, Life, Period[, Factor])` | `Available` |
| [`DISC`](./disc/) | `DISC(Settlement, Maturity, Pr, Redemption[, Basis])` | `Available` |
| [`DOLLARDE`](./dollarde/) | `DOLLARDE(FractionalDollar, Fraction)` | `Available` |
| [`DOLLARFR`](./dollarfr/) | `DOLLARFR(DecimalDollar, Fraction)` | `Available` |
| [`DURATION`](./duration/) | `DURATION(Settlement, Maturity, Coupon, Yld, Frequency[, Basis])` | `Available` |
| [`EFFECT`](./effect/) | `EFFECT(NominalRate, Npery)` | `Available` |
| [`FV`](./fv/) | `FV(Rate, Nper, Pmt[, Pv][, Type])` | `Available` |
| [`INTRATE`](./intrate/) | `INTRATE(Settlement, Maturity, Investment, Redemption[, Basis])` | `Available` |
| [`IPMT`](./ipmt/) | `IPMT(Rate, Per, Nper, Pv[, Fv][, Type])` | `Available` |
| [`IRR`](./irr/) | `IRR(Table, Values[, Guess])` | `Decode BI extension` |
| [`ISPMT`](./ispmt/) | `ISPMT(Rate, Per, Nper, Pv)` | `Available` |
| [`MDURATION`](./mduration/) | `MDURATION(Settlement, Maturity, Coupon, Yld, Frequency[, Basis])` | `Available` |
| [`NOMINAL`](./nominal/) | `NOMINAL(EffectRate, Npery)` | `Available` |
| [`NPER`](./nper/) | `NPER(Rate, Pmt, Pv[, Fv][, Type])` | `Available` |
| [`NPV`](./npv/) | `NPV(Table, Values, Rate)` | `Decode BI extension` |
| [`ODDFPRICE`](./oddfprice/) | `ODDFPRICE(Settlement, Maturity, Issue, FirstCoupon, Rate, Yld, Redemption, Frequency[, Basis])` | `Available` |
| [`ODDFYIELD`](./oddfyield/) | `ODDFYIELD(Settlement, Maturity, Issue, FirstCoupon, Rate, Pr, Redemption, Frequency[, Basis])` | `Available` |
| [`ODDLPRICE`](./oddlprice/) | `ODDLPRICE(Settlement, Maturity, LastInterest, Rate, Yld, Redemption, Frequency[, Basis])` | `Available` |
| [`ODDLYIELD`](./oddlyield/) | `ODDLYIELD(Settlement, Maturity, LastInterest, Rate, Pr, Redemption, Frequency[, Basis])` | `Available` |
| [`PDURATION`](./pduration/) | `PDURATION(Rate, Pv, Fv)` | `Available` |
| [`PMT`](./pmt/) | `PMT(Rate, Nper, Pv[, Fv][, Type])` | `Available` |
| [`PPMT`](./ppmt/) | `PPMT(Rate, Per, Nper, Pv[, Fv][, Type])` | `Available` |
| [`PRICE`](./price/) | `PRICE(Settlement, Maturity, Rate, Yld, Redemption, Frequency[, Basis])` | `Available` |
| [`PRICEDISC`](./pricedisc/) | `PRICEDISC(Settlement, Maturity, Discount, Redemption[, Basis])` | `Available` |
| [`PRICEMAT`](./pricemat/) | `PRICEMAT(Settlement, Maturity, Issue, Rate, Yld[, Basis])` | `Available` |
| [`PV`](./pv/) | `PV(Rate, Nper, Pmt[, Fv][, Type])` | `Available` |
| [`RATE`](./rate/) | `RATE(Nper, Pmt, Pv[, Fv][, Type][, Guess])` | `Available` |
| [`RECEIVED`](./received/) | `RECEIVED(Settlement, Maturity, Investment, Discount[, Basis])` | `Available` |
| [`RRI`](./rri/) | `RRI(Nper, Pv, Fv)` | `Available` |
| [`SLN`](./sln/) | `SLN(Cost, Salvage, Life)` | `Available` |
| [`SYD`](./syd/) | `SYD(Cost, Salvage, Life, Per)` | `Available` |
| [`TBILLEQ`](./tbilleq/) | `TBILLEQ(Settlement, Maturity, Discount)` | `Available` |
| [`TBILLPRICE`](./tbillprice/) | `TBILLPRICE(Settlement, Maturity, Discount)` | `Available` |
| [`TBILLYIELD`](./tbillyield/) | `TBILLYIELD(Settlement, Maturity, Pr)` | `Available` |
| [`VDB`](./vdb/) | `VDB(Cost, Salvage, Life, StartPeriod, EndPeriod[, Factor][, NoSwitch])` | `Available` |
| [`XIRR`](./xirr/) | `XIRR(Table, Values, Dates[, Guess][, AltResult])` | `Available` |
| [`XNPV`](./xnpv/) | `XNPV(Table, Values, Dates, Rate)` | `Available` |
| [`YIELD`](./yield/) | `YIELD(Settlement, Maturity, Rate, Pr, Redemption, Frequency[, Basis])` | `Available` |
| [`YIELDDISC`](./yielddisc/) | `YIELDDISC(Settlement, Maturity, Pr, Redemption[, Basis])` | `Available` |
| [`YIELDMAT`](./yieldmat/) | `YIELDMAT(Settlement, Maturity, Issue, Rate, Pr[, Basis])` | `Available` |

## Hierarchies (5)

| Function | Signature | Compatibility |
|---|---|---|
| [`PATH`](./path/) | `PATH(IdColumn, ParentColumn)` | `Available` |
| [`PATHCONTAINS`](./pathcontains/) | `PATHCONTAINS(Path, Item)` | `Available` |
| [`PATHITEM`](./pathitem/) | `PATHITEM(Path, Position[, Type])` | `Available` |
| [`PATHITEMREVERSE`](./pathitemreverse/) | `PATHITEMREVERSE(Path, Position[, Type])` | `Available` |
| [`PATHLENGTH`](./pathlength/) | `PATHLENGTH(Path)` | `Available` |

## Information (12)

| Function | Signature | Compatibility |
|---|---|---|
| [`ISBLANK`](./isblank/) | `ISBLANK(Value)` | `Available` |
| [`ISBOOLEAN`](./isboolean/) | `ISBOOLEAN(Value)` | `Available` |
| [`ISDATETIME`](./isdatetime/) | `ISDATETIME(Value)` | `Available` |
| [`ISEMPTY`](./isempty/) | `ISEMPTY(Table)` | `Available` |
| [`ISEVEN`](./iseven/) | `ISEVEN(Number)` | `Available` |
| [`ISLOGICAL`](./islogical/) | `ISLOGICAL(Value)` | `Available` |
| [`ISNONTEXT`](./isnontext/) | `ISNONTEXT(Value)` | `Available` |
| [`ISNUMBER`](./isnumber/) | `ISNUMBER(Value)` | `Available` |
| [`ISNUMERIC`](./isnumeric/) | `ISNUMERIC(Value)` | `Available` |
| [`ISODD`](./isodd/) | `ISODD(Number)` | `Available` |
| [`ISSTRING`](./isstring/) | `ISSTRING(Value)` | `Available` |
| [`ISTEXT`](./istext/) | `ISTEXT(Value)` | `Available` |

## Logical (13)

| Function | Signature | Compatibility |
|---|---|---|
| [`AND`](./and/) | `AND(Logical1, Logical2)` | `Available` |
| [`BLANK`](./blank/) | `BLANK()` | `Available` |
| [`COALESCE`](./coalesce/) | `COALESCE(Expr1, Expr2[, ...])` | `Available` |
| [`ERROR`](./error/) | `ERROR(Message)` | `Available` |
| [`FALSE`](./false/) | `FALSE()` | `Available` |
| [`IF`](./if/) | `IF(LogicalTest, ValueIfTrue[, ValueIfFalse])` | `Available` |
| [`IF.EAGER`](./if-eager/) | `IF.EAGER(LogicalTest, ValueIfTrue[, ValueIfFalse])` | `Available` |
| [`IFERROR`](./iferror/) | `IFERROR(Value, ValueIfError)` | `Available` |
| [`ISERROR`](./iserror/) | `ISERROR(Value)` | `Available` |
| [`NOT`](./not/) | `NOT(Logical)` | `Available` |
| [`OR`](./or/) | `OR(Logical1, Logical2)` | `Available` |
| [`SWITCH`](./switch/) | `SWITCH(Expression, Value1, Result1[, ...][, Else])` | `Available` |
| [`TRUE`](./true/) | `TRUE()` | `Available` |

## Math (55)

| Function | Signature | Compatibility |
|---|---|---|
| [`ABS`](./abs/) | `ABS(Number)` | `Available` |
| [`ACOS`](./acos/) | `ACOS(Number)` | `Available` |
| [`ACOSH`](./acosh/) | `ACOSH(Number)` | `Available` |
| [`ACOT`](./acot/) | `ACOT(Number)` | `Available` |
| [`ACOTH`](./acoth/) | `ACOTH(Number)` | `Available` |
| [`ASIN`](./asin/) | `ASIN(Number)` | `Available` |
| [`ASINH`](./asinh/) | `ASINH(Number)` | `Available` |
| [`ATAN`](./atan/) | `ATAN(Number)` | `Available` |
| [`ATANH`](./atanh/) | `ATANH(Number)` | `Available` |
| [`BITAND`](./bitand/) | `BITAND(Number1, Number2)` | `Known difference` |
| [`BITLSHIFT`](./bitlshift/) | `BITLSHIFT(Number, ShiftAmount)` | `Known difference` |
| [`BITOR`](./bitor/) | `BITOR(Number1, Number2)` | `Known difference` |
| [`BITRSHIFT`](./bitrshift/) | `BITRSHIFT(Number, ShiftAmount)` | `Known difference` |
| [`BITXOR`](./bitxor/) | `BITXOR(Number1, Number2)` | `Known difference` |
| [`CEILING`](./ceiling/) | `CEILING(Number, Significance)` | `Available` |
| [`COMBIN`](./combin/) | `COMBIN(Number, NumberChosen)` | `Available` |
| [`COMBINA`](./combina/) | `COMBINA(Number, NumberChosen)` | `Available` |
| [`COS`](./cos/) | `COS(Number)` | `Available` |
| [`COSH`](./cosh/) | `COSH(Number)` | `Available` |
| [`COT`](./cot/) | `COT(Number)` | `Available` |
| [`COTH`](./coth/) | `COTH(Number)` | `Available` |
| [`DEGREES`](./degrees/) | `DEGREES(Angle)` | `Available` |
| [`DIVIDE`](./divide/) | `DIVIDE(Numerator, Denominator[, AlternateResult])` | `Available` |
| [`EVEN`](./even/) | `EVEN(Number)` | `Available` |
| [`EXP`](./exp/) | `EXP(Number)` | `Available` |
| [`FACT`](./fact/) | `FACT(Number)` | `Known difference` |
| [`FLOOR`](./floor/) | `FLOOR(Number, Significance)` | `Available` |
| [`GCD`](./gcd/) | `GCD(Number1, Number2)` | `Available` |
| [`INT`](./int/) | `INT(Number)` | `Available` |
| [`ISO.CEILING`](./iso-ceiling/) | `ISO.CEILING(Number[, Significance])` | `Available` |
| [`LCM`](./lcm/) | `LCM(Number1, Number2)` | `Available` |
| [`LN`](./ln/) | `LN(Number)` | `Available` |
| [`LOG`](./log/) | `LOG(Number[, Base])` | `Available` |
| [`LOG10`](./log10/) | `LOG10(Number)` | `Available` |
| [`MOD`](./mod/) | `MOD(Number, Divisor)` | `Available` |
| [`MROUND`](./mround/) | `MROUND(Number, Multiple)` | `Available` |
| [`ODD`](./odd/) | `ODD(Number)` | `Available` |
| [`PERMUT`](./permut/) | `PERMUT(Number, NumberChosen)` | `Available` |
| [`PI`](./pi/) | `PI()` | `Available` |
| [`POWER`](./power/) | `POWER(Number, Power)` | `Available` |
| [`QUOTIENT`](./quotient/) | `QUOTIENT(Numerator, Denominator)` | `Available` |
| [`RADIANS`](./radians/) | `RADIANS(Angle)` | `Available` |
| [`RAND`](./rand/) | `RAND()` | `Available` |
| [`RANDBETWEEN`](./randbetween/) | `RANDBETWEEN(Bottom, Top)` | `Available` |
| [`ROUND`](./round/) | `ROUND(Number, NumDigits)` | `Available` |
| [`ROUNDDOWN`](./rounddown/) | `ROUNDDOWN(Number, NumDigits)` | `Available` |
| [`ROUNDUP`](./roundup/) | `ROUNDUP(Number[, NumDigits])` | `Available` |
| [`SIGN`](./sign/) | `SIGN(Number)` | `Available` |
| [`SIN`](./sin/) | `SIN(Number)` | `Available` |
| [`SINH`](./sinh/) | `SINH(Number)` | `Available` |
| [`SQRT`](./sqrt/) | `SQRT(Number)` | `Available` |
| [`SQRTPI`](./sqrtpi/) | `SQRTPI(Number)` | `Available` |
| [`TAN`](./tan/) | `TAN(Number)` | `Available` |
| [`TANH`](./tanh/) | `TANH(Number)` | `Available` |
| [`TRUNC`](./trunc/) | `TRUNC(Number[, NumDigits])` | `Available` |

## Metadata (7)

| Function | Signature | Compatibility |
|---|---|---|
| [`INFO.CALCULATIONGROUPS`](./info-calculationgroups/) | `INFO.CALCULATIONGROUPS()` | `Available` |
| [`INFO.CALCULATIONITEMS`](./info-calculationitems/) | `INFO.CALCULATIONITEMS()` | `Available` |
| [`INFO.COLUMNS`](./info-columns/) | `INFO.COLUMNS()` | `Available` |
| [`INFO.MEASURES`](./info-measures/) | `INFO.MEASURES()` | `Available` |
| [`INFO.RELATIONSHIPS`](./info-relationships/) | `INFO.RELATIONSHIPS()` | `Available` |
| [`INFO.ROLES`](./info-roles/) | `INFO.ROLES()` | `Available` |
| [`INFO.TABLES`](./info-tables/) | `INFO.TABLES()` | `Available` |

## Ranking & Window (9)

| Function | Signature | Compatibility |
|---|---|---|
| [`INDEX`](./index-fn/) | `INDEX(Position[, Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])` | `Available` |
| [`MATCHBY`](./matchby/) | `MATCHBY(Column, ...)` | `Available` |
| [`OFFSET`](./offset/) | `OFFSET(Delta[, Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])` | `Available` |
| [`ORDERBY`](./orderby/) | `ORDERBY(Expr[, ASC|DESC], ...)` | `Available` |
| [`PARTITIONBY`](./partitionby/) | `PARTITIONBY(Column, ...)` | `Available` |
| [`RANK`](./rank/) | `RANK([Ties][, Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])` | `Available` |
| [`RANKX`](./rankx/) | `RANKX(Table, Expression[, Value][, Order][, Ties])` | `Available` |
| [`ROWNUMBER`](./rownumber/) | `ROWNUMBER([Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])` | `Available` |
| [`WINDOW`](./window/) | `WINDOW(From[, FromType], To[, ToType][, Relation][, ORDERBY(...)][, Blanks][, PARTITIONBY(...)][, MATCHBY(...)])` | `Available` |

## Relationship (4)

| Function | Signature | Compatibility |
|---|---|---|
| [`CROSSFILTER`](./crossfilter/) | `CROSSFILTER(Column1, Column2, Direction)` | `Available` |
| [`RELATED`](./related/) | `RELATED(Table[Column])` | `Available` |
| [`RELATEDTABLE`](./relatedtable/) | `RELATEDTABLE(Table)` | `Available` |
| [`USERELATIONSHIP`](./userelationship/) | `USERELATIONSHIP(Column1, Column2)` | `Available` |

## Search & Lookup (3)

| Function | Signature | Compatibility |
|---|---|---|
| [`CONTAINS`](./contains/) | `CONTAINS(Table, Column, Value, ...)` | `Available` |
| [`CONTAINSROW`](./containsrow/) | `CONTAINSROW(Table, Value, ...)` | `Available` |
| [`LOOKUPVALUE`](./lookupvalue/) | `LOOKUPVALUE(ResultCol, SearchCol, SearchVal, ...[, AltResult])` | `Available` |

## Security (2)

| Function | Signature | Compatibility |
|---|---|---|
| [`USERNAME`](./username/) | `USERNAME()` | `Available` |
| [`USERPRINCIPALNAME`](./userprincipalname/) | `USERPRINCIPALNAME()` | `Available` |

## Table Manipulation (27)

| Function | Signature | Compatibility |
|---|---|---|
| [`ADDCOLUMNS`](./addcolumns/) | `ADDCOLUMNS(Table, Name, Expression, ...)` | `Available` |
| [`ADDMISSINGITEMS`](./addmissingitems/) | `ADDMISSINGITEMS([ShowAllCol...], SummarizeColumnsExpr, ...)` | `Known difference` |
| [`CROSSJOIN`](./crossjoin/) | `CROSSJOIN(Table1, Table2, ...)` | `Available` |
| [`CURRENTGROUP`](./currentgroup/) | `CURRENTGROUP()` | `Available` |
| [`DATATABLE`](./datatable/) | `DATATABLE(ColName, Type, ..., {rows})` | `Known difference` |
| [`EXCEPT`](./except/) | `EXCEPT(Table1, Table2)` | `Available` |
| [`FILTER`](./filter/) | `FILTER(Table, Condition)` | `Available` |
| [`GENERATE`](./generate/) | `GENERATE(Table1, Table2)` | `Available` |
| [`GENERATEALL`](./generateall/) | `GENERATEALL(Table1, Table2)` | `Available` |
| [`GENERATESERIES`](./generateseries/) | `GENERATESERIES(Start, End[, Increment])` | `Available` |
| [`GROUPBY`](./groupby/) | `GROUPBY(Table[, GroupCol...][, Name, Expr(CURRENTGROUP())...])` | `Available` |
| [`IGNORE`](./ignore/) | `IGNORE(Expression)` | `Available` |
| [`INTERSECT`](./intersect/) | `INTERSECT(Table1, Table2)` | `Available` |
| [`NATURALINNERJOIN`](./naturalinnerjoin/) | `NATURALINNERJOIN(Left, Right)` | `Available` |
| [`NATURALLEFTOUTERJOIN`](./naturalleftouterjoin/) | `NATURALLEFTOUTERJOIN(Left, Right)` | `Available` |
| [`NONVISUAL`](./nonvisual/) | `NONVISUAL(FilterTable)` | `Available` |
| [`ROLLUP`](./rollup/) | `ROLLUP(Column, ...)` | `Available` |
| [`ROLLUPADDISSUBTOTAL`](./rollupaddissubtotal/) | `ROLLUPADDISSUBTOTAL([GrandTotalFilter,] Col, Name, ...)` | `Available` |
| [`ROLLUPGROUP`](./rollupgroup/) | `ROLLUPGROUP(Column, ...)` | `Available` |
| [`ROLLUPISSUBTOTAL`](./rollupissubtotal/) | `ROLLUPISSUBTOTAL(GroupCol, IsSubtotalCol, ...)` | `Known difference` |
| [`ROW`](./row/) | `ROW(Name, Expression, ...)` | `Known difference` |
| [`SELECTCOLUMNS`](./selectcolumns/) | `SELECTCOLUMNS(Table, Name, Expression, ...)` | `Available` |
| [`SUBSTITUTEWITHINDEX`](./substitutewithindex/) | `SUBSTITUTEWITHINDEX(Table, IndexColName, IndexTable[, OrderExpr, Dir...])` | `Available` |
| [`SUMMARIZE`](./summarize/) | `SUMMARIZE(Table[, GroupCol...][, ROLLUP(...)][, Name, Expr...])` | `Available` |
| [`SUMMARIZECOLUMNS`](./summarizecolumns/) | `SUMMARIZECOLUMNS([GroupCol...][, FilterTable...][, Name, Expr...])` | `Known difference` |
| [`TOPN`](./topn/) | `TOPN(N, Table[, OrderExpr, Order...])` | `Available` |
| [`UNION`](./union/) | `UNION(Table1, Table2, ...)` | `Available` |

## Text (21)

| Function | Signature | Compatibility |
|---|---|---|
| [`COMBINEVALUES`](./combinevalues/) | `COMBINEVALUES(Delimiter, Expr1, Expr2[, ...])` | `Available` |
| [`CONCATENATE`](./concatenate/) | `CONCATENATE(Text1, Text2)` | `Available` |
| [`CONTAINSSTRING`](./containsstring/) | `CONTAINSSTRING(WithinText, FindText)` | `Available` |
| [`CONTAINSSTRINGEXACT`](./containsstringexact/) | `CONTAINSSTRINGEXACT(WithinText, FindText)` | `Available` |
| [`EXACT`](./exact/) | `EXACT(Text1, Text2)` | `Available` |
| [`FIND`](./find/) | `FIND(FindText, WithinText[, StartNum][, NotFoundValue])` | `Available` |
| [`FIXED`](./fixed/) | `FIXED(Number[, Decimals][, NoCommas])` | `Known difference` |
| [`FORMAT`](./format/) | `FORMAT(Value, FormatString[, LocaleName])` | `Known difference` |
| [`LEFT`](./left/) | `LEFT(Text[, NumChars])` | `Available` |
| [`LEN`](./len/) | `LEN(Text)` | `Available` |
| [`LOWER`](./lower/) | `LOWER(Text)` | `Available` |
| [`MID`](./mid/) | `MID(Text, StartNum, NumChars)` | `Available` |
| [`REPLACE`](./replace/) | `REPLACE(OldText, StartNum, NumChars, NewText)` | `Available` |
| [`REPT`](./rept/) | `REPT(Text, NumberTimes)` | `Available` |
| [`RIGHT`](./right/) | `RIGHT(Text[, NumChars])` | `Available` |
| [`SEARCH`](./search/) | `SEARCH(FindText, WithinText[, StartNum][, NotFoundValue])` | `Available` |
| [`SUBSTITUTE`](./substitute/) | `SUBSTITUTE(Text, OldText, NewText[, InstanceNum])` | `Available` |
| [`TRIM`](./trim/) | `TRIM(Text)` | `Available` |
| [`UNICHAR`](./unichar/) | `UNICHAR(Number)` | `Available` |
| [`UNICODE`](./unicode/) | `UNICODE(Text)` | `Available` |
| [`UPPER`](./upper/) | `UPPER(Text)` | `Available` |

## Time Intelligence (43)

| Function | Signature | Compatibility |
|---|---|---|
| [`CALENDAR`](./calendar/) | `CALENDAR(StartDate, EndDate)` | `Available` |
| [`CALENDARAUTO`](./calendarauto/) | `CALENDARAUTO([FiscalYearEndMonth])` | `Available` |
| [`CLOSINGBALANCEMONTH`](./closingbalancemonth/) | `CLOSINGBALANCEMONTH(Expression, Dates[, Filter])` | `Known difference` |
| [`CLOSINGBALANCEQUARTER`](./closingbalancequarter/) | `CLOSINGBALANCEQUARTER(Expression, Dates[, Filter])` | `Known difference` |
| [`CLOSINGBALANCEWEEK`](./closingbalanceweek/) | `CLOSINGBALANCEWEEK(Expression, Dates[, Filter])` | `Known difference` |
| [`CLOSINGBALANCEYEAR`](./closingbalanceyear/) | `CLOSINGBALANCEYEAR(Expression, Dates[, Filter][, YearEndDate])` | `Known difference` |
| [`DATEADD`](./dateadd/) | `DATEADD(Dates, NumberOfIntervals, Interval)` | `Available` |
| [`DATESBETWEEN`](./datesbetween/) | `DATESBETWEEN(Dates, StartDate, EndDate)` | `Available` |
| [`DATESINPERIOD`](./datesinperiod/) | `DATESINPERIOD(Dates, StartDate, NumberOfIntervals, Interval)` | `Available` |
| [`DATESMTD`](./datesmtd/) | `DATESMTD(Dates)` | `Available` |
| [`DATESQTD`](./datesqtd/) | `DATESQTD(Dates)` | `Available` |
| [`DATESWTD`](./dateswtd/) | `DATESWTD(Dates)` | `Known difference` |
| [`DATESYTD`](./datesytd/) | `DATESYTD(Dates[, YearEndDate])` | `Available` |
| [`ENDOFMONTH`](./endofmonth/) | `ENDOFMONTH(Dates)` | `Available` |
| [`ENDOFQUARTER`](./endofquarter/) | `ENDOFQUARTER(Dates)` | `Available` |
| [`ENDOFWEEK`](./endofweek/) | `ENDOFWEEK(Dates)` | `Known difference` |
| [`ENDOFYEAR`](./endofyear/) | `ENDOFYEAR(Dates[, YearEndDate])` | `Available` |
| [`FIRSTDATE`](./firstdate/) | `FIRSTDATE(Dates)` | `Available` |
| [`LASTDATE`](./lastdate/) | `LASTDATE(Dates)` | `Available` |
| [`NEXTDAY`](./nextday/) | `NEXTDAY(Dates)` | `Available` |
| [`NEXTMONTH`](./nextmonth/) | `NEXTMONTH(Dates)` | `Available` |
| [`NEXTQUARTER`](./nextquarter/) | `NEXTQUARTER(Dates)` | `Available` |
| [`NEXTWEEK`](./nextweek/) | `NEXTWEEK(Dates)` | `Known difference` |
| [`NEXTYEAR`](./nextyear/) | `NEXTYEAR(Dates[, YearEndDate])` | `Available` |
| [`OPENINGBALANCEMONTH`](./openingbalancemonth/) | `OPENINGBALANCEMONTH(Expression, Dates[, Filter])` | `Known difference` |
| [`OPENINGBALANCEQUARTER`](./openingbalancequarter/) | `OPENINGBALANCEQUARTER(Expression, Dates[, Filter])` | `Known difference` |
| [`OPENINGBALANCEWEEK`](./openingbalanceweek/) | `OPENINGBALANCEWEEK(Expression, Dates[, Filter])` | `Known difference` |
| [`OPENINGBALANCEYEAR`](./openingbalanceyear/) | `OPENINGBALANCEYEAR(Expression, Dates[, Filter][, YearEndDate])` | `Known difference` |
| [`PARALLELPERIOD`](./parallelperiod/) | `PARALLELPERIOD(Dates, NumberOfIntervals, Interval)` | `Available` |
| [`PREVIOUSDAY`](./previousday/) | `PREVIOUSDAY(Dates)` | `Available` |
| [`PREVIOUSMONTH`](./previousmonth/) | `PREVIOUSMONTH(Dates)` | `Available` |
| [`PREVIOUSQUARTER`](./previousquarter/) | `PREVIOUSQUARTER(Dates)` | `Available` |
| [`PREVIOUSWEEK`](./previousweek/) | `PREVIOUSWEEK(Dates)` | `Known difference` |
| [`PREVIOUSYEAR`](./previousyear/) | `PREVIOUSYEAR(Dates[, YearEndDate])` | `Available` |
| [`SAMEPERIODLASTYEAR`](./sameperiodlastyear/) | `SAMEPERIODLASTYEAR(Dates)` | `Available` |
| [`STARTOFMONTH`](./startofmonth/) | `STARTOFMONTH(Dates)` | `Available` |
| [`STARTOFQUARTER`](./startofquarter/) | `STARTOFQUARTER(Dates)` | `Available` |
| [`STARTOFWEEK`](./startofweek/) | `STARTOFWEEK(Dates)` | `Known difference` |
| [`STARTOFYEAR`](./startofyear/) | `STARTOFYEAR(Dates[, YearEndDate])` | `Available` |
| [`TOTALMTD`](./totalmtd/) | `TOTALMTD(Expression, Dates[, Filter])` | `Available` |
| [`TOTALQTD`](./totalqtd/) | `TOTALQTD(Expression, Dates[, Filter])` | `Available` |
| [`TOTALWTD`](./totalwtd/) | `TOTALWTD(Expression, Dates[, Filter])` | `Available` |
| [`TOTALYTD`](./totalytd/) | `TOTALYTD(Expression, Dates[, Filter][, YearEndDate])` | `Available` |
