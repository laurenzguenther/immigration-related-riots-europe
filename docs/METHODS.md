# Methods and results

## What is counted

The unit is a riot connected to immigration in a European country, excluding Russia and Turkey, between 1948 and 30 November 2026. A violent crowd composed mainly of immigrants or their descendants is an immigrant riot. A native crowd enters through anti-immigration mobilisation or an immigrant-origin target. Direct native–immigrant clashes and inter-immigrant clashes form two further types. This does not count every riot by natives.

Stage 1 requires at least 50 people committing violence against persons, police or property. Stage 2 requires at least one of six gates: violence in three localities; 1,000 people present where violence occurs; a death from violence during the riot; at least 25 damaged or burned buildings or vehicles, or EUR 1 million in documented losses at 2026 prices; 50 arrests or detentions; or three days of violence. Inferred and thinly sourced readings are flagged. The complete rules and case-specific clarifications are in [DEFINITION.md](DEFINITION.md).

Connected places or nights form one event when the trigger is shared and no gap between violent dates exceeds seven days. A candidate is clear, borderline or excluded. The main series includes clear and borderline events. Borderline is an event classification; origin confidence is a separate field. Utrecht is clear as an event with low origin confidence. Mannheim remains included as borderline, with two verified violent dates and a separately recorded weak duration inference; the solidarity-demonstration confrontation is outside its scope.

## Data collection

Candidates were collected from national-language reporting, official accounts, historical research and existing chronologies. Research and coding used Claude Code and Codex, with repeated source reviews and rule-based consistency checks. Each candidate retains its classification, supporting facts and available source links. All 145 included events have source URLs; the 48 candidates without a recorded URL are excluded.

## Main results

The main series contains 145 events (73 clear and 72 borderline); 226 further candidates are excluded. The adopted count of deaths inflicted by rioters is 17.

The event types are immigrant riot: 74, native riot: 42, native–immigrant clash: 14, inter-immigrant clash: 15.

| Period | Years covered | Events | Events per year |
|---|---:|---:|---:|
| 2016-2026 | 10.92 | 54 | 4.95 |
| 2005-2015 | 11.00 | 40 | 3.64 |
| 1994-2004 | 11.00 | 15 | 1.36 |
| 1983-1993 | 11.00 | 16 | 1.45 |
| 1972-1982 | 11.00 | 13 | 1.18 |
| 1961-1971 | 11.00 | 3 | 0.27 |
| 1950-1960 | 11.00 | 3 | 0.27 |
| 1948-1949 | 2.00 | 1 | 0.50 |

The primary trend comparison uses equal eleven-year blocks counted backwards from 2026. The first block contains only 1948–49; 2026 ends on 30 November. Exposure in the final year is 334/365. The latest-to-previous ratio in events per year is 1.36; it ranges from 1.12 to 1.59 across the separately specified trend variants. Five-year and rolling-window results are retained as robustness results. Figure 1 uses complete years through 2025.

## Origin comparison

Each immigrant riot receives one primary group or remains origin undetermined. The groups are Muslim-majority country origins excluding the Black-origin category, Black origins including Black Muslims, and Other immigrant origins. These are origin categories, not observations of personal religion. There are 10 high-, 27 medium- and 24 low-confidence assignments, and 13 undetermined immigrant riots across all years.

High confidence rests on counts, court records or official statements with suitable scope. Medium confidence uses explicit participant descriptions or documented participant origins or an unambiguous group-specific celebration. Low confidence includes selected subgroups, population context, trigger-based inference and best estimates from combined evidence. A source that establishes presence does not establish predominance. Other participants have evidence notes and no extra primary event weight. Eleven assignments use local population evidence; Villiers uses a separate assessment combining population and participant evidence. The Belgian reassessments retain uncertainty and do not claim a suitable EU-inclusive youth majority was demonstrated. See [EVIDENCE.md](EVIDENCE.md) and [ADDITIONAL_PARTICIPATION.md](ADDITIONAL_PARTICIPATION.md).

The main comparison covers five countries: France, Germany, the Netherlands, Sweden and the United Kingdom, in 1990–2024. Of 41 immigrant riots, 32 have an assigned origin and 9 remain undetermined.

| Origin group | Assigned riots | Share of assigned riots | Share of immigrant-origin population |
|---|---:|---:|---:|
| Muslim-majority origin (non-Black) | 28 | 87.5% | 29.0% |
| Black | 3 | 9.4% | 11.4% |
| Other immigrant origins | 1 | 3.1% | 59.5% |

Population shares use immigrants, descendants and estimated later generations, anchored around 2020 with national sources from 2019–2023. Other is the residual. Modelled ranges combine stated assumptions and are not statistical confidence intervals. Dividing 1990–2024 events by population stocks around 2020 is a descriptive comparison, not a rate per person-year or an individual's probability of rioting. Historical population growth, age, sex and host-country composition are not adjusted for.

The secondary factors relative to Other are 57.42 for Muslim-majority origins and 15.60 for Black origins. They depend on one Other riot and become undefined if that event is unassigned. The direct Muslim-majority-to-Black ratio is 3.68, with population-scenario bounds 2.83 to 4.74. The assignment variants below show how strongly this comparison depends on evidential judgments; the strict-counts comparison can reverse the ordering.

Keeping the 32 assignments fixed and allocating the 9 unknown cases to any group gives the following separate bounds. They are not simultaneous and do not incorporate assignment error in the known cases.

| Group | Minimum share of all riots in scope | Maximum share of all riots in scope |
|---|---:|---:|
| Muslim-majority origin (non-Black) | 68.3% | 90.2% |
| Black | 7.3% | 29.3% |
| Other immigrant origins | 2.4% | 24.4% |

The approximate 32-country comparison covers the EU27, four EFTA states and the UK. There are 59 immigrant riots and 10 undetermined cases. Muslim-majority origin (non-Black): 42 riots, 85.7% of assigned riots and 24.1% of the estimated population; Black: 6 riots, 12.2% of assigned riots and 9.5% of the estimated population; Other immigrant origins: 1 riot, 2.0% of assigned riots and 66.4% of the estimated population. Five countries use national ancestry estimates. The other 27 use birthplace stocks around 2020, with Swedish register ratios estimating immigrants and their children from matching origin groups. Eighteen destinations use detailed Eurostat data and nine use UN data. The birthplace grouping is a proxy for origin, not measured ethnicity. Seven population scenarios cover alternative generation and unallocated-origin assumptions; their ranges are not confidence intervals. Later generations are included in the five national anchors and tested as a separate completion scenario for the other 27. See [the population calculation](POPULATION_32_COUNTRIES.md). The 2020–24 comparison is also exported separately.

## Robustness

`results/robustness.csv` includes clear events only, rule-specific addbacks, size cutoffs of 25, 40, 45, 50, 60, 75 and 100 under three range readings, and alternative crowd, destruction, death and origin rules. The combined coding envelopes are bounds across membership and measurement choices, not confidence intervals. Ordinal spread and crowd scores are not participant counts or monetary losses.

For a single approximate participant estimate equal to a cutoff, the main and lower readings exclude the case; the permissive upper reading includes it as borderline. This is a sensitivity convention, not a measured error interval. Other cutoffs compare the point estimate directly. Firminy's approximately 60 violent participants are distinct from the approximately 100 people who gathered beforehand. Villiers-le-Bel's close-to-100 estimate has no source-reported 90-person lower endpoint. Both remain in the main series at 50.

| Origin-assignment variant | Muslim-majority share | Black share | Other share |
|---|---:|---:|---:|
| Muslim-majority origin (non-Black), one origin per riot (main) | 87.5% | 9.4% | 3.1% |
| equal split across identified groups | 76.7% | 19.5% | 3.8% |
| North African, Middle Eastern, Afghan and Pakistani origins, one origin per riot | 84.4% | 9.4% | 6.2% |
| North African, Middle Eastern, Afghan and Pakistani origins, equal split | 73.8% | 19.5% | 6.7% |
| Bosnia and Herzegovina excluded from the Muslim-majority group | 87.5% | 9.4% | 3.1% |
| Netherlands Indonesia-origin population moved to Other | 87.5% | 9.4% | 3.1% |
| alternative case-level origin allocations | 83.9% | 12.9% | 3.2% |
| alternative allocations with uncertain plurality unassigned | 82.8% | 13.8% | 3.4% |
| low-confidence assignments set to origin undetermined | 75.0% | 18.8% | 6.2% |
| selected-case stress test: 23 origin assignments set to undetermined | 86.4% | 13.6% | 0.0% |
| low-confidence assignments and the selected 23 cases set to undetermined | 76.9% | 23.1% | 0.0% |
| medium-confidence (press-description) assignments set to origin undetermined | 87.0% | 13.0% | 0.0% |
| strict rule: only counts, court records or official statements (medium and low undetermined) | 57.1% | 42.9% | 0.0% |

The selected-case stress test sets 23 explicitly recorded origin assignments to undetermined; its combined variant also removes low-confidence assignments. This is a fixed case selection, separate from the variants defined by confidence level. The codebook identifies the weights and affected events. The codebook defines the case-allocation alternatives and lists every allocation that differs from the main comparison.

## Coverage and measurement

Older and small local events are harder to recover, so the catalogue is not a complete census. No omission rate has been estimated. The recorded alternative classifications show sensitivity to known coding choices, not to events never found.

Fifty-five included events have qualitative rather than numerical evidence on the violent crowd, and four have month-level violent dates. The data distinguish violent participants, attendance, arrests, approximate estimates and qualitative bounds. Source access, uncertain dates, population proxies, monetary-loss definitions and death-attribution alternatives are recorded with the relevant evidence. A zero rioter-inflicted death count means none was attributed under the stated event definition.

## Reproduction

Run `python3 reproduce.py` in the release folder after installing `requirements.txt`. It reclassifies candidates from `data/gate_facts.json`, checks classifications against `events.csv`, and regenerates tables and figures offline. It recomputes results from the coded data; it does not repeat the historical research. See [CODEBOOK.md](CODEBOOK.md), [EVIDENCE.md](EVIDENCE.md), [FIGURES.md](FIGURES.md) and the root source-rights inventory.
