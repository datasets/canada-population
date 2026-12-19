Canada's population grew by a record 1.2 million people in the year to April 2024, more than in any year since at least 1946. Then growth all but stopped: in the year to October 2026 it was just 136,000, or 0.3%, the slowest rate on record, just below the pandemic year to January 2021, and the population even dipped slightly in the last quarter of 2025. This dataset gives Statistics Canada's quarterly population estimates for Canada since 1946 and for every province and territory since 1951; the country had 41.9 million people in October 2026.

## What stands out

- **Canada passed 40 million in 2023**, up from 12 million in 1946; it passed 30 million in 1998.
- **Alberta and Yukon grew fastest** over the five years to July 2026, by 15% and 17%; Newfoundland and Labrador and the Northwest Territories grew least, by 5% and 3%.
- **Falls are rare**: the national population has shrunk in only two quarters since 1946, in the summer of 2020 and late 2025.

## Data

- `data/population.csv`: one row per region per quarter: the estimated population of Canada (from 1 January 1946) and of each province and territory (from 1 July 1951), on the first day of the quarter. Northwest Territories and Nunavut are reported together before July 1991 and separately from then. The national total jumps in 1949, when Newfoundland joined Canada.

Estimates before July 1971 are not adjusted for people missed by the census; later ones are, so there is a step in 1971 that shows up as a spike in 12-month growth. Recent quarters are preliminary or updated estimates and are revised as Statistics Canada gets fuller data on births, deaths and migration. Population growth comes from births minus deaths, international migration and moves between provinces; this file has the totals only.

## Source and licence

Statistics Canada, [Table 17-10-0009-01, Population estimates, quarterly](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1710000901). Reproduced and distributed under the [Statistics Canada Open Licence](https://www.statcan.gc.ca/en/terms-conditions/open-licence), which allows reuse, including commercial, with attribution; this package is labelled CC BY 4.0, the closest standard licence. Source: Statistics Canada, Table 17-10-0009-01 Population estimates, quarterly, released 16 December 2026. Reproduced and distributed on an "as is" basis with the permission of Statistics Canada.

## Upkeep

Updated quarterly. A GitHub Actions job checks Statistics Canada every week, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes.
