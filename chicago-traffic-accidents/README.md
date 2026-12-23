# Chicago Traffic Crashes (2018-2025): An Exploratory Data Analysis

An exploratory analysis of about 878,000 police-reported traffic crashes in Chicago, USA,
looking at when and where they happen, how the 2020 lockdown shows up in the data,
and what the most extreme days have in common. Built with Python (pandas, matplotlib,
seaborn, Datashader, geopandas).

## Key findings

- **Crash counts are stable, apart from 2020.** 
  - Yearly crashes stay between roughly
  108,000 and 119,000. 2020 had about 22% fewer than 2019 (117,764 to 92,096), and the
  ten quietest days of the eight years all fall between 22 March and 12 April 2020,
  at 85 to 124 crashes against about 300 on a typical day.
- **Crashes follow the working week.** 
  - Fridays are the busiest, and weekday
  crashes peak around `8:00 and 17:00`, consistent with commuting patterns.
- **The busiest day was an ice event.** 
  - On 6 February 2025 Chicago recorded 765 crashes,
  about 31% above the next-highest day. 66% happened on icy roads, against 0.5% on a
  typical day, and parked vehicles were hit far more often than usual (57% of crashes vs.
  23%).
- **Nearly half of crashes have no usable cause.** 
  - 45% are recorded as "unable to
  determine" or "not applicable". Among the rest, failing to yield (11%) and following
  too closely (9%) are the most common causes.

## Data

- **Source:** [City of Chicago](https://data.cityofchicago.org/Transportation/Traffic-Crashes-Crashes/85ca-t3if/about_data)
- **Raw file:** 1,030,098 rows and 48 columns, from March 2013 to February 2026.
- **Scope used:** 
  - 2018-01-01 to 2025-12-31 (877,899 crashes). 
  - Monthly counts
  rise from about 2,500 in early 2016 to about 10,000 by late 2017 and then stay flat,
  which looks like a change in reporting and not a change in crashes, so earlier years are
  excluded. 2026 is a partial year.

### Cleaning decisions

| Issue | Decision |
|---|---|
| 7,206 crashes (0.8%) have missing coordinates (7,151 null, 55 stored as 0) | Zeros converted to null. Excluded from maps only. |
| 1,986 crashes have no injury data | Labelled `NOT RECORDED`, for easy filtering if used later on for analysis. |
| `UNKNOWN` values in weather, lighting, road surface and similar | Left as they are and shown as their own category. |
| Yes/No flags (intersection related, hit and run, right of way) are mostly blank | Blanks labelled `NOT RECORDED`. Their meaning is unclear, so these columns are not analysed. |
| One blank street direction (SOUTH CHICAGO AVE) | Filled with `S`, as on the other 2,133 rows for that street. |

## Analysis

### Year-over-Year change in accidents
Percentage change in yearly crashes, 2018-2025. Crashes fell 21.8% in 2020 (117,764 to 92,096)
and rebounded 18.1% in 2021. Every other year changed by less than 3%.

<img src="figures/eda/01-yoy-change.png" width="1000"/>

### Crashes over time
Monthly crashes, 2018-2025. The dip starts in late March 2020 due to the state of Illinois' stay at home order, and counts return to their usual
level by July 2020, a few weeks after the lockdown order was lifted.

<img src="figures/eda/02-crashes-per-month.png" width="1000"/>

### When crashes happen
Crashes by weekday and hour (darker means more). Weekdays show a morning peak around 8:00 and a larger build-up from 14:00 to 17:00. Weekends follow a different pattern: overall crash volume is lower, peaking between 12:00 and 15:00 on both Saturdays and Sundays, with Sundays noticeably lower than weekdays. Counts reflect traffic volume as well as risk.

<img src="figures/eda/03-crashes-heatmap.png" width="1000"/>

### What crashes look like
Left: first crash type. Right: top 10 primary causes, excluding "unable to determine" and "not
applicable" (45% of all crashes). Causes are the reporting of the police officer's judgement.

<img src="figures/eda/04-crash-types-causes.png" width="1000"/>

### Daily crashes from 2018 to 2025
Daily crashes with a 7-day average (top) and the distribution by weekday (bottom). The average day has
about 300 crashes. The outliers above 450 are mostly ice or snow days (see below), and the lowest values
are lockdown days.

<img src="figures/eda/05-daily-crashes.png" width="1000"/>

#### The ten busiest days of 2018-2025.
The last three columns give the share of each day's
crashes recorded on ice or snow/slush road surfaces (`ice_snow_pct`), on wet surfaces (`wet_pct`) and
in rain (`rain_pct`). Across all crashes, the typical values are 3.9% ice or snow, 12.7% wet and 8.3%
rain. Four of the five busiest days had about 60-78% of crashes on ice or snow, and the fifth (2020-02-14)
had 26%. Of the five Fridays that follow, three coincide with rain (63-85% on wet roads), while
2021-09-17 and 2018-06-01 show neither signal and remain unexplained.

| date                |   crashes | weekday   |   ice_snow_pct |   wet_pct |   rain_pct |
|:--------------------|----------:|:----------|---------------:|----------:|-----------:|
| 2025-02-06 00:00:00 |       765 | Thursday  |           67.3 |       6.5 |        3.7 |
| 2019-01-12 00:00:00 |       583 | Saturday  |           78.4 |       8.4 |        0.5 |
| 2024-11-21 00:00:00 |       572 | Thursday  |           65   |      22.9 |       10.7 |
| 2020-02-14 00:00:00 |       567 | Friday    |           25.6 |       7.9 |        0.4 |
| 2019-11-12 00:00:00 |       551 | Tuesday   |           59.5 |       5.8 |        0.4 |
| 2021-10-29 00:00:00 |       512 | Friday    |            0   |      84.8 |       85.4 |
| 2021-12-10 00:00:00 |       491 | Friday    |            0   |      63.1 |       61.5 |
| 2021-09-17 00:00:00 |       473 | Friday    |            0   |      12.5 |       10.8 |
| 2023-12-01 00:00:00 |       466 | Friday    |            0.2 |      80.9 |       76.6 |
| 2018-06-01 00:00:00 |       464 | Friday    |            0   |       0.4 |        0   |

### The extreme days
One day per panel, with the same brightness scale: the quietest day (2020-03-29, 85 crashes), a typical
day (2018-05-29, 302) and the busiest day (2025-02-06, 765 crashes). Icy road conditions in Chicago led to several car crashes according to [ABC 7 Chicago](https://abc7chicago.com/post/chicago-weather-icy-conditions-lead-crashes-traffic-closures-including-wb-88-dekalb/15871918/), and [Chicago Sun Times](https://chicago.suntimes.com/weather/2025/02/06/icy-roads-freezing-rain-school-closures-crashes-slippery-commute).

<img src="figures/geospatial/extreme_days.png" width="1000"/>

## Limitations

- **Counts are not risk.** There is no traffic volume in the data, so busy places and hours have more crashes simply because there is more people driving.
- **Cause and severity come from the reporting officer**, and 45% of causes are
  undetermined.

## Future work

- **Severity modeling.** Predict whether a crash involves a fatal or serious injury from its
  conditions (crash type, lighting, road surface, time, location), using a time-based train/test
  split and precision-recall metrics, and report odds ratios for the main factors. About 980 fatal
  crashes limit how many factors can be estimated.
- **Daily crash counts and weather.** A count regression with weekday, holidays, and rain, snow
  and ice indicators, to quantify how much each moves the daily total and to flag days that remain
  unexplained. Daily weather totals capture ice poorly, so a freezing-precipitation indicator is needed.
- **Interactive map.** A browser-based version of the date slider, readable without running Python.

## Repository structure
```text
chicago-traffic-accidents/
├── README.md
├── data
│   ├── chicago-crashes-geo.parquet
│   ├── chicago-crashes.parquet
│   └── chicago_boundaries.geojson
├── figures
│   ├── eda
│   │   ├── 01-yoy-change.png
│   │   ├── 02-crashes-per-month.png
│   │   ├── 03-crashes-heatmap.png
│   │   ├── 04-crash-types-causes.png
│   │   └── 05-daily-crashes.png
│   └── geospatial
│        └── extreme_days.png
└── notebooks
    ├── 01-data-conversion.ipynb
    ├── 02-crashes-analysis.ipynb
    └── 03-geospatial-analysis.ipynb
```