# Population calculations and death evidence

These files document the population inputs and death attribution used in the event catalogue.

## Population evidence

`data/neighbourhood_evidence.json` contains sixteen event records: eleven place-based assignments, four French cases whose origin remains undetermined, and the Villiers-le-Bel assessment. Each record links the current assignment and explanation to saved population inputs, source references, geography, age, definition, mapping assumptions and available query parameters. Population threshold comparisons are labelled historical; they do not override the current explanation.

`data/neighbourhood_calculations.csv` gives 87 arithmetic comparisons. Each row has an event and calculation identifier, source year, geography, age, population definition, numerator, denominator, formula and resulting share. These are population calculations, not measured participant shares or additional event weights. The JSON preserves the source categories, mapping assumptions, bounds and geographical alternatives that do not fit in a single ratio.

For French census rows, exported category counts were saved to one decimal and immigrant totals to whole persons. `share` divides those saved inputs; `stored_share` preserves the calculation using unrounded source inputs. Small differences reflect rounding. Elsewhere, stored shares can be rounded to three or four decimal places. Bounds are alternative mappings, not statistical confidence intervals.

Important distinctions remain explicit:

- Southall uses secondary historical context; no verified contemporary ward denominator is supplied. Harehills uses named ethnic categories from the 2001 census.
- Handsworth distinguishes 1981 birthplace from 1991 ethnicity, and the combined Handsworth–Soho area from individual-ward alternatives. Its Asian-population denominator does not represent every immigrant-origin resident.
- The Hague includes European origins in the migration-background denominator. Its Black-origin calculations use stated mapping fractions and unresolved categories; they do not establish additional Black participation.
- Copenhagen distinguishes measured city population from the approximation for Nørrebro. The 15–24 age comparison and unresolved country categories remain available alongside the adopted 10–19 comparison.
- Malmö distinguishes the Herrgården lower bound from Rosengård context and retains unlisted origins rather than inventing their composition.
- French tables count first-generation immigrants, not French-born descendants. The 25–54 comparison is a proxy for parents' origins. Published cities or larger areas are not identical to the riot estates.
- Belgian non-EU shares exclude European origins and unknown birth nationality. Separately exported EU-inclusive calculations retain both in the denominator. Current best-estimate judgments do not claim a suitable youth-population majority was established. Event-year Statbel context, which incorporates parents' origins but has broader origin categories, remains separate from the 2026 nationality-at-birth table.
- For Brussels New Year, the numerator is a sum of police-zone population shares multiplied by arrest weights; it is not a number of people of a particular origin. The denominator is the sum of those weights. Arrests identify the location weights, not the origins of arrested people. The conditional non-EU shares are 56.2905% for 2024/25 and 56.7922% for 2023/24.
- Villiers uses broader Val de France first-generation population as one input to a low-confidence comparative judgment. It is not a measured crowd distribution.

Some source tables abbreviate the group names. In those source-shaped objects, `M` denotes Muslim-majority origin (non-Black), `B` Black origin and `O` Other immigrant origins; the Belgian calculation uses `a`, `b`, and `c` in the same order. The calculation table uses the full group names. These categories describe origin, not personal religious belief.

The separate `composition_support` section of `neighbourhood_evidence.json` supplies the Amiens-Nord youth-parent calculation and Husby population figures used for event inclusion. It gives the recorded inputs, geographic and age coverage, formulas and public source URLs. The Amiens census measure and the Husby event-year lower bound are distinct from origin-group shares.

## Death evidence

`data/death_evidence.json` contains 211 analysed event records, including all 155 main-series events and additional analysed excluded candidates. Candidates without a separate death assessment are not assigned an artificial zero record. Each record identifies main-series membership, documented count, attribution alternatives, event endpoint, source URLs and the limits of the search.

`data/death_cases.csv` separates included victims, excluded trigger or police deaths, and associated accidents. Included main-series records sum to the adopted 18 deaths. Excluded records may describe several people; their row count is not a fatality total. A missing excluded count is left blank. Case IDs replace name fields. Source URLs are preserved and may contain names. A case without its own citation is marked as relying only on event-level sources.

The definition includes unintentional fatal acts by rioters and later deaths from riot injuries, while excluding prior triggers, police/security killings and self-immolation. A zero main count means no death was attributed under that definition; it is not proof that no associated death occurred.

France 2005 has an adopted count of three and an endpoint of 21 November. The alternative count of two uses the shorter endpoint and excludes the late Trappes arson from the event scope; it does not dispute that the victim died. Lozells retains two deaths, including the accidental shooting by a companion on 24 October. Merseburg's zero-versus-two alternative concerns attribution of the drownings to the pursuers. West Midlands 2011, Algeria celebrations in France 2019, and France 2023 retain their explicit zero-main alternatives and explanations.

`data/sources.csv` contains `demographic calculation` and `death evidence` roles linking these records to their sources. The numerical estimates and short evidence summaries are exported; complete news articles, copyrighted reports are not included.
