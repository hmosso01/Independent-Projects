# Chicago Traffic Crashes, 2018-2025: An Exploratory Analysis

An exploratory analysis of about 878,000 police-reported traffic crashes in Chicago,
looking at when and where they happen, how the 2020 lockdown shows up in the data,
and what the most extreme days have in common. Built with Python (pandas, matplotlib,
seaborn, Datashader, geopandas).

![Crash density map](figures/eda/density_city_outline.png)

## Key findings

- **Crash counts are stable, apart from 2020.** Yearly crashes stay between roughly
  108,000 and 119,000. 2020 had about 22% fewer than 2019 (117,764 to 92,096), and the
  ten quietest days of the eight years all fall in the weeks after 22 March 2020,
  at 85 to 124 crashes against about 300 on a typical day.
- **Crashes follow the working week.** [Fridays are busiest (verify)], and weekday
  crashes peak around [8:00 and 17:00 (verify)], consistent with commuting patterns.
- **The busiest day was an ice event.** On 6 February 2025 Chicago recorded 765 crashes,
  about 31% above the next-highest day. 66% happened on icy roads, against 0.5% on a
  typical day, and parked vehicles were hit far more often than usual (57% of crashes vs.
  23%). [Link: news coverage of the day, with title and date.]
- **Nearly half of crashes have no usable cause.** 45% are recorded as "unable to
  determine" or "not applicable". Among the rest, failing to yield (11%) and following
  too closely (9%) are the most common causes.

## Data

- **Source:** [Chicago Data Portal, Traffic Crashes, link], downloaded [date].
- **Raw file:** 1,030,098 rows and 48 columns, from March 2013 to February 2026.
- **Scope used:** 1 January 2018 to 31 December 2025 (877,899 crashes). Monthly counts
  rise from about 2,500 in early 2016 to about 10,000 by late 2017 and then stay flat,
  which looks like a change in reporting and not a change in crashes, so earlier years are
  excluded. 2026 is a partial year.

### Cleaning decisions

| Issue | Decision |
|---|---|
| 7,206 crashes (0.8%) have missing coordinates (7,151 null, 55 stored as 0) | Zeros converted to null. Excluded from maps only. |
| 1,986 crashes have no injury data | Labelled `NOT RECORDED`, excluded from any injury comparison. |
| `UNKNOWN` values in weather, lighting, road surface and similar | Left as they are and shown as their own category. |
| Yes/No flags (intersection related, hit and run, right of way) are mostly blank | Blanks labelled `NOT RECORDED`. Their meaning is unclear, so these columns are not analysed. |
| Posted speed limit has impossible values (0-9, 99) | Column not used. |
| One blank street direction (SOUTH CHICAGO AVE) | Filled with `S`, as on the other 2,133 rows for that street. |

## Analysis

### Crashes over time
[Yearly chart and monthly line chart. Daily series with 7-day average and weekday
boxplot.](figures/eda/02-crashes-per-month.png)

### When crashes happen
[Weekday by hour heatmap, one or two sentences of reading.](figures/eda/03-crashes-heatmap.png)

### What crashes look like
Parked vehicles (23%), rear-end (21%), same-direction sideswipes (15%), turning (15%)
and angle crashes (11%) account for about 85% of crashes. [Cause chart.](figures/eda/04-crash-types-causes.png)

### The extreme days
[Three-panel map: quietest day, typical day, busiest day, plus the explanation of
6 February 2025. A table of the ten busiest days with the share on icy or snowy roads.]

### Where crashes happen
[Density map and a sentence on the hotspots.] The data covers Chicago only, so the
empty area around the city is not a lack of crashes.

## Limitations

- **Counts are not risk.** There is no traffic volume in the data, so busy places and
  hours have more crashes simply because there is more driving.
- **Cause and severity come from the reporting officer**, and 45% of causes are
  undetermined.
- **Daily weather is a rough proxy.** The 6 February 2025 event barely registers in
  daily precipitation totals. The ice shows only in the road-surface field.
- **Explanations are suggestions.** Lockdown and commuting patterns are consistent
  with the data, but the data cannot prove them.

## What is not included

I dropped hit-and-run trends (the flag's meaning is unclear), speed limit analysis,
street rankings, forecasting and severity modelling, which did not hold up well on this
data or were out of scope.

## Reproduce

```bash
git clone [repo URL]
pip install -r requirements.txt     # pandas, pyarrow, matplotlib, seaborn,
                                    # datashader, geopandas, scipy, ipywidgets
```

The notebooks in `notebooks/` run in order. The interactive date slider is in the
geospatial notebook and needs a live Jupyter session. The animation experiment is kept
in a raw cell, which can be turned back into code.

## Repository structure

[Short tree of data/, notebooks/, figures/.]