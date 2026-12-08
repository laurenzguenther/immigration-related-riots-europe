# Population inputs for the 32-country comparison

The main comparison uses national estimates for Germany, France, the Netherlands, Sweden and the United Kingdom. The supplementary 32-country comparison keeps those five estimates and estimates populations for another 27 countries. Event inclusion and origin assignments are the same in every population scenario.

## Source observations

`data/population_foreign_born.csv` contains the birthplace observations for the 27 additional countries. Eighteen use Eurostat's detailed population-by-country-of-birth table (`migr_pop3ctb`, all ages, both sexes, persons) on 1 January 2020. Nine use UN International Migrant Stock 2024 estimates for mid-2020 where a suitable detailed Eurostat table is unavailable. These nine UN destination series use country of birth. Each row supplies its source URL, reference period and statistical flag.

| Source | Destination codes |
|---|---|
| Eurostat migr_pop3ctb | AT, BE, CH, CZ, DK, EE, FI, HU, IS, IT, LI, LT, LU, LV, NO, RO, SI, SK |
| UN DESA International Migrant Stock 2024 | BG, CY, ES, GR, HR, IE, MT, PL, PT |

The five national estimates come from `population_estimates.csv`, with their own reference years and definitions described in that file and `population_components.csv`. They include estimates for later generations. The 27-country extrapolation estimates immigrants and their native-born children; it does not measure all generations. A separate scenario adds a later-generation completion assumption. Neither the central calculation nor these scenarios reconstructs population exposure over the entire 1990–2024 event window.

## Origin groups and incomplete detail

The origin assignments are supplied row by row. The Muslim-majority-origin category uses the project's country-of-origin definition, including Kosovo; it does not measure individual religious belief. The `Black` column for the 27 modeled countries is a geographic proxy covering sub-Saharan Africa, the Caribbean and Sudan. Birthplace is not an observation of ethnicity: this proxy includes non-Black residents from those origins and excludes Black residents born elsewhere. The same geographic mapping is used on both sides of the Swedish calibration. Remaining mapped origins enter Other immigrant origins. The five national anchors retain their documented national definitions.

Former Soviet, Yugoslav and Serbia-and-Montenegro origin totals are allocated across their successor origins in proportion to directly reported successor-country stocks in the same destination. Kosovo is a successor for the Yugoslav and Serbia-and-Montenegro totals. The Netherlands Antilles maps to the Caribbean proxy, and former Czechoslovakia maps to Other. Generic residual origins are allocated in proportion to directly mapped group stocks in that destination, before historical totals are allocated. The resulting three-group sum equals the reported foreign-born total.

Eurostat's unknown-birthplace category (`UNK`) is outside its reported foreign-born total (`FOR`) and is not added to that total. Missing observations are never read as observed zero. The exported residual is the reported foreign-born total minus the mutually exclusive origin rows; a separately reported residual is checked against that difference. Status flags, including estimates and provisional observations, remain in the input. Raw historical and residual counts remain visible alongside the allocation rule and permitted groups.

## Children of immigrants

`data/population_calibration.csv` supplies Statistics Sweden's 2021 and 2023 observations by origin, using the same origin set for foreign-born residents and native-born children. Children with one native-born parent receive full weight; children whose two foreign-born parents have different origins receive half weight for each origin. These are origin weights, not a count of persons with any ancestry from each group. Unknown and mixed historical origins are excluded from both sides of the calibration.

For each group, the factor is `(foreign-born residents + native-born children) / foreign-born residents`, calculated as a ratio of sums. The primary calculation applies the 2021 Swedish factor to each modeled country's allocated 2020 foreign-born stock. The 2023 factor provides a calibration-year alternative. Transferring Swedish generation ratios to other countries is an explicit modeling assumption.

| Calibration year | Group | Foreign-born residents | Native-born children, weighted | Factor |
|---|---|---:|---:|---:|
| 2021 | Black | 214,067 | 116,161.0 | 1.542639 |
| 2021 | Muslim-majority origin (non-Black) | 777,797 | 372,019.0 | 1.478298 |
| 2021 | Other immigrant origins | 1,023,499 | 897,496.5 | 1.876890 |
| 2023 | Black | 220,908 | 123,235.0 | 1.557857 |
| 2023 | Muslim-majority origin (non-Black) | 801,867 | 397,968.0 | 1.496302 |
| 2023 | Other immigrant origins | 1,074,910 | 916,560.0 | 1.852685 |

## Population scenarios

`results/population_32_country_scenarios.csv` reports all three group populations, population shares and riot-rate ratios for each scenario. The five national anchors stay fixed in every scenario. The alternatives are conditional scenarios, not confidence intervals or unconditional bounds, and do not exhaust all population uncertainty.

| Scenario | Assumption for the other 27 countries |
|---|---|
| `primary` | Central allocation of historical and residual origins, multiplied by the 2021 Swedish factors. |
| `calibration_2023` | Central allocation with the 2023 Swedish factors. |
| `foreign_born_only_for_27` | Central allocation with no added descendants. |
| `later_generation_completion_for_27` | Primary estimates multiplied by `1 + 971367 / 4438900`, approximately 1.21883. The numerator is the Dutch observed third generation under age 55; the denominator is the all-age first and second generation. Applying this proportion to each group in the 27 countries is a completion assumption, not an observed third-generation count there. The Dutch source and component are documented in `population_components.csv`. |
| `unknown_to_muslim_majority` | Assign each historical or residual row entirely to Muslim-majority origins when that group is compatible with the row; otherwise retain the central allocation. Apply the 2021 factors. |
| `unknown_to_black` | Assign each historical or residual row entirely to the Black geographic proxy when compatible; otherwise retain the central allocation. Apply the 2021 factors. |
| `unknown_to_other` | Assign each historical or residual row entirely to Other when compatible; otherwise retain the central allocation. Apply the 2021 factors. |

The direct Muslim-majority-to-Black rate ratio is `(assigned Muslim-majority riots / Muslim-majority population) / (assigned Black riots / Black population)`. These are event frequencies per population, not individual participation rates. The supplementary comparison contains 42, 6 and 1 assigned events in the three groups, respectively, plus 10 events without an assigned origin. Unknown-origin events are excluded from all three group numerators.

## Reproduction

`python3 reproduce.py` rebuilds `data/population_all_europe_approx.csv` from the two observation files and the five national estimates through `code/population.py`, then rebuilds the comparison and scenario results. The source observations, mapping, allocation rules and calibration components are included, so no network request is needed. Population totals are rounded to one decimal per country and group before aggregation. Source and reuse information is in [DATA_SOURCES_AND_RIGHTS.md](../DATA_SOURCES_AND_RIGHTS.md).
