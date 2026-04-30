# Data Visualization Decision Tree

Pick chart type by data type and the question being asked, not by aesthetic preference.

## Hard rules

1. **No pie or donut charts.** Cleveland & McGill (1984, *Graphical Perception*) ranked angle/area encoding near the bottom of comparison accuracy; length encoding (bars) near the top. Replace with horizontal ranked bars. Only acceptable exception: a single 2-segment progress arc as a meter (e.g., "consumption of plan") — that's not a "chart", it's an indicator.

2. **Match chart type to data type.**
   - Continuous time (timestamps, hourly readings) → line, area, or step chart
   - Discrete buckets (months, channels, categories, days-of-week) → bars
   - Distribution shape → histogram or density
   - Correlation between two variables → scatter
   - Hierarchy / part-to-whole with many levels → treemap or sunburst
   - Flow between stages → sankey, funnel, or chord
   - Geographic → choropleth or symbol map

3. **Don't use stacked area on monthly data.** Stacked area implies continuous time; monthly buckets are discrete. Use stacked or grouped bars.

4. **Y-axis baseline at zero for bar charts.** Truncated baselines exaggerate differences and lie about ratios. Line charts may use a truncated baseline if labeled — bars must not.

## Decision tree

### "What's the breakdown?" (parts of a whole)

| Categories | Question | Chart |
|---|---|---|
| 2 | Compare two parts | Side-by-side bars or single number with delta |
| 3–4 | Rank or compare | **Horizontal ranked bars** |
| 5–9 | Rank | **Horizontal ranked bars** with values + % on the right |
| 10+ | Show distribution | Treemap, or ranked bars with a "Outros" bucket |

**Never use a pie chart, regardless of category count.**

### "How is X changing over time?"

| Buckets | Multiple series | Chart |
|---|---|---|
| Continuous (hourly, daily) | 1 | Line or area |
| Continuous | 2–4 | Multi-line |
| Discrete (months, weeks) | 1 | **Vertical bar chart** |
| Discrete | 2 | **Stacked or grouped vertical bars** |
| Discrete | 3+ | Grouped bars or small-multiples (one bar chart per series) |

Stacked bars when *total* matters more than parts. Grouped bars when *direct comparison* matters.

### "How does X compare across categories?"

| Categories | Chart |
|---|---|
| 2–9 | **Horizontal ranked bars** (sorted by value, descending) |
| 10–25 | Horizontal bars (still sorted), or dot chart |
| 25+ | Tree/heatmap, or filtered top N + "outros" |

Horizontal bars are nearly always better than vertical here — labels read left-to-right and don't get tilted.

### "Where is the bottleneck in a process?"

Use a **funnel chart** with proportional stages and explicit drop-off percentages between stages. Annotate the biggest drop directly on the chart, not in a separate panel.

### "What's the correlation between X and Y?"

Scatter plot. Add a trend line if the user is asking about correlation strength.

### "Is there a pattern in time-of-day / day-of-week?"

For 24-hour data: vertical bars (24 of them). Shade off-business-hours bars in a lighter color. Annotate peak directly.

For day-of-week: vertical bars (7 of them). Highlight peak day in the dominant brand color, others in a muted version.

For 7×24 (day × hour): heatmap. Cells colored by intensity. Use a sequential single-hue palette (light → dark), never rainbow.

## Color rules for charts

- **Sequential palette** (single hue, light → dark) for ordinal data: ranks, magnitudes, percentiles.
- **Diverging palette** (two hues, neutral middle) for data with a meaningful midpoint (positive/negative, above/below average).
- **Qualitative palette** (distinct hues) for categorical data — but max 6 colors before legibility breaks. Beyond 6, switch to ranked single-hue.
- **Never use a rainbow palette.** It implies ordering that doesn't exist and is the standard "default chart palette" tell.
- **Annotate, don't legend** when possible — labels on the bars/lines read faster than a separate legend.

## Annotation rules

- The insight is the annotation; the chart is the evidence. If the chart shows a finding, label it directly on the chart.
- Use a single-color callout (yellow-50 background or similar) for the insight annotation, not the same color as the data series.
- Keep annotations short: "Pico às 17h" beats "Aqui é o pico de leads do dia".

## Common AI-tells in chart implementation

- **Default rainbow palette** across many series → use sequential single-hue.
- **Y-axis with default decimals** (e.g., `12.0`, `24.0`) → strip trailing zeros.
- **Same-shape data points** repeated (line + dot at every x) when only the peak matters → annotate the peak only.
- **Floating numbers** above every bar even when sub-values overlap → label only the peak or top N.
- **Gridlines on every axis** → 4–5 horizontal gridlines max, no vertical gridlines for bar charts.
- **Pie chart with 7+ slices** → instant fail.

## References

- Cleveland & McGill (1984). *Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods*. Journal of the American Statistical Association.
- Tufte, E. (2001). *The Visual Display of Quantitative Information*.
- NNg, *Bar Charts: Why They Work* — https://www.nngroup.com/articles/data-visualization-bar-charts/ (G)
- NNg, *Dashboards: Making Charts and Graphs Easier to Understand* — https://www.nngroup.com/articles/dashboards-charts/ (G)
- IBM Carbon Charts — https://carbon-design-system.github.io/carbon-charts/
