# ACLED cross-check: additions of 9 December 2026

Ten events were added under the existing inclusion rules: three clear and seven borderline. ACLED records supplied candidate leads; the episode classifications use the linked reporting and official sources. The downloaded ACLED record export is not included.

| Event | Decision | Evidence for severity |
|---|---|---|
| Diavata camp clashes, April 2019 (`ACLED-GR-2019-01`) | clear | Separately documented violence on 4, 5 and 6 April. |
| Val-de-Reuil Kurdish–African clashes and linked reprisals, September 2021 (`ACLED-FR-2021-02`) | clear | Fighting on 5 and 6 September; linked forced entry and assault at the town hall on 11 September. Largest gap five days. |
| Belgian Turkish–Kurdish wave, March 2024 (`ACLED-BE-2024-03`) | clear | Linked violence in Heusden-Zolder, Houthalen-Helchteren and Ixelles: three distinct municipalities. |
| Copenhagen Eritrean clashes, September 2022 (`ACLED-DK-2022-04`) | borderline | 166 detentions confirmed by a police-source account; six serious cases overlap with that total. |
| Copenhagen Eritrean festival clashes, September 2023 (`ACLED-DK-2023-05`) | borderline | Next-day Ritzau reporting gives 67 arrests, superseding ACLED early count of 55. |
| Husby Eritrean clashes, September 2022 (`ACLED-SE-2022-06`) | borderline | SVT police-based report gives 105 detained/removed; criminal arrests are an overlapping subset. |
| Paris Kurdish protest clashes, December 2022 (`ACLED-FR-2022-07`) | borderline | Several thousand assembled at the demonstration where clashes occurred on 24 December. |
| London Unite the Kingdom march violence, September 2025 (`ACLED-UK-2025-08`) | borderline | Over 100,000 attended the march within which the clashes occurred. |
| Moria–Mytilene Afghan protest clashes, February 2020 (`ACLED-GR-2020-09`) | borderline | Approximately 2,000 at the confronted protest on 3 February, rather than total camp population. |
| Malakasa Afghan–Syrian fatal clash, September 2018 (`ACLED-GR-2018-10`) | borderline | One Syrian man killed during the crowd clash, documented in reporting based on video and judicial material. |

## Results

The main series increases from 145 to 155 events. The 2016–2026 count increases from 54 to 64; 2005–2015 remains at 40. The recent count is 60% higher, or 61% higher per observed year after adjusting for the end date of 30 November 2026. Rioter-inflicted deaths increase from 17 to 18, with the most recent in 2018.

## Coding notes

- Stable IDs link the new event rows, gate facts, sources, score evidence, origins and deaths. The discovery IDs remain in `data/acled_additions_evidence.json`.
- Belgium has a verified qualifying core on 24–25 March in three municipalities. Its final endpoint remains blank pending reconciliation of later Cheratte/Ghent components; the score uses the verified core.
- Paris has violence documented in both the 10th and 11th arrondissements, giving spread score two. The three prior shooting deaths remain excluded.
- Copenhagen 2022 is an immigrant riot because opposition-crowd violence is established while reciprocal attendee violence is not. The inter-immigrant alternative is retained; Denmark is outside the primary origin panel.
- Crowd scores use violent participants. Attendance above 100,000 in London does not produce a tens-of-thousands violent-crowd score. Uncounted groups use conservative ordinal scores with the alternatives and rationale in `data/acled_additions_scores.csv`.
- One Malakasa death is added, bringing the attributed total to 18. Two ACLED records describe that same episode and are counted once.
- Four immigrant-riot origin rows are added: Diavata undetermined, Copenhagen 2022 Black, and Paris/Moria Muslim-majority origin (non-Black). New medium-confidence assignments are unassigned in the existing medium/strict sensitivity variants. The fixed selected-case list is unchanged.
- The five-country primary comparison becomes 29/3/1 assigned events, or 87.9% Muslim-majority origin, versus 28/3/1 and 87.5% before. If Paris remains unassigned, the old assigned counts remain and the undetermined count rises to ten. The 32-country supplement is rebuilt too: 44/7/1, with eleven undetermined cases.
- Further candidate follow-ups, including Pournara and Belgian World Cup incidents, are recorded in `data/acled_review_followups.json` with their unresolved questions.

ACLED’s recent coverage does not measure historical completeness. Clear-only and other classification alternatives remain in `results/robustness.csv`. Sources, uncertain dates, violent-crowd evidence and score alternatives are recorded in `data/acled_additions_evidence.json` and `data/acled_additions_scores.csv`.
