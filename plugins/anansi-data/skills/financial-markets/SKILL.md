---
name: financial-markets
description: Analyse historical yields, yield curves, equity and bond total returns, valuation and real housing prices in WED.
---

# Markets and asset returns

Apply [evidence checks](../../references/analysis-presentation.md). Use WED and check instrument-specific history before selecting peers.

- For the yield curve match issuer, date, frequency and maturity convention. Subtract the short yield from the long yield with spread. Convert a percentage-point gap to basis points by multiplying by 100.
- Distinguish quoted yields from realized returns, price indices from total returns, and local-currency from USD results. Verify whether a total-return series is an index or a period return. Use growth on an index. Compound period returns as the product of one plus each decimal return, minus one.
- For realized purchasing-power change divide one plus the decimal holding-period return by one plus matched cumulative inflation, then subtract one. Align currency, horizons and price index endpoints. Do not deflate an already real series twice.
- For valuation and real housing prices compare against the same market's observed history. Check index bases, breaks and survivor coverage before generalizing across markets.

State the measured holding period and treatment of income and currency when known. Keep historical evidence distinct from expected future returns.
