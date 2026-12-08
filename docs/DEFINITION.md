# Event definition and coding rules

These rules govern the event classifications and origin assignments in this release. The classifier in `code/classify.py` reads the recorded facts in `data/gate_facts.json`. Event-level evidence and exceptions are in `data/events.csv` and the supporting evidence tables.

## 1. Research population

The catalogue covers riots connected to modern immigration into the country where the riot occurs. Immigrant-origin populations include foreign-born immigrants and their descendants, without a fixed generation limit, where a migration history and an immigrant-origin or diaspora identity remain identifiable at the time of the event.

This includes asylum seekers, refugees, international students, temporary and guest workers, intra-European migrants, colonial-origin populations in the former metropole, and overseas-to-metropolitan migrants. Recently migrated Roma and local diaspora crowds around an origin-country football team can qualify. Historical or territorial minorities in their settlement areas, Soviet-era Russians in Latvia, co-ethnic return migrants such as Aussiedler in Germany, tourists and visiting away supporters fall outside the research population. An event whose violent core consists mainly of visitors is excluded.

## 2. Window and geography

The series begins in 1948 and covers evidence through 30 November 2026. Its geographic scope is Europe excluding Russia and Turkey, including Cyprus, the former GDR, the Yugoslav successor states, Belarus, Ukraine, Moldova and the microstates. Overseas territories and Ceuta are outside the main series.

## 3. Connection to immigration

**Immigrant riot.** Clearly more than half of the violent core consists of immigrants or members of immigrant-origin populations; several origin groups may be combined. Once composition is established, the trigger and target do not determine inclusion. Large-scale crowd assaults on people qualify as violence, including the Cologne New Year's Eve 2015/16 assaults.

**Native riot.** A native crowd qualifies through anti-immigration mobilisation or an immigrant-origin target. Anti-Salafist mobilisation is included where it is directed against Muslim immigrant communities, as in Cologne's HoGeSa riot of 2014. This definition does not include every riot by natives.

**Direct clash.** Native–immigrant clashes and inter-immigrant clashes are separate types. The size thresholds apply to both violent crowds together, regardless of which side began.

At an anti-immigration march, violence by counter-protesters alone qualifies only if the violent counter-crowd is mostly immigrant-origin. Otherwise the anti-immigration side must itself commit crowd violence. Lewisham 1977, Bolton 2010 and the London June 2020 candidates are excluded under the recorded evidence; Birmingham on 5 September 2009 is a borderline native–immigrant clash.

Violence across a border fence before entering the host country is excluded. Riots inside migrant camps, reception centres and detention centres can qualify.

## 4. Crowd composition and origin groups

### 4.1 Immigrant majority of the violent core

Direct evidence is sought first: police and prosecutor statements, court records, arrest or defendant data, official inquiries, reporting and research on the crowd. Residence and population statistics are supporting evidence, not participant counts.

Without direct evidence, composition may be inferred when the riot area is predominantly immigrant-origin and the trigger fits. The population threshold is at least 50% immigrants or children of immigrants among young residents, using the smallest suitable geography and closest year available. Such cases are borderline. A suitable youth share below 50% excludes the event under the inferred-composition rule. Missing youth figures or uncertain neighbourhood boundaries retain a borderline classification with the reason recorded. Milan and Bologna on 17 October 2026 are borderline under this treatment.

The two Brussels New Year events are explicit borderline exceptions: their regional arrest totals and all-age population proxies do not establish the origins of the violent core. Their police-zone weighting, non-EU conditional shares and separate EU-inclusive comparisons are disclosed in the neighbourhood evidence. Their primary assignment is Muslim-majority origin (non-Black), with low confidence, using the disclosed non-EU conditional population proxies. This is a case-specific inference, not a measured EU-inclusive youth majority.

### 4.2 Primary origin of an immigrant riot

The three groups are:

1. **Muslim-majority origin (non-Black).** Countries with more than 50% Muslims in the Pew Research Center 2020 estimates, excluding Black-majority countries. This includes North Africa, Turkey, Iran, the Arab Middle East, Afghanistan, Pakistan, Bangladesh, Albania, Kosovo, Bosnia and Herzegovina, Azerbaijan, the Central Asian states, Indonesia, Malaysia, Maldives and Brunei. Kurdish origin belongs to this group because the countries of Kurdish origin meet this definition.
2. **Black origins**, including Black Muslims, for example Somali, Sudanese, Senegalese and Eritrean origins.
3. **Other immigrant origins.**

These categories describe origin, not personal religious belief. Each riot receives one primary group or remains origin undetermined. The primary group is the largest part of the violent core on the adopted evidence; the main comparison gives no fractional or additional event credit. Undetermined events remain in event totals but are excluded from the numerator and denominator of assigned-origin shares.

**High confidence** uses participant-origin counts or official statements covering the crowd or the relevant arrest, charge or conviction population. A handful of selected defendants or a foreign-national subset does not become high-confidence evidence merely because it comes from a court or police source.

**Medium confidence** uses consistent explicit press, historical or scholarly descriptions of the rioting crowd. Several agreeing accounts, or one account without a contradicting ranking, can support assignment. Documented participant origins pointing to one group, or an unambiguous group-specific celebration, can also support assignment. “Arab” and “North African” map to the Muslim-majority-origin group. An unranked mixed-crowd description does not contradict a stated largest group; a competing ranking does. Contradictory press rankings require high-confidence evidence to resolve the primary assignment.

**Low confidence** marks extrapolation from selected subgroups, partisan or anonymous accounts, trigger-based inference and local population proxies. The origin of a person whose death triggered a riot is insufficient by itself. A few named participants establish presence, not predominance; counting the number of countries mentioned does not establish crowd composition. A description such as “Asian” is left unmapped unless further evidence identifies a project group.

For population-based assignments, the leading group normally needs at least 50% of the relevant immigrant-origin population on the closest available geographic, age and time measure. Unsplit categories count outside that group when calculating a lower bound. If a participant description narrows the relevant population, the denominator follows that description, as with the Asian population in Handsworth. Population-based assignments remain low confidence.

The combined-evidence assignments for Anderlecht 2020, Schaerbeek/Saint-Josse 2021 and Villiers-le-Bel 2007 are low-confidence best estimates rather than demonstrated local youth majorities. Villiers is assigned Muslim-majority origin (non-Black): broader-area first-generation population evidence is given more weight than the selected related defendants and unranked local observations. Black origin remains a serious alternative there and in the January 2021 Belgian event. Utrecht 2020 is a clear event with low-confidence origin assignment; event inclusion and origin confidence are separate judgments.

### 4.3 Additional participation

Other groups receive evidence notes, not additional primary event weights. Police, court and journalistic accounts must concern participants in the coded episode. Residents, peaceful demonstrators, victims and rescuers are not classified as rioters because a source identifies their origin.

A population share alone does not establish participation. Background shares and claims not establishing participation appear as context in `additional_participation.csv`; uncertain source reports and mappings are labelled separately. A very large share of the whole relevant local population can support a weak case-specific inference, but there is no automatic percentage cutoff. Unsupported origin mappings remain unmapped. Missing participant evidence does not establish absence.

## 5. Riot and severity thresholds

### Stage 1: violent crowd

At least 50 people must commit violence against persons, police or property. Both violent sides of a direct clash count. Attendance or arrests cannot be substituted for violent participants.

The data distinguish a source count, a source range and uncounted qualitative evidence. Approximate estimates remain approximate. A range uses only reported endpoints; partial counts from different nights are not added as distinct people without evidence of non-overlap.

A single approximate estimate is stored without invented range endpoints. When its value equals the tested cutoff, the main and lower readings exclude the case because the source does not establish that minimum. The permissive upper reading retains it as borderline, without claiming a measured upper bound. Otherwise the estimate is compared with the cutoff as a point estimate; no statistical error interval is assumed. Thus approximately 60 passes 50, but only the permissive reading passes 60; close to 100 passes 75, but only the permissive reading passes 100. Crowd-score bands summarize approximate magnitude separately: close to 100 has a central hundreds score and a dozens alternative, while Firminy's preceding gathering supplies no violent-crowd upper score.

An uncounted crowd can pass on explicit evidence clearly above 50, such as “hundreds attacked police”, “thousands of rioters”, or simultaneous crowd violence in at least five localities. Unconfirmed wording or an unquantified violent group makes the case borderline where the recorded evidence permits inclusion; evidence showing no group of 50 yields exclusion. For size-cutoff sensitivity calculations only, “hundreds” implies a floor of 200 and “thousands” a floor of 2,000. Without such wording, an uncounted case passes higher cutoffs only under the upper reading.

### Stage 2: at least one severity threshold

1. Violence in at least three distinct localities, defined in Section 6.
2. At least 1,000 people present where violence occurs, including nonviolent attendees. A gathering elsewhere or at another time does not count. People inside an attacked venue do count; this includes the approximately 1,500 attendees at The Hague in February 2024.
3. A death from violence during the riot, whoever caused it, including later death from injuries suffered in the event. A prior trigger death or a subsequent death in custody does not count.
4. At least 25 damaged or burned buildings or vehicles, or documented losses of at least EUR 1 million at 2026 prices. Approximate counts are not rounded up to the threshold. Tents are not buildings; prefabricated containers are. National consumer prices and exchange rates convert monetary figures, with inputs in `monetary_conversions.csv`.
5. At least 50 arrests or detentions tied to the event, including administrative arrests and refusal to disperse. Reports, charges and identity checks do not count as arrests. Overlapping totals are not added. Regional totals used for a one-night regional event, including Brussels New Year, retain a borderline classification.
6. At least three documented violent days. A narrative duration without day-level confirmation is weak evidence and yields borderline inclusion if no other severity threshold is supported strongly.

A severity threshold cannot repair failure of the violent-crowd requirement. The headline death total is separate: it counts deaths inflicted by rioters, including unintentional fatal acts, and excludes trigger deaths, police/security killings and self-immolation. Attribution and event-endpoint alternatives are in the death-evidence files.

## 6. Locality

A locality is a municipality. In a city above approximately 500,000 inhabitants it is the official first-level district: for example a French arrondissement, London borough, German Bezirk, Swedish stadsdelsområde, Dutch stadsdeel or Brussels municipality. The spread score and locality threshold use the same list of places with documented crowd violence. A place mentioned only as part of a wider wave is insufficient. Where a source gives an official locality total without a list, the count is retained with that limitation.

## 7. Event boundaries and dates

Places or nights with the same trigger in one country form one event when no gap between consecutive violent days exceeds seven days. The total span can be longer. Components separated by a longer gap are classified separately; components failing the thresholds remain excluded candidates.

Every included event records violent dates and their precision. A night riot uses its evening date; publication dates are not event dates. When a multi-day event is known only to the month or year, its gap rule cannot be verified and the event is borderline, as with the Lyon suburbs in 1981.

Leicester's August–September 2022 chronology breaks the gap rule; its 17–18 September component does not independently pass a severity threshold and is excluded. Brussels on 5–8 December 2011 is borderline on the 262 arrests recorded for 6 December. The Loosdrecht April and May 2026 components are separately excluded for failing the severity thresholds. Hamburg and Celle's October 2014 Kobani clashes form one wave.

Mannheim's 1992 anti-refugee riot excludes the separate 6 June confrontation with solidarity demonstrators. Its verified dates are 28 May and 2 June; conflicting 26–27 May accounts remain uncertain. A weak narrative inference of three violent days supports borderline inclusion, with the exact duration and endpoint unset. Merseburg on 11–12 August 1979 is one escalating episode, including the reprisal and pursuit, with two adopted deaths.

## 8. Classification and storage

Every reviewed candidate remains in `events.csv` with its classification, main-series status and reason. Clear events pass on documented facts. Borderline events retain an inference, limited source, uncounted crowd, uncertain chronology, range spanning a cutoff, or another specified weakness. A counted Stage 1 value less than 10% above its cutoff makes an event borderline regardless of the Stage 2 evidence. A value less than 10% above a severity cutoff without another strongly supported threshold also makes an event borderline. Excluded events are labelled `out` with their reasons.

The main series includes clear and borderline events. Candidates with recorded facts are classified under the same rules. Some excluded candidates have only an inherited scope or exclusion decision rather than newly measured facts; `fixed_out` and source-status fields identify these. Missing severity evidence is not replaced with the threshold value.

## 9. Sensitivity analyses

`results/robustness.csv` reports clear events only; additions of excluded events by specified rule group; size cutoffs of 25, 40, 45, 50, 60, 75 and 100 under three range readings; alternative attendance, property-damage and death rules; origin-allocation alternatives; and population scenarios. Scope exclusions, duplicates and unresolved historical exclusions are not automatically added back. The codebook defines each variant and its weights.

Origin comparisons cover 1990–2024 in France, Germany, the Netherlands, Sweden and the UK, using immigrant-origin populations including descendants, anchored around 2020. A 2020–24 comparison and an approximate 32-country comparison are supplementary. Combined coding envelopes use alternative membership and score choices; they are not confidence intervals. The primary trend comparison uses eleven-year blocks, with partial coverage at the start and end of the series. Where no Other-origin riot is assigned, ratios relative to Other are undefined and the direct Muslim-majority-to-Black comparison is reported.
