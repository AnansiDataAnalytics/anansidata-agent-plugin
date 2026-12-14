---
name: country-benchmark
description: Compare a specified set of economies or benchmark one against peers on the same measure and period.
---

# Peer comparison

Apply [evidence checks](../../references/analysis-presentation.md).

- State the peer selection and what constitutes a meaningful gap. Keep country-specific currency levels out of cross-country level comparisons.
- Inspect compare_countries with available alignment. Check missing_countries, restricted_series and each coverage interval. For a same-date gap use common alignment and verify every requested country is present. If there is no common date, explain the gap.
- For growth from a shared starting point use compute_series with rebase. Report base_date and check it against the requested start. Show earlier history separately. An index compares cumulative changes and loses information about initial income levels.
- For growth of a level derive the same operation and horizon for each peer. For rates and GDP shares take percentage-point gaps. For projections check forecast_by_country even on common dates.

Report the size and direction of the gap and whether it persisted or changed. Distinguish a peer median from a weighted aggregate.
