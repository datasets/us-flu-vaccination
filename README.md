Flu vaccination in the US has fallen from its peak around the start of COVID. 44% of people aged 6 months and over were vaccinated against flu in the 2024-25 and 2025-26 seasons, against 52% in 2019-20 and 2020-21. Among children aged 6 months to 17 coverage fell from 64% in 2019-20 to 51% in 2025-26. This dataset has CDC's FluVaxView estimates of flu vaccination coverage at the end of every season since 2009-10 for the US, HHS regions and states, by age group and by race and ethnicity, and national coverage month by month through each season.

## What stands out

- **Coverage peaked in 2020-21 and has fallen back.** 41% of everyone 6 months and over were vaccinated in 2009-10, 52% in 2020-21, 47% in 2023-24 and 44% in 2024-25 and 2025-26. That is below most of the 2010s (45% to 49%), but not all: it was 43% in 2010-11, 42% in 2011-12 and 42% in 2017-18, before COVID.
- **Children's coverage is back to 2010-11 levels.** 64% of children were vaccinated in 2019-20 and 51% in 2025-26; 50% in 2024-25 was the lowest since 2009-10 (44%).
- **Older adults too.** 75% of people 65 and over were vaccinated in 2020-21 and 64% in 2025-26.
- **States differ widely.** In 2025-26 coverage ranged from 32% in Idaho, 34% in Wyoming and 35% in Florida to 56% in DC, 57% in Vermont and 60% in Massachusetts.

## Data

- `data/end-of-season.csv`: coverage by the end of May (the season's final cumulative estimate), with 95% confidence intervals and sample sizes, for the US, the ten HHS regions, states, DC and some local areas, by age group (from 6 months to 4 up to 65 and over, with high-risk adult groups) and by race and ethnicity (all ages).
- `data/national-by-month.csv`: US coverage at the end of each month from July to May, by age group, showing how fast each season's vaccination builds.

## Caveats

- **Survey estimates.** Coverage comes from the National Immunization Survey-Flu (children) and the Behavioral Risk Factor Surveillance System (adults), which rely on reported vaccination; for children, parents over-reported flu shots by about 9 points in one study CDC cites. Use the confidence intervals for small states and groups.
- **Seasonal vaccine only.** The 2009 H1N1 pandemic vaccine, which CDC also reports, is not included.
- **Some estimates are missing** where samples were too small (for example one state in 2025-26), and CDC labelled the 2023-24 all-ages rows differently; they are mapped to the usual age groups here. American Indian or Alaska Native and Asian groups are reported only for 2009-10.

## Source and licence

Centers for Disease Control and Prevention, [Influenza Vaccination Coverage for All Ages (6+ Months)](https://data.cdc.gov/Flu-Vaccinations/Influenza-Vaccination-Coverage-for-All-Ages-6-Mont/vh55-3he6) (FluVaxView), data.cdc.gov, retrieved 19 December 2026; the file is archived, gzipped, in `archive/`.

Public domain. CDC data are works of the US federal government, which have no copyright under [17 U.S.C. 105](https://www.law.cornell.edu/uscode/text/17/105). Credit: "Source: CDC FluVaxView."

Changes made here: end-of-May estimates picked out for each season, county estimates and the H1N1 vaccine left out, age labels written out, and confidence intervals split into two columns.

## Upkeep

Living, updated monthly. CDC publishes final estimates for each season in the autumn and monthly estimates during the season; a GitHub Action (`.github/workflows/update.yml`) runs on the 11th of each month, re-downloads the data, rebuilds `data/`, runs the data gate and commits, and opens an issue so the figures quoted here and in the chart are updated.
