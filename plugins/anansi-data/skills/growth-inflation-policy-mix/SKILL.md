---
name: growth-inflation-policy-mix
description: Examine growth momentum, disinflation, policy tightening or easing and real policy-rate proxies.
---

# Growth, inflation and monetary policy

Apply [evidence checks](../../references/analysis-presentation.md).

1. Start with real GDP levels. Use compute_series yoy for same-quarter annual growth or growth for sequential changes. Verify seasonal adjustment before interpreting quarterly momentum. Do not annualize implicitly.
2. Distinguish a price index from a published inflation rate. Check the rate horizon. If it cannot be verified, derive year-on-year inflation from a consistent CPI index with yoy and label its own last date. Falling positive inflation still means rising prices.
3. For a backward-looking real policy-rate proxy subtract matched year-on-year inflation from the nominal policy rate. Use spread with policy first when both inputs are published rates in compatible units and frequencies. Otherwise use reproducible arithmetic on aligned observations. State the common date, approximation and whether rates are period averages or end-period when known.
4. Separate changes in the nominal rate from changes driven by inflation. This proxy cannot establish expected inflation, a neutral rate or a causal policy effect. Avoid forcing a cycle label when signal dates disagree.
