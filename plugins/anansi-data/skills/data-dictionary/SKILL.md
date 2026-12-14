---
name: data-dictionary
description: Interpret WED or GMD series identifiers, units, economic definitions, measurement conventions and source coverage.
---

# Series definitions

Use get_series with an explicit dataset. Verify country, indicator_key, unit, frequency, release, unit_metadata and description. For WED consult [code and unit conventions](references/wed-series-codes.md). A shared identifier across releases does not guarantee identical observations.

Explain what one observation measures, what an increase means and the relevant scale or denominator. Flag missing definitions precisely. Never infer seasonal adjustment, PPP conversion, a price base or an inflation horizon from the variable name alone.

Use check_coverage for the catalog span and get_series_data for actual dates, forecast_basis and permitted selected_source labels. A contributor list cannot identify the selected source on a date. For GMD follow [the terms guidance](../../references/licensing-and-reporting.md).
