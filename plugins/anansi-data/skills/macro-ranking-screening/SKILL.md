---
name: macro-ranking-screening
description: Rank economies, screen a region or identify extremes and outliers in levels or growth rates.
---

# Rankings and screens

Apply [evidence checks](../../references/analysis-presentation.md).

1. Define the universe before sorting. Pass countries to rank_countries for a peer set, using list_countries for regional membership. Review aggregates and historical entities. For extra exclusions or joint conditions retrieve the full eligible set before taking the top results.
2. Resolve the underlying catalog name. For fastest real GDP growth pass the real output level and operation=yoy. For published inflation use level. Growth compares consecutive periods, yoy compares the same period a year earlier.
3. Fix the year for comparable annual results. Latest uses each series through today. A year picks its last eligible observation and can mix months or quarters. Use compare_countries at a common date for an exact subannual screen. For forecasts specify the projected year and check individual flags.
4. Choose the direction from the sign convention. General government deficit as a GDP share is a signed balance. For largest deficits use ascending order, keep negative balances and give the sign or clearly label a positive deficit magnitude.

Report the eligible count, exclusions, date range and units. Check ties at the cutoff and explain material outliers.
