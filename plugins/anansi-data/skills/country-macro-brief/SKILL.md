---
name: country-macro-brief
description: Assess one country's current economy, recent changes or outlook across several macroeconomic measures.
---

# Country brief

Apply [evidence checks](../../references/analysis-presentation.md).

1. Use get_country_profile as a dated inventory. Group metrics by indicator_key. For each issue, select the frequency that answers the question and check its latest date. If the user asks about current inflation, inspect the monthly rate even when the profile includes annual inflation. Name both periods if the distinction matters.
2. Verify the main conclusion with the underlying history. For output momentum derive growth from real GDP. Distinguish quarterly year-on-year growth from annual growth. A profile change compares adjacent observations at that frequency.
3. Choose the evidence that explains what changed and what remains uncertain. Give conflicting signals their dates. Do not extrapolate a stale series to the date of a fresher one.
4. For an outlook, retrieve the projection horizon separately with get_series_data. Separate what has been observed from what the release projects and identify which variables have no forecast.

For a single number, answer it directly without a country review.
