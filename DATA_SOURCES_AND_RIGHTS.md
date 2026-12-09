# Third-party inputs and their terms

## Demographic evidence

The following inventory identifies the inputs recorded in `data/neighbourhood_evidence.json` and `data/neighbourhood_calculations.csv`. The released files contain selected numerical inputs, calculations and source references, not complete source workbooks or reports. Publisher-specific terms were checked on 7 December 2026. Seven publishers expressly permit the statistical reuse with attribution; no report-specific open licence was verified for the two historical Malmö profiles, as explained below.

All group mappings, selected age/geography aggregations, weighting, derived shares and bounds are this project's calculations. Source institutions do not endorse the classification or analysis. Reference years identify the population measured, not retrieval dates. Known update dates and exact source requests are preserved in the evidence records.

| Publisher | Exact inputs | Reference |
|---|---|---|
| INSEE | Census IMG1B V1: immigrants by sex, age and country of birth; 2008, 2009, 2012, 2016 and 2018; geography and source hashes in the evidence JSON | [RP2008 archive](https://www.insee.fr/fr/statistiques/fichier/2119920/TD_IMG1B_V1_2008.zip); exact URLs for other years are recorded per event |
| CBS Statistics Netherlands | StatLine 83220NED, neighbourhood population and migration background, 2015 | [Dataset and metadata](https://opendata.cbs.nl/ODataApi/odata/83220NED) |
| ONS / Nomis | 1981 Census Small Area Statistics NM_66_1; 1991 Local Base Statistics NM_35_1; 2001 KS006 ethnic groups NM_1606_1 | [Nomis data catalogue](https://www.nomisweb.co.uk/); exact cell and geography requests are preserved in the evidence JSON |
| Statistics Denmark | FOLK1C, 2008 first quarter; KRBEF3, 2008, as an age crosscheck | [FOLK1C](https://www.statbank.dk/FOLK1C), [KRBEF3](https://www.statbank.dk/KRBEF3); request bodies are included |
| City of Copenhagen | KKBEF2, 2008, Nørrebro and Copenhagen by age and origin category | [KKBEF2 selection](https://kk.statistikbank.dk/statbank5a/SelectVarVal/Define.asp?MainTable=KKBEF2) |
| City of Malmö | Områdesfakta 2008: Herrgården in Delområden, PDF page 98 / printed page 190; Rosengård in Stadsdelar, PDF page 13 / printed page 20 | [Delområden report](https://mmostatfiler.malmo.se/delomraden/delomraden_2008.pdf); [Stadsdelar report](https://mmostatfiler.malmo.se/stadsdelar/stadsdelar_2008.pdf) |
| IBSA / BISA | Population by nationality at birth, table 1.3.2.4, 1 January 2026 | [Source workbook](https://ibsa.brussels/sites/default/files/documents/1.3_population_nationalites_20260826.xlsx) |
| Statbel | Population by origin, municipality and reference year; origin incorporates the individual and his parents | [Population origin](https://statbel.fgov.be/en/themes/population/structure-population/origin); event-year cells and source hash are recorded |

Secondary historical sources used for Southall are separately identified in its evidence record. Death records contain project-written factual summaries and source links; no complete news article is redistributed. The source register identifies the relevant news, court, official and historical sources for each event.

### Attribution and applicable terms for these extracts

| Publisher | Attribution and terms |
|---|---|
| INSEE | **Source : Insee**, IMG1B V1, census years as listed above. [Current legal notice](https://www.insee.fr/fr/information/2008466), updated 13 April 2026: [Licence Ouverte / Open Licence 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence), unless otherwise stated. |
| CBS | Source: CBS / Statistics Netherlands, Kerncijfers wijken en buurten 2015, 83220NED. [Copyright terms](https://www.cbs.nl/en-gb/about-us/website/copyright): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Selection, aggregation and origin mappings are project modifications. |
| ONS / Nomis | **Source: Office for National Statistics**, distributed through Nomis, census tables and years as listed above. [Nomis terms](https://www.nomisweb.co.uk/home/copyright.asp): [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). No maps or restricted microdata are included. |
| Statistics Denmark | **Own calculations based on data from Statistics Denmark**, FOLK1C and KRBEF3, 2008. [Source-reference terms](https://www.dst.dk/en/presse/kildeangivelse): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Source/table links and request bodies identify the selections. |
| Copenhagen | **Københavns Kommune - kk.statistikbank.dk**, KKBEF2, 2008. [Municipal StatBank terms](https://kk.statistikbank.dk/statbank5a/SelectTable/Omrade0.asp?PLanguage=0), under “Åbne data og kildeangivelse”, permit reuse including commercial use with this credit. No Creative Commons licence is inferred from the shared StatBank software. |
| Malmö | Source: Malmö stad, *Områdesfakta 2008*; underlying population statistics: Statistics Sweden (SCB). Both reports and exact page references appear above. No report-specific open licence was verified; see the scope note below. |
| IBSA / BISA | Source: IBSA/BISA and SPF Economie — Statistics Belgium / Statbel (National Register), table 1.3.2.4, 1 January 2026. [IBSA legal notice](https://ibsa.brussels/mentions-legales) permits statistical reuse with IBSA and the other cited sources credited, subject to its stated conditions. This is not a blanket Creative Commons licence for the workbook. |
| Statbel | **Source: Statbel**, aggregate origin statistics, municipalities and reference years recorded per event. [Statbel terms](https://statbel.fgov.be/en/cc-40): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Selections, mappings, calculations and English translations of source category labels are by this project. |

**Malmö scope note.** EU-109 releases ten selected origin-category rows across Herrgården and Rosengård, associated population/background and age counts, and project calculations. No complete report, area profile, page image or map is included. The [historical-statistics page](https://malmo.se/Fakta-och-statistik/Historisk-statistik.html) supplies the reports; the [current open-data portal](https://opendata.malmo.se/en/data?tags=statistik) permits reuse of its own datasets, but that does not establish a licence for these historical PDFs. The selected statistical facts and calculations are retained with attribution. The project licence does not cover the original reports.

The event data in `data/events.csv`, `data/gate_facts.json`, `data/origin_assignments.csv` and `data/sources.csv` were coded for this project. They contain URLs, short paraphrases and short quotations from public sources, not the sources themselves. The population table `data/population_estimates.csv` is derived by this project from the official statistics listed below; it contains derived totals, not the original tables.

The licence terms below are given as found on the publishers' sites; check them before any reuse of the original files.

## Population statistics

| Publisher | What was used | Terms | How to obtain |
|---|---|---|---|
| Eurostat (European Commission) | Resident population on 1 January (`demo_pjan`); residence permits (`migr_resvalid`); population by citizenship (`migr_pop1ctz`); population by country of birth (`migr_pop3ctb`, 1 January 2020) | Free reuse with acknowledgement (Commission reuse policy, CC BY 4.0; Eurostat copyright notice, https://ec.europa.eu/eurostat/help/copyright-notice, checked 5 December 2026). Source: Eurostat. The figures released here are modified (combined with national data, summed and scaled); as the notice requires for modified data: Eurostat has no responsibility for the data or analyses presented here, which are the work of the author. | https://ec.europa.eu/eurostat/databrowser/ (dataset codes as listed) |
| INSEE (France) | Immigrants and descendants of immigrants, 2023; three-generation estimates, 2020 | Licence Ouverte / Open Licence (Etalab 2.0) | https://www.insee.fr/fr/statistiques/8242329, /6468640, /6478089; DT2023-05 working paper |
| Destatis (Germany) | Statistischer Bericht Migrationshintergrund, Endergebnisse 2023 (spreadsheet) | The spreadsheet is a Destatis publication. Its own imprint permits copying and distribution, including in part, with the source named ("Vervielfältigung und Verbreitung, auch auszugsweise, mit Quellenangabe gestattet"; Destatis general terms for publications, https://www.destatis.de/DE/Service/Impressum/_inhalt.html, checked 5 December 2026). Source: Statistisches Bundesamt (Destatis), Statistischer Bericht Migrationshintergrund, Endergebnisse 2023; only derived totals are released. | https://www.destatis.de (Bevölkerung, Migration und Integration, Publikationen) |
| CBS Statistics Netherlands | Table 37325 (population by migration background), 2021 and 2022; Integratie en samenleven 2022 | CC BY 4.0 | https://opendata.cbs.nl/ODataApi/OData/37325 |
| Statistics Sweden (SCB) | Population by Swedish and foreign background (BE0101Q, FolkmForUrspCKMv2), 2021–2023 | CC0 (SCB open data API terms: "We use the licence CC0 for this data") | https://api.scb.se/OV0104/v1/doris/sv/ssd/BE/BE0101/BE0101Q/FolkmForUrspCKMv2 |
| Office for National Statistics (England and Wales) | Census 2021, tables TS021 (ethnic group) and TS022 (detailed ethnic group) | Open Government Licence v3.0 | https://api.beta.ons.gov.uk/v1/datasets/TS021 and TS022 |
| National Records of Scotland | Scotland's Census 2022, ethnic group | Open Government Licence v3.0 | https://www.scotlandscensus.gov.uk |
| NISRA (Northern Ireland) | Census 2021, minority ethnic groups | Open Government Licence v3.0 | https://datavis.nisra.gov.uk |
| OECD | Benchmark tables on immigrants and their children | OECD terms of use (CC BY 4.0 for most data since 2024) | https://stat.link/yjr4zi |
| United Nations, DESA Population Division | International Migrant Stock 2024 (POP/DB/MIG/Stock/Rev.2024), mid-2020 stocks by destination and origin: used to calibrate small origin groups and to supply birthplace inputs for nine countries in the supplementary 32-country comparison; source observations are in `data/population_foreign_born.csv` and calculations in `docs/POPULATION_32_COUNTRIES.md` | The workbook itself states: "Copyright © 2024 by United Nations, made available under a Creative Commons license CC BY 3.0 IGO" (sheet Table 1, header row 6). This dataset-specific licence permits reuse and redistribution of derived figures with attribution. The general un.org Terms of Use (https://www.un.org/en/about-us/terms-of-use, checked 5 December 2026) limit site content to personal, non-commercial use "subject to more specific restrictions" or permissions for specific material; the CC BY 3.0 IGO statement on the dataset is the more specific term. Required citation: United Nations, Department of Economic and Social Affairs, Population Division (2024). International Migrant Stock 2024. POP/DB/MIG/Stock/Rev.2024. The UN disclaims accuracy and the designations used imply no UN position on the legal status of any country or area. Selected source observations and derived totals are released; the workbook is not included in `data/`. | https://www.un.org/development/desa/pd/content/international-migrant-stock |
| Pew Research Center | Religious Composition by Country, 2010–2070 (2020 estimates), used only to classify countries of origin as Muslim-majority (above 50%) | Pew Research Center Terms of Use (effective 25 May 2018, checked 5 December 2026, https://www.pewresearch.org/about/terms-and-conditions/): content may be copied, cited, modified and used for derivatives provided copyright notices are kept, Pew is credited and no Pew endorsement is implied; republishing the content "in its entirety or in principal part" needs Pew's written permission. This release uses only a yes/no classification of origin countries derived from the 2020 figures and does not redistribute Pew's table. Citation: "Religious Composition by Country, 2010-2070." Pew Research Center, Washington, D.C. (2020 estimates first published 9 June 2025; 2030–2070 projections added 18 November 2026). Disclaimer, as Pew asks for analyses of its data: Pew Research Center bears no responsibility for the analyses or interpretations of the data presented here. | https://www.pewresearch.org/religion/feature/religious-composition-by-country-2010-2020/ (the page title reads 2010–2070 since the projections were added; the URL keeps the older slug) |

Further secondary sources cited for individual population assumptions (for example the Federal Agency for Civic Education in Germany and the Swedish Living History Forum) are listed in the `sources` column of `data/population_estimates.csv`; their texts are not included.

## Event sources

Press articles, court and police documents, parliamentary records, academic publications and web pages are cited by URL in `data/sources.csv`, with a short paraphrase of what each supports. Their texts are not included, because most are protected by copyright. Some URLs may have moved; searching the publisher's archive for the title and date usually finds them.

## Datasets used only as completeness checks (not included)

| Dataset | Use | How to obtain |
|---|---|---|
| RTV dataset (Right-Wing Terrorism and Violence in Western Europe), Center for Research on Extremism (C-REX), University of Oslo | Leads for native riots from 1990 | On request from C-REX under its own terms; the data are not redistributable and are not included |
| ARVIG chronicle of anti-refugee incidents in Germany (Benček and Strasheim) | Leads for recent German incidents | From the authors' publication and repository, under the terms stated there |
| Wikipedia riot lists and categories in several languages | Leads only | https://www.wikipedia.org (CC BY-SA 4.0); no Wikipedia text is included beyond short paraphrases in `data/sources.csv` |

## Price indices and exchange rates (used for data/monetary_conversions.csv)

ONS consumer price index D7BT (Open Government Licence v3.0); INSEE consumer price index series 001759970, 011814630 and 011814639 (Licence Ouverte / Etalab 2.0); SCB consumer price index (CC0); Eurostat HICP, datasets prc_hicp_aind and prc_hicp_minr (Commission reuse policy, CC BY 4.0; source: Eurostat; the index values are used to compute conversion factors, and Eurostat has no responsibility for these calculations); ECB euro foreign exchange reference rates (ECB Data Portal; reuse permitted with the source cited). The series identifier, URL and averaging period for each row are in `data/monetary_conversions.csv` (`price_series`, `exchange_series`, `averaging`); the series were retrieved on 5 December 2026.

## This release

The data, documents, tables and figures created for this project are licensed under CC BY 4.0 (`LICENSE-DATA`) and the code under the MIT licence (`LICENSE-CODE`). These licences cover only the material created for this project, not the third-party sources above.

## ACLED cross-check, 9 December 2026

ACLED historical records supplied candidate leads and identifiers for the event cross-check. This revision contains the author’s episode-level classifications, brief evidence summaries and source links; it does not contain the downloaded ACLED record export or complete news articles. Contemporary reporting and official documents were checked for the inclusion decisions. See `docs/ACLED_ADDITIONS.md` and `data/acled_additions_evidence.json`. No new claim about redistribution rights for the underlying ACLED export is made here.
