# Codebook

The release includes `neighbourhood_evidence.json`, `neighbourhood_calculations.csv`, `death_evidence.json` and `death_cases.csv`. Their definitions, denominators, source limitations and death-attribution alternatives are documented in [EVIDENCE.md](EVIDENCE.md). Population calculations carry no event weight. The source roles are `demographic calculation` and `death evidence`.

The release includes [additional-participation evidence](ADDITIONAL_PARTICIPATION.md), with participant reports, uncertain mappings, population context and assessed source claims in separate filterable rows. The current documentation and reproduction checks are described in [VERIFICATION.md](VERIFICATION.md).

Missing values are empty cells. Lists inside a cell are separated by semicolons unless stated otherwise. Keys differ by file and are given per file below: `event_id` joins `events.csv`, `sources.csv`, `gate_facts.json`, `origin_assignments.csv` and `monetary_conversions.csv`; the population estimates use `country`, population components use `component_id`, and the approximate 32-country population table uses (`country`, `group`). Population files do not join to events. Rules referred to by section are in `DEFINITION.md`.

## data/events.csv

One row per reviewed candidate (381 rows), including every candidate that is out of the main series.

| Column | Meaning |
|---|---|
| `event_id` | Stable identifier. Components split from a wider record carry a suffix (for example EU-034-AUGUST). |
| `parent_id` | The wider record a component replaces. Never count a parent and its included components together. |
| `title` | Short description with place and date. |
| `year` | Year of the first violent day. |
| `country` | Two-letter country code (UK for the United Kingdom). |
| `start_date`, `end_date` | Assigned calendar event endpoints (YYYY-MM-DD, or YYYY-MM when only the month is known). A night can end on the following calendar day while its entry in `violent_dates` uses the starting evening. An uncertain endpoint may be empty; see `end_date_status` and `date_note`. |
| `end_date_status`, `date_note` | Explicit uncertainty and the event-boundary/date explanation. An empty status means no additional endpoint status was assigned. |
| `uncertain_dates` | Candidate dates that were not verified as qualifying violence; excluded incidents are explained in `date_note` instead. |
| `date_precision` | day / month / year: finest precision of the documented violent dates. |
| `date_conflict` | Disagreement between sources on the dates, if any, and how it is coded. |
| `violent_dates` | Every documented day of crowd violence (evening date for night riots). |
| `direction` | immigrant riot / native riot / native–immigrant clash / inter-immigrant clash; empty for candidates never coded as events. |
| `classification` | clear / borderline / out (section 8). |
| `main_series` | yes for clear and borderline events. |
| `classification_reason` | The rule and fact behind the classification, including every borderline reason. |
| `out_rule_groups` | For out rows: the rule groups that failed (size_cutoff, crowd_1000, destruction, deaths, inferred_composition, counter_protest, border, wave_rule, stage2_not_documented) or a reason that is not added back (for example scope, duplicate, superseded_by_component, below_gates, composition_unresolved). |
| `gates_passed` | Stage 2 gates passed (three localities, 1,000 crowd, death, destruction, arrests, three days). |
| `addback_eligible` | yes if the out event fails only rules that the robustness analysis adds back and has scores for it. |
| `violent_count_status` | counted / range from source / uncounted-qualitative (section 5). |
| `violent_count_precision` | Additional precision annotation when assigned. An approximate source estimate is not an exact total or a verified minimum; see the evidence text. Empty means no separate annotation, not that the number is exact. |
| `violent_low`, `violent_high` | Numerical participant inputs adopted from sources; empty when uncounted. A single approximate estimate is stored in `violent_low`, with `violent_high` empty. The names do not turn an estimate into a verified lower or upper bound. See `violent_count_precision` and `violent_evidence`. For multi-day events the inputs can describe different days' groups. |
| `violent_qualitative_floor` | 200 ("hundreds") or 2,000 ("thousands") for uncounted events; used only in the cutoff robustness. |
| `violent_evidence` | Short paraphrase or quote of the evidence on the violent crowd. |
| `violent_wording_verification` | For the 19 events passing Stage 1 on "hundreds" wording: verified / not verified: wording differs / unverified: source unreachable (checked 4 December 2026 against the cited sources). Of the five not verified, a further search confirmed one (Rosarno 2010, TIME); the other four are borderline. |
| `arrests` | Arrests or detentions tied to the event. |
| `crowd_present` | Whole crowd present where the violence happened. |
| `localities_with_violence` | Number of localities with documented crowd violence (section 6). |
| `locality_level` | municipality, first-level district of a named large city, or mixed. |
| `localities_counted` | The counted locality units; empty when the count is a source count without a list. |
| `documented_violent_days` | Number of entries in `violent_dates`. |
| `days_of_violence_narrative` | Days of violence stated in a narrative source; a three-day gate resting only on this is weak. |
| `duration_qualitative_floor`, `duration_qualitative_basis` | Inferred minimum and its reasoning under a qualitative narrative reading. Neither an exact count nor a verified lower bound. This duration gate is weak and cannot pass cutoffs above the inferred minimum. |
| `destroyed_objects` | Documented burned or damaged buildings and vehicles. |
| `destruction_eur_2026` | Documented loss in 2026 euros. |
| `deaths_during_riot_any_cause` | Number of deaths from violence during the riot, any perpetrator (Stage 2 gate); empty when a death is reported without a usable count or cause. |
| `deaths_note` | Explanation of the all-cause death count, or why that count is unavailable. |
| `deaths_inflicted_by_rioters` | Deaths inflicted by rioters (fatality statistic); 0 means none found, not proven absence. |
| `composition_basis` | direct (evidence on the crowd) / inferred (from the neighbourhood, section 4.1) / borderline. |
| `spread_main`, `spread_lower`, `spread_upper` | Ordinal spread score 1–4 (1, 2–5, 6–50, more than 50 localities) and its recorded alternatives. |
| `crowd_main`, `crowd_lower`, `crowd_upper` | Ordinal crowd score 1–4 (dozens, hundreds, thousands, tens of thousands of violent participants) and alternatives. |
| `immediate_trigger` | PoliceIncident, CrimeByImmigrantMinority, RumouredCrime, AsylumShelterSiting, MigrantCampConditions, FootballCelebration, OrganisedMarchNoSingleIncident, ReligiousOffence, Other. |
| `actor_origin_concept`, `target_origin_concept` | Broad origin region of the violent crowd and of the attacked group (Muslim-associated origin regions, Black origin regions, Other identified region, Mixed or unknown, native, not applicable). Descriptive; the origin comparison uses `origin_assignment`. |
| `origin_assignment` | For immigrant riots: Muslim-majority origin (non-Black) / Black / Other immigrant origins / origin undetermined (section 4.2). |
| `origin_confidence` | Evidence level of the origin assignment (section 4.2): high (counts by origin among arrestees, suspects, defendants or convicts, court records or an official statement, including a police-attributed crowd description); medium (explicit press or scholarly descriptions of the rioting crowd's origin that are consistent, or named participant origins or a trigger that identify one group); low (24 assignments: a subgroup judged representative, such as foreign-national convicts only, a few named defendants or arrestees; a partisan first-hand account; the trigger alone; the population of the riot areas; or one anonymous officer's statement); undetermined (origin undetermined). |
| `origin_evidence_basis` | What the sources say about the crowd's origin, naming the outlets, and any contradicting source (complete text; not shortened). |
| `origin_review_status` | Current assessment and remaining assignment uncertainty, where a separate note is supplied. Also present in `origin_assignments.csv`. |
| `other_groups_participating` | Retained reports of additional participants, as "group: detail". Some descriptions require uncertain group mappings or come from uncorroborated reporting; filter by `evidence_basis`, `source_confidence` and `mapping_confidence` in `additional_participation.csv`. An unmappable description does not count as a named group. Demographic background and rejected or unverified claims are excluded from this field. |
| `inclusion_reason` | Explanation of the adopted inclusion or exclusion and its supporting evidence. |
| `source_status` | sources recorded / inherited from parent record … only / no source URL recorded in the project archive. |

Types: `year`, counts and money are numbers (integers except where a source gives a range end); `main_series` is yes/no; list columns are text. Primary key: `event_id` (unique).

A single approximate participant estimate exactly equal to a tested cutoff does not establish that minimum: main and lower readings exclude it, while the upper/permissive reading retains it as borderline. The upper/permissive reading does not supply an observed upper endpoint. Other cutoffs compare the point estimate directly; no error interval is invented. See DEFINITION.md, Stage 1.

## data/sources.csv

One row per source and use; key (`event_id`, `role`, `url`). Roles are `event` (event facts and inclusion), `dates`, `origin`, `spread`, `crowd`, `candidate record` (a source associated with a reviewed candidate), `inherited from parent` (a split component uses its parent event's source), `additional participation`, `participation context`, `demographic calculation`, and `death evidence`. The evidence guides explain the latter four roles. `provenance` identifies the kind of source record. `paraphrase` contains a complete short source summary or an explicitly identified assessment of multiple sources; it is not a full article. `publisher` and `date` are supplied where recorded.

## data/gate_facts.json

The coded facts the rule engine reads: `{"candidates": [...]}`, one entry per candidate with `event_id`, `fixed_out` and `facts`. `fixed_out` is null or `{group, reason}` for candidates kept out on scope, event-unit or other documented exclusion grounds without a separate measurement of the threshold facts; the engine returns out for them before reading facts. `facts` is null for those, otherwise an object with the fields below. Names differ from `events.csv` where shown.

| JSON field | `events.csv` column | Type, unit, meaning |
|---|---|---|
| `violent_low`, `violent_high` | same | number of people; null when uncounted |
| `violent_count_status` | same | counted / range from source / uncounted-qualitative |
| `violent_count_precision` | same | source precision annotation where assigned; estimates remain approximate |
| `violent_qualitative_floor` | same | 200 or 2,000 or null; cutoff robustness only |
| `violent_qualitative_pass` | none | true if explicit wording establishes a violent crowd clearly above 50 |
| `violent_qualitative_basis` | none | wording / localities (crowd clashes in at least five localities at once) |
| `violent_stage1_not_shown` | none | true if the evidence shows no group of 50; the engine then returns out on size |
| `violent_evidence_text` | `violent_evidence` | text |
| `stage1_thin` | none | text; a non-empty value makes the event borderline (for example unconfirmed wording) |
| `crowd_total` | `crowd_present` | number of people present where the violence happened |
| `arrests` | same | number of arrests or detentions tied to the event |
| `localities` | `localities_with_violence` | count of localities (section 6) |
| `days` | `days_of_violence_narrative` | days stated in a narrative source |
| `violent_dates` | same | list of ISO dates |
| `duration_qualitative_floor` | same | inferred minimum under a weak narrative reading; not a verified lower bound |
| `duration_qualitative_basis` | same | explanation of the inference and its limits |
| `date_precision` | same | day / month / year |
| `deaths_any` | `deaths_during_riot_any_cause` | number; null when a death is reported without a usable count or cause (see `deaths_any_note`) |
| `deaths_any_note`, `date_conflict` | `deaths_note`, `date_conflict` | text |
| `deaths_rioters` | none | deaths caused by rioters (death-gate robustness) |
| `destr_objects` | `destroyed_objects` | number of buildings and vehicles |
| `destr_eur_today` | `destruction_eur_2026` | euros, 2026 prices |
| `composition` | `composition_basis` | object: `basis` (direct / inferred / borderline), `youth_share` (0 to 1) and `reason`; the two Brussels New Year's Eve records also give the share per commune, the lowest commune, the outside-EU27 all-age share per commune, the arrest-weighted share by police zone, the searches for direct evidence and the caveats |
| `thin_gates` | none | object: gate name to the reason it rests on one source or an inference; a gate listed here does not count as a strong gate |
| `forced_borderline` | none | list of reasons that make the event borderline (documented classification reasons) |
| `route_thin` | none | text; borderline reason on the route (immigration link) |
| `unresolved_gate` | none | text; borderline reason on an unresolved gate fact |
| `stage2_fail_group`, `stage2_fail_note` | `out_rule_groups`, `classification_reason` | rule group and text used when no Stage 2 gate passes |

## data/origin_assignments.csv

One row per main-series immigrant riot; key `event_id`. `origin_confidence` is high / medium / low / undetermined. `evidence_type` names the kind of evidence (counts, official statement, press: several outlets agree, press: one outlet and no contradiction, contradiction between sources, description does not map to one group, and so on); `basis` gives the complete evidence text; `unverified_origin_mentions` records group mentions that could not be verified and are not documented participation. The columns `<variant>__<group>` give each group's weight under each variant: 1 or 0 for single-origin allocations, and fractional weights for equal-split allocations: main; equal_split (fractional credit across identified groups); regional_single_origin and regional_equal_split (regional definition covering non-Black North African, Middle Eastern, Afghan and Pakistani origins); alternative_origin_allocation (alternative case-level allocations, as specified below); alternative_origin_allocation_plurality_restricted (the same alternative with specified uncertain-plurality cases unassigned); low_confidence_undetermined (low set undetermined); medium_undetermined (medium set undetermined); strict_counts_only (only high assignments kept: the counts-or-official-statements rule); selected_cases_undetermined (the selected set of 23 assignments listed below set undetermined); low_and_selected_cases_undetermined (the union of low-confidence assignments and the selected set of 23 assignments set undetermined). All zeros mean origin undetermined. Where no Other riot has an assigned origin, rates relative to Other are empty (not defined). `robustness.csv` also reports the direct Muslim-majority-to-Black rate ratio for every variant and both comparison windows; it is empty when no Black riot credit is assigned. `main_results.json` reports that direct ratio for the three comparisons using the main origin allocation.

The selected-assignment sensitivity affects these 23 events: `EU-010`, `EU-011`, `EU-014-HANDSWORTH`, `EU-030`, `EU-037`, `EU-085`, `EU-087`, `EU-088`, `EU-090`, `EU-093`, `EU-094-UTRECHT`, `EU-096`, `EU-100`, `EU-100-2023`, `EU-108`, `EU-109`, `EU-188`, `EU-199`, `EU-209`, `R-C24`, `R-C40`, `W-18`, `W-28`. The CSV supplies the complete weights for every alternative, including both case-allocation alternatives.

## data/population_estimates.csv

One row per comparison country; key `country`. Columns: `anchor_year`; `resident_population` (people, Eurostat 1 January) and its source; `immigrant_origin_total` with `_lower` and `_upper` (people: immigrants, their children and estimated later generations); `muslim_majority` and `black` with `_lower` and `_upper` (people); `muslim_majority_regional_definition`, `muslim_majority_bosnia_excluded`, `muslim_majority_without_nl_indonesia` (people, robustness definitions); `method` (how the main values are built from the components, followed by the formula of the regional estimate and the total); `sources` (URLs separated by " | "). Other = total minus the two groups. Lower and upper values are scenario bounds, not confidence intervals.

## data/population_components.csv

Every component behind `population_estimates.csv`; key `component_id`. The identifier is stable for the underlying component; wording and numerical corrections do not change it. `source_category` distinguishes valid categories such as the two Bangladeshi and two Albanian rows in the UK. No rows are deduplicated. `group` is muslim_majority (the North African, Middle Eastern, Afghan and Pakistani base and each further Muslim-majority origin in the country-of-origin definition; `kind` add or remove), black (each component model), immigrant_origin_total, or a sensitivity row that is not part of the main sum (Bosnia, removed only in the Bosnia-excluded variant; Indonesia in the Netherlands). `base` is the observed count, `descendant_factor` the multiplier for children of immigrants, `later_generation_completion_rate` the added share for later generations; `lower`, `central`, `upper` are people; `formula` states the calculation and its assumptions; `sources` the inputs. Summing `central` (and `lower`, `upper`) of the muslim_majority rows with kind base, add or remove, or of the black rows, reproduces the values in `population_estimates.csv`.

## data/population_all_europe_approx.csv

Derived primary population estimates; key (`country`, `group`). `population` is people, rounded to one decimal. `foreign_born_input` is the allocated foreign-born stock before descendant multiplication; it is empty for the five national anchors, whose own components are in `population_components.csv`. `anchored` identifies those five countries; `reference_period` records the source period, and `method` explains the estimate. The 27 modeled countries estimate immigrants and native-born children; the five national anchors also include later generations. [Population methods](POPULATION_32_COUNTRIES.md) explain sources, mapping and all scenarios.

## data/population_foreign_born.csv

Source observations for the 27 modeled countries; key (`country`, `origin_code`). `population` is the observed or source-estimated foreign-born count, not a descendant estimate. `group` is the directly mapped group or `Unallocated`. `allocation` is `direct`, `historical` or `unallocated`; `successor_codes` lists historical successors separated by semicolons, and `possible_groups` lists compatible groups separated by vertical bars. `origin_name`, `reference_period`, `source`, `source_url` and `status_flag` preserve source identification and qualification. For residual rows, population is derived by subtraction from the reported foreign-born total and checked against a separately reported residual when present. Empty status flags mean no source flag is recorded, not missing population.

## data/population_calibration.csv

Swedish observations for the descendant calibration; key (`country`, `year`, `origin_code`). `origin_name` and `source_url` identify the origin and source. `group` gives the same origin mapping as the foreign-born input; `Unallocated` rows are excluded from both calibration sums. `foreign_born` counts foreign-born residents and `descendants` counts weighted native-born children, including children with one native-born parent. The group factor is the ratio of summed foreign-born-plus-descendant counts to summed foreign-born counts in the same year.

## results/population_32_country_scenarios.csv

One row per (`scenario`, `group`). `immigrant_origin_population` is the scenario population; `population_share` and `share_of_assigned_riots` are fractions, and `assigned_riots` is the event count. `rate_vs_other` is the event rate divided by Other's rate. `muslim_majority_rate_vs_black` is the direct ratio between those two groups, repeated on each group row within a scenario. The seven scenarios and their coverage are defined in [Population methods](POPULATION_32_COUNTRIES.md).

## data/monetary_conversions.csv

One row per event with a monetary destruction value; key `event_id`. `original_amount` in `original_currency` of `original_year`; `price_index_original_year` and `price_index_2026` (national consumer price index: ONS CPI, INSEE CPI, SCB CPI or Eurostat HICP; the 2026 value is the average of the months listed in `months_2026_used`); `price_factor_to_2026` = their ratio; `exchange_rate_eur_per_unit` (1 / the 2026 average ECB reference rate; fixed rate for French francs); `computed_eur_2026` = amount x price factor x exchange rate; `stored_eur_2026` is the value used by the rule engine (`destruction_eur_2026`) and `rounded_factor_eur_2026` the comparison value calculated with rounded factors; `stored_basis` is the recorded statement; `event_source_urls` lists the event's sources; `amount_source_note` says where the amount is confirmed; `price_series` and `exchange_series` name the series used (identifier, URL and the periods averaged); `averaging` states the formula; `factor_source` identifies the retrieval date and last month used.

## results/

Written by `reproduce.py`: `main_results.json` (headline numbers), `annual_counts.csv`, `blocks_11_years.csv` (the main trend comparison) and `rolling_five_years.csv` (robustness only) (main-series counts and score sums by type), `origin_comparison_1990_2024.csv` (main, five countries), `origin_comparison_2020_24.csv` and `origin_comparison_32_countries_1990_2024.csv` (robustness), and `robustness.csv` (one row per variant; block columns compare 2016–26 with 2005–15 and with the highest earlier 11-year block; the five-year columns are robustness only: "prior peak" is the highest five-year window ending by 2019 and `ratio` divides 2020–24 by it; episode shares and rates refer to the five-country comparison).

Per file (all written by `reproduce.py`; counts are events, scores are sums of ordinal points, shares are fractions between 0 and 1, rates are ratios of episodes per immigrant-origin resident; empty means not defined):

- `annual_counts.csv`, key (`year`, `direction`): `events`, `spread`, `crowd` (score sums of main-series events).
- `blocks_11_years.csv`, key (`block`, `direction`; direction "all" for every type): 11-year blocks counted back from 2026 (2016–2026, 2005–2015, ...); `covered_from` (1948 for the earliest block), `end`, `years_covered` (2016–2026 is 10 + 334/365 years, 2026 to 30 November), `events`, `events_per_year`, `spread` and `crowd` (main score sums) and their per-year rates.
- `rolling_five_years.csv` (robustness only), key (`start`, `end`, `direction`; direction "all" for every type): `events` and `spread_`/`crowd_` `main`, `lower`, `upper` score sums.
- `origin_comparison_1990_2024.csv`, `origin_comparison_2020_24.csv` and `origin_comparison_32_countries_1990_2024.csv`, key `group`: `assigned_riots` (in the window and scope), `share_of_assigned_riots`, `immigrant_origin_population` (people), `population_share` with `_lower` and `_upper` (equal to the value for the approximate 32-country population), `rate_vs_other` with population-scenario `_lower` and `_upper` (empty for the 32-country comparison).
- `robustness.csv`, key (`family`, `variant`): `events 2016-26`, `per year 2016-26`, `events 2005-15`, `per year 2005-15`, `highest block before 2016`, `block ratio 2016-26 / 2005-15`, `block ratio 2016-26 / highest earlier`, `two latest blocks above all earlier`, `spread block ratio 2016-26 / 2005-15`, `crowd block ratio 2016-26 / 2005-15`, and per type `... 2016-26` and `... 2005-15`; then, robustness only, event counts by type and five-year window ("prior peak" = highest five-year window ending by 2019; `prior peak windows` lists the windows), `ratio` (frequency, 2020–24 against the prior peak), spread and crowd sums and ratios, `deaths by rioters`, the five-country origin columns for 1990–2024 (episodes, undetermined episodes, episode and population shares, rates vs Other) and the same episode shares and rates for 2020–24 (suffix `2020-24`) and `changed_events` (events added or removed against the main series). `Muslim-majority (non-Black) rate vs Black` is the direct ratio for 1990–2024, and the same column with suffix `2020-24` covers 2020–2024. Each uses that row's origin weights and population scenario. An empty value means no Black riot credit is assigned; a value of zero means Muslim-majority riot credit is zero while Black riot credit is positive.
- `main_results.json`: `main_series_events`, `classification_counts`, `events_by_type`, `blocks_11` (per block: years covered and, for all events and each type, events, events per year, spread and crowd sums and per-year rates), `blocks_11_summary` (ratios of the latest block to 2005–15 and to the highest earlier block), `five_year_windows_robustness_only` (2020–24, previous peak, windows, ratio, 2021–25), `by_type` (the same five-year comparison per type, robustness only), `deaths_inflicted_by_rioters`, `combined_coding_envelope_blocks_11` (`latest_range`, `previous_range`, `ratio_lower`, `ratio_upper`: worst-case coding envelope on 2016–26 against 2005–15 per year) and `combined_coding_envelope_five_year_robustness_only`, `origin_comparison_1990_2024`, `origin_comparison_2020_24` and `origin_comparison_32_countries_1990_2024` (each with immigrant riots, undetermined riots, groups and `muslim_majority_rate_vs_black`; the 1990–2024 comparison also has `missing_origin_bounds`), `assigned_immigrant_riots_all_years`.

## Case-allocation sensitivity definitions

The two case-allocation alternatives vary individual origin judgments while holding event inclusion and population denominators fixed. They are specified by the weights in `origin_assignments.csv`, rather than by a common confidence cutoff. The plurality-restricted alternative additionally leaves unassigned the cases in which the recorded participant evidence was judged insufficient to identify the largest group. The table below lists every event for which either alternative differs from the main allocation; all other allocations are unchanged.

| Event | Main allocation | Alternative allocation | Alternative with uncertain plurality unassigned |
|---|---|---|---|
| EU-014-HANDSWORTH | Other immigrant origins | Black | Black |
| EU-014-LONDON | Undetermined | Black | Black |
| EU-042 | Undetermined | Muslim-majority origin (non-Black) | Muslim-majority origin (non-Black) |
| EU-044 | Muslim-majority origin (non-Black) | Black | Black |
| EU-090 | Muslim-majority origin (non-Black) | Undetermined | Undetermined |
| EU-100 | Muslim-majority origin (non-Black) | Undetermined | Undetermined |
| EU-100-2023 | Muslim-majority origin (non-Black) | Undetermined | Undetermined |
| EU-108 | Muslim-majority origin (non-Black) | Undetermined | Undetermined |
| EU-188 | Muslim-majority origin (non-Black) | Muslim-majority origin (non-Black) | Undetermined |
| EU-198 | Undetermined | Muslim-majority origin (non-Black) | Muslim-majority origin (non-Black) |
| EU-209 | Muslim-majority origin (non-Black) | Muslim-majority origin (non-Black) | Undetermined |
| R-C24 | Muslim-majority origin (non-Black) | Undetermined | Undetermined |
| R-C40 | Muslim-majority origin (non-Black) | Muslim-majority origin (non-Black) | Undetermined |
| W-18 | Muslim-majority origin (non-Black) | Undetermined | Undetermined |
| W-28 | Muslim-majority origin (non-Black) | Undetermined | Undetermined |

The selected-case stress test sets the explicitly listed 23 assignments to undetermined. It tests a chosen set of case judgments involving participant-origin descriptions, group-specific mobilisation, local population evidence or the interpretation of mixed-crowd reports. Membership is fixed by the event list; this is not a uniform confidence threshold. It includes some assignments supported by official descriptions and therefore differs from removing all low-confidence cases. The combined variant removes the union of that set and low-confidence assignments. Every underlying weight remains available in the CSV.

## ACLED omission supplement

`data/acled_additions_evidence.json` links ten integrated event IDs to the audit IDs, ACLED discovery IDs, source URLs, gate evidence and uncertainties. `data/acled_additions_scores.csv` records ordinal crowd/spread choices and their basis. For uncounted crowds, a 1/1/2 crowd score is a conservative dozens assignment with a hundreds alternative; it is not a measured range of violent participants. `data/acled_review_followups.json` retains unresolved or already-known families outside the included additions. These follow-ups are not newly excluded event rows. The raw ACLED export is not included.

## Principal target assignments and additional London participation

`data/target_assignments.json` supplies six principal target judgments for Figure 4. Each entry is keyed by `event_id` and gives `group`, `confidence`, `reason` and `sources`. `events.csv` retains the original broad target description. The plot applies the judgments when calculating assigned shares. `results/target_comparison.csv` reports the principal assignment and both documented alternatives, with the assigned and full native-event denominators.

For `EU-190-LONDON`, `equal_split__muslim_majority` and `equal_split__black` are each 0.5; the same split applies to the regional equal-split alternative. Its main assignment remains Black. The additional-participation record supplies the source and distinguishes evidence of participation from crowd proportions.
