---
name: crisis-regime-analysis
description: Identify historical GMD crisis episodes, compare economic outcomes around them and measure recovery.
---

# Crisis episodes

Apply [evidence checks](../../references/analysis-presentation.md) with dataset=gmd.

1. Resolve each requested event flag independently. Inspect the actual first and last observed flag and internal gaps for each country and crisis type. A recorded zero means unflagged. Missing dates, including years after the final flag, are unclassified. Longer GDP coverage cannot extend an event series.
2. Read the flag definition before distinguishing onset from duration. State how adjacent flags and simultaneous crises are grouped. A run after a gap may have an unknown onset.
3. Define the event year, baseline and outcome before computing changes. For output recovery, compare real output with its last observed pre-event level. Give the first year that regains it and check intervening gaps. Report unrecovered episodes through the last observed year separately.
4. Keep overlapping event windows visible. For averages give eligible episode counts by horizon and explain when the composition changes. Do not assign causality from timing alone.
