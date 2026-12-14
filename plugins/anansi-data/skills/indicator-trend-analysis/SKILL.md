---
name: indicator-trend-analysis
description: Explain a single economic series over time, including turning points, unusual observations and forecast paths.
---

# Indicator history

Apply [evidence checks](../../references/analysis-presentation.md).

- Choose the exact level, rate or ratio and the requested date range. Use get_series_data to inspect the raw observations around a turn. A catalog end date may refer to a projection.
- Check selected_source on the surrounding observations. A source change is a reason to investigate a break. Never infer the selected publisher for a date from a list of contributors. A null label leaves attribution unavailable.
- Choose the transformation from the question. Report percentage-point changes for rates and ratios, percent growth for suitable levels, and the window length for smoothing. Growth requires its lag. For a moving average retrieve enough prior history for the first requested window.
- Keep projections out of historical peaks and distribution statistics unless the user requests a combined analysis. A z-score depends on its sample. Inspect the raw value and gaps before calling it an anomaly.

Quantify the main change, direction and dates. Explain what can and cannot be inferred from the series.
