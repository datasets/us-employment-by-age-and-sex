In 1960 only a third of American women aged 25–34 had a job, fewer than women in their 40s and 50s; in 2025 three in four did, about as many as women aged 35–54. The share of women and men in each age group who are employed, every year since 1948, from the Bureau of Labor Statistics' Current Population Survey (CPS).

This is a frozen snapshot of the BLS figures as retrieved on 13 December 2026. 2025 is the latest published annual estimate. It averages 11 months, leaving out October 2025, when the survey was not collected during the federal government shutdown.

## What stands out

In the early 1960s women aged 25–34 were less likely to have a job than older women: in 1964, 35% against 49% of women aged 45–54. The dip closed in the 1970s, and since 1976 the two age groups have been within five percentage points of each other. In 2025, 75% of women in both groups were employed.

Older women now work far more. In 1960, 36% of women aged 55–64 had a job; in 2025, 60% did. Over the same years the share for men of that age fell from 83% to 70%.

## Data

### data/employment-rate-by-age-and-sex.csv

One row per year and age group (976 rows), 1948–2025.

- `year`: calendar year. Values are BLS's published annual employment-population ratios: annual-average employment divided by the annual-average population. The 2025 figures average 11 months (no October).
- `age_group`: age in years. All ages 16 and over (`16+`), 16-19 and 20-24, ten-year groups from 25-34 to 55-64 and 65+ (every year from 1948), and five-year groups from 25-29 to 70-74 and 75+ (from 1994 only).
- `age_from`, `age_to`: the youngest and oldest age in the group; `age_to` is empty for the open-ended groups 16+, 65+ and 75+.
- `women`, `men`: the employment-population ratio: the percentage of the civilian non-institutional population in that group who had a job.

Values are copied from BLS (series IDs and titles in `archive/ln-series-selected.tsv`).

## How to read it

- **Employment, not labour-force participation.** People count as employed if, in the survey's reference week, they worked at least one hour for pay or profit, worked at least 15 hours unpaid in a family business or farm, or had a job they were temporarily absent from. Part-time work counts. Unemployed people and people not looking for work are both in the denominator.
- **Who is in the population.** Civilians aged 16 and over who are not in institutions such as prisons or nursing homes; members of the armed forces are excluded.
- **Generations.** Following one ten-year age group ten years later follows roughly the same generation (not the same people): women aged 25–34 in 1960 were 35–44 in 1970. The figures do not identify the effect of children on employment. Goldin and Mitchell (Journal of Economic Perspectives, 2017) trace women's working lives by birth cohort with other surveys; this table lets you rebuild the outline of that picture from published CPS figures.
- **Breaks in the series.** Population-control updates (normally each January) and survey changes affect comparability over time, particularly across the 1994 questionnaire redesign, which affected women's and men's rates differently. Values are as BLS publishes them, without adjustment (https://www.bls.gov/cps/documentation.htm#comp).

## Source and licence

US Bureau of Labor Statistics, Labor Force Statistics from the Current Population Survey, employment-population ratios by age and sex, not seasonally adjusted, annual averages: https://download.bls.gov/pub/time.series/ln/ (definitions: https://www.bls.gov/cps/definitions.htm).

BLS data are works of the US federal government and in the public domain (https://www.bls.gov/opub/copyright-information.htm). Please credit: US Bureau of Labor Statistics, Current Population Survey. The extract of the source file, the series list and the build script are in the repository (`archive/`, `scripts/build.py`).

## Upkeep

Frozen snapshot, retrieved 13 December 2026. BLS publishes each year's annual averages in January. To refresh, filter the series in `archive/ln-series-selected.tsv` from `ln.data.1.AllData` (see `archive/PROVENANCE.md`) and run `python3 scripts/build.py`.
