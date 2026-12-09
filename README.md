# Immigration-related riots in Europe, 1948–2026

Data, sources and code for a catalogue of riots connected to immigration in Europe, excluding Russia and Turkey, from 1948 to 30 November 2026. The main series contains 155 events (76 clear and 79 borderline); 226 further candidates are retained with exclusion reasons.

Related article: [Immigration-Related Riots in Europe](https://laurenzguenther.substack.com/p/immigration-related-riots-in-europe).

Update, 9 December 2026: added ten events identified through an ACLED cross-check and updated the results and figures. [Release notes](CHANGELOG.md).

## Corrections and contributions

This dataset is a starting point for building a better record together. If you spot a mistake, know of a missing event or have a suggestion for improvement, please contact me at [laurenz.guenther@tse-fr.eu](mailto:laurenz.guenther@tse-fr.eu), ideally with the relevant sources. I would be happy to review and incorporate corrections and additions.

## AI assistance

This dataset was created with extensive AI assistance. I used Claude Code and Codex to find sources, classify events, document the evidence and check the results. Without AI, this data collection effort would not have been possible for me.

## Start here

Open `data/events.csv` for the event catalogue and `data/sources.csv` for its source links. [Methods](docs/METHODS.md) explains the construction and comparisons; [Event definition](docs/DEFINITION.md) gives the inclusion and coding rules; [Codebook](docs/CODEBOOK.md) defines the fields. Six figures are supplied in PNG and SVG, with [captions](docs/FIGURES.md).

## Data and supporting evidence

| Files in `data/` | Purpose |
|---|---|
| `events.csv`, `sources.csv` | Event classifications, measurements and source references. |
| `acled_additions_evidence.json`, `acled_additions_scores.csv`, `acled_review_followups.json` | Evidence and scoring for the ten additions; unresolved or already-known follow-ups retained separately. |
| `gate_facts.json` | Recorded facts used by the event classifier. |
| `origin_assignments.csv`, `additional_participation.csv`, `target_assignments.json` | Primary origin weights, principal target judgments, alternative allocations and evidence about other participants. |
| `population_estimates.csv`, `population_components.csv`, `population_all_europe_approx.csv`, `population_foreign_born.csv`, `population_calibration.csv` | Population denominators, source observations and generation calculations. |
| `neighbourhood_evidence.json`, `neighbourhood_calculations.csv` | Local demographic inputs, calculations and origin-assignment evidence. |
| `death_evidence.json`, `death_cases.csv` | Death attribution, event boundaries and the cases underlying the fatality total. |
| `monetary_conversions.csv` | Source amounts, price indices and exchange rates used for the property-damage threshold. |

The [evidence guide](docs/EVIDENCE.md) explains the population and death records. These supporting files make the coding inspectable even where a calculation reads an already-computed total. `results/` contains the numerical summaries and sensitivity analyses.

## Reproduce

Run `python3 verify.py` to check file integrity and core accounting. Install the pinned dependencies with `python3 -m pip install -r requirements.txt`, then run `python3 reproduce.py`. Reproduction runs offline and writes the result tables, six figures in PNG and SVG, and the derived 32-country population table. [Reproduction details](docs/VERIFICATION.md) describe the tested environment.

## Citation and reuse

Use `CITATION.cff` to cite the dataset. Project-created data and documentation use CC BY 4.0; code uses the MIT licence. Third-party sources retain their own terms, listed in [Sources and rights](DATA_SOURCES_AND_RIGHTS.md).
