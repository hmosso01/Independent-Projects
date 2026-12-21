# Chicago Traffic Crashes, 2018-2025: Exploratory Analysis

## Data

- **Source:** [Chicago Data Portal, Traffic Crashes, URL], downloaded on [DATE].
- **Raw file:** 1,030,098 rows and 48 columns (36 kept), with crash dates from 2013-03-03 to 2026-02-19.
- **Scope:** 2018-01-01 to 2025-12-31, 877,899 crashes (85% of the file). Records for 2013-2015 are nearly
  absent, and monthly counts rise from about 2,500 in early 2016 to about 10,000 by late 2017, which is
  consistent with a change in reporting and not in crashes (Figure [N]). 2026 is a partial year.
- **Coordinates:** 7,151 nulls plus 55 coordinates stored as 0 (converted to nulls) leave 7,206 crashes (0.8%)
  without a usable location. They are excluded from maps only.
- **Missing injury data:** 1,986 crashes have no injury information. They were labelled `NOT RECORDED`
  and are not used in any injury comparison. [Delete if no injury analysis appears in this report.]
- **Unknown values:** `UNKNOWN` entries (weather, lighting, road surface) were left as they are.

## Exploratory Analysis

### Trends over time

**How many crashes happened each year, and what is the year-over-year change?**

- Outside 2020, yearly crashes stay between roughly 108,000 and 119,000, with a step down after 2019
  (about 118,000 in 2018-2019 vs. 108,000-112,000 in 2021-2025). The cause of the step is not
  identifiable from this data. [Table/Figure: yearly counts and % change.]
- 2020 had about 22% fewer crashes than 2019 (117,764 to 92,096, -21.8%), consistent with reduced
  travel during the COVID-19 lockdown. The data has no traffic volume, so this cannot be confirmed.
- 2021 rebounded by 18.1% and is in line with the following years.

**How did 2020 compare with other years?**

- Monthly crashes were at their lowest after Illinois' stay-at-home order and returned to their usual
  level by [MONTH, verify from the monthly table]. [Figure: monthly crashes, 2018-2025.]
- The ten quietest days of the eight years all fall between 2020-03-22 and 2020-04-12, at 85 to 124
  crashes, against about 300 on a typical day. The lowest was 2020-03-29 (85 crashes).
  [Add the stay-at-home order date once verified: DATE + source.]

### When crashes happen

**Which weekday and hour have the most crashes?**

- Crashes concentrate on weekdays (Mon-Fri) around commuting hours. There is a morning peak at 8:00
  (with 7:00 also high), crashes build from about 14:00 to a maximum at 17:00, and they taper off after 18:00.
  [Figure: weekday by hour heatmap. Verify the hours and the busiest weekday on the full 2018-2025 data.]
- This is consistent with commuting patterns. The data has no traffic volume, so it cannot show that rush hour
  is riskier per vehicle, only that more crashes happen when more cars are on the road.

### Crash types and causes

- **Crash types:** parked motor vehicle (23.2%), rear end (21.0%), same-direction sideswipe (15.3%), turning
  (14.6%) and angle (10.9%) account for about 85% of crashes. [Figure/Table.]
- **Primary causes:** about 45% of crashes have no usable cause ("unable to determine" or "not
  applicable"). Among crashes with a determined cause, failing to yield right-of-way (20.3%) and following
  too closely (16.6%) together account for 36.9%. [Table: top 10 causes, with share of all crashes and share
  of known causes.]
- Causes are the reporting officer's judgement, not a measured fact.

### Daily crashes

The average day in 2018-2025 has 300 crashes (300.4), with a minimum of 85 during the COVID-19 lockdown
and a maximum of 765. Apart from the lockdown weeks, the series is steady, with a small number of
high outliers. [Figure: daily crashes with 7-day average, and weekday boxplot.]

**The busiest days**

[Table: top 10 days with crashes, weekday and ice/snow share. Define the column: share of that day's
crashes on `ICE` or `SNOW OR SLUSH` roads.]

- Four of the five busiest days had 60-78% of crashes on ice or snow (2025-02-06, 2019-01-12,
  2024-11-21, 2019-11-12), and a fifth (2020-02-14) had 26%.
- The other busy days in the top ten were Fridays with almost no ice. [Add "rainy Fridays" only if the
  wet-surface share confirms it: wet_pct = [X]%.]
- [Optional: sentence on 2019-01-12 and 2020-02-14 once news coverage is checked.]

**Case study: 6 February 2025 (765 crashes, 31% above the next-highest day [verify])**

- Several news outlets reported on the event. [Link 1: title, outlet, date.] [Link 2: title, outlet, date.]
- It was not a data entry error: crashes were spread across the whole day, and 654 of the 765 were reported
  to police the same day.
- Road conditions were consistent with an ice event: [66]% of the day's crashes occurred on icy roads against
  [0.5]% on a typical day [re-check the baseline on 2018-2025], and 256 were logged as freezing rain
  or drizzle.
- Crashes peaked at 7:00-8:00 (115 and 141 crashes), and parked motor vehicles were involved in 434 crashes (57%)
  against about 23% normally, followed by rear end (80).
- Daily weather totals barely registered the event (no precipitation was recorded that day in the airport
  weather file), so the road-surface field was the clearest sign. [Keep this only if you mention the
  weather file elsewhere, or delete it.]

## Geospatial Analysis

- **Where crashes happen:** [Figure: density map, 2018-2025, with a caption stating the grid or pixel size
  and the colour scale.]
- **How concentrated they are:** the top 1% of grid cells ([GRID SIZE]) hold [X]% of crashes, and the top 5%
  hold [Y]%. [Repeat at a second grid size: [Z]%.]
- **Do hotspots persist?** [N] of the top 50 cells are the same in 2018-2021 and 2022-2025 (rank
  correlation [R]).
- **Where:** [Describe the highest-density areas, e.g. downtown and the main arterials, using community area
  names if you add the join.]
- **Extreme days:** [Figure: map of the quietest day, a typical day and the busiest day.]

## Limitations

- **Counts are not risk.** The data has no traffic volume, so busy places and hours have more crashes simply
  because there is more driving.
- **About 45% of primary causes are undetermined**, and the rest come from the reporting officer.
- **Explanations are consistent with the data but not proven** (lockdown, commuting, ice).
- **The geographic analysis excludes 0.8% of crashes** with no usable coordinates, and covers Chicago only, so
  the empty area around the city is not a lack of crashes.