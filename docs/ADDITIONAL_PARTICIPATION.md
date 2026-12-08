# Additional-participation evidence

`data/additional_participation.csv` records reported participation by groups other than the primary assigned group, unmapped participant descriptions, population context and source claims that do not establish participation. Join it to the event catalogue by `event_id`. No entry adds another primary event weight.

| Column | Meaning |
|---|---|
| `event_id`, `group` | Event identifier and the reported or assessed origin group. An unmappable description does not establish a named group. |
| `role` | `additional participant` for a retained participant report, or `context only` for background and claims that do not establish participation. |
| `evidence_basis` | Participant evidence, an unmapped description, a report requiring an uncertain group mapping, an uncorroborated media interpretation, population context, or a claim that does not establish participation. |
| `source_confidence` | Source limitations, including reports checked through saved excerpts and uncorroborated identifications. Separate from primary-origin confidence. |
| `mapping_confidence` | Whether the source words identify the group explicitly, require inference, or cannot be mapped. |
| `assessment`, `reason` | The current evidential assessment and its explanation. |
| `detail` | The reported description or source claim, interpreted together with role and assessment. |
| `share_of_total_population` | Background share between zero and one; not a participant share. |
| `population_year`, `population_denominator`, `population_limitation` | Reference period, population coverage and limitations. |
| `source_urls` | Supporting or assessed source URLs, separated by a vertical bar. |

For directly reported, mapped groups, select `role = additional participant` and `evidence_basis = participant evidence`, excluding `origin not mappable`. Reports with uncertain mappings and uncorroborated identifications remain separately labelled. Context-only rows do not enter participant counts.

A population percentage does not automatically establish participation. A case-specific inference from a very large share of the relevant local population must identify the geography, date, age coverage and limitations, and remain distinct from reported participation. Missing participant evidence does not establish a group's absence.
