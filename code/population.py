"""Rebuild the approximate 32-country population comparison, entirely offline.

Five national estimates are fixed. The remaining countries use observed
birthplace stocks and Swedish, same-year, same-origin-group ratios of
(foreign-born residents + native-born children) to foreign-born residents.
The ``Black`` key denotes the supplied broad origin proxy, not an
ethnic classification. Scenarios are assumptions, not confidence intervals.
"""

import csv
import math
from collections import defaultdict
from pathlib import Path


GROUPS = (
    "Muslim-majority origin (non-Black)",
    "Black",
    "Other immigrant origins",
)
ANCHORED = ("DE", "FR", "NL", "SE", "UK")
COUNTRIES = frozenset(
    "AT BE BG CH CY CZ DE DK EE ES FI FR GR HR HU IE IS IT LI LT LU LV MT "
    "NL NO PL PT RO SE SI SK UK".split()
)
PRIMARY_YEAR = 2021
CALIBRATION_YEARS = (PRIMARY_YEAR, 2023)
LATER_GENERATION_FACTOR = 1 + 971367 / 4438900
OUTPUT_FIELDS = (
    "country", "group", "population", "foreign_born_input", "anchored",
    "reference_period", "method",
)
UNKNOWN_SCENARIOS = {
    "unknown_to_muslim_majority": GROUPS[0],
    "unknown_to_black": GROUPS[1],
    "unknown_to_other": GROUPS[2],
}


def _number(value, label):
    """Never interpret an absent observation as an observed zero."""
    if value is None or isinstance(value, bool) or str(value).strip() == "":
        raise ValueError(f"Missing numeric observation: {label}")
    try:
        number = float(value)
    except (TypeError, ValueError) as error:
        raise ValueError(f"Invalid numeric observation: {label}: {value!r}") from error
    if not math.isfinite(number) or number < 0:
        raise ValueError(f"Expected a finite nonnegative observation: {label}: {value!r}")
    return number


def _text(row, key):
    value = str(row.get(key, "")).strip()
    if not value:
        raise ValueError(f"Missing {key}: {row!r}")
    return value


def _calibrate(rows):
    totals = {
        year: {group: {"foreign_born": [], "descendants": []} for group in GROUPS}
        for year in CALIBRATION_YEARS
    }
    excluded = []
    seen = set()
    for row in rows:
        country = _text(row, "country")
        if country != "SE":
            raise ValueError(f"Calibration country must be SE, got {country}")
        year = int(_text(row, "year"))
        if year not in totals:
            raise ValueError(f"Unexpected calibration year: {year}")
        origin = _text(row, "origin_code")
        if (year, origin) in seen:
            raise ValueError(f"Duplicate calibration origin: {year}, {origin}")
        seen.add((year, origin))
        group = _text(row, "group")
        foreign = _number(row.get("foreign_born"), f"SE {year} {origin} foreign_born")
        children = _number(row.get("descendants"), f"SE {year} {origin} descendants")
        if group == "Unallocated":
            excluded.append({"year": year, "origin_code": origin,
                             "foreign_born": foreign, "descendants": children})
            continue
        if group not in GROUPS:
            raise ValueError(f"Unknown calibration group: {group}")
        # A paired row supplies both components for exactly the same origin.
        totals[year][group]["foreign_born"].append(foreign)
        totals[year][group]["descendants"].append(children)
    for year, groups in totals.items():
        for group, values in groups.items():
            foreign = math.fsum(values["foreign_born"])
            children = math.fsum(values["descendants"])
            if foreign <= 0:
                raise ValueError(f"No positive matched first-generation denominator: {year}, {group}")
            groups[group] = {
                "foreign_born": foreign,
                "descendants": children,
                "factor": (foreign + children) / foreign,
            }
    return totals, excluded


def _prepare_inputs(rows, anchors):
    by_country = defaultdict(list)
    seen = set()
    ignored_anchor_rows = 0
    for original in rows:
        row = dict(original)
        country = _text(row, "country")
        if country not in COUNTRIES:
            raise ValueError(f"Unexpected population country: {country}")
        # Anchors never supply denominators or receive an extrapolated addition.
        if country in anchors:
            ignored_anchor_rows += 1
            continue
        origin = _text(row, "origin_code")
        if (country, origin) in seen:
            raise ValueError(f"Duplicate birthplace origin: {country}, {origin}")
        seen.add((country, origin))
        row["country"], row["origin_code"] = country, origin
        row["population"] = _number(row.get("population"), f"{country} {origin} population")
        row["reference_period"] = _text(row, "reference_period")
        allocation = _text(row, "allocation")
        group = _text(row, "group")
        if allocation == "direct":
            if group not in GROUPS:
                raise ValueError(f"Unmapped direct origin: {country}, {origin}, {group}")
            row["possible"] = (group,)
        elif allocation in ("historical", "unallocated"):
            if group != "Unallocated":
                raise ValueError(f"Non-direct row must be Unallocated: {country}, {origin}")
            possible = tuple(part.strip() for part in _text(row, "possible_groups").split("|"))
            if len(set(possible)) != len(possible) or not set(possible).issubset(GROUPS):
                raise ValueError(f"Invalid compatible groups: {country}, {origin}, {possible}")
            if allocation == "unallocated" and set(possible) != set(GROUPS):
                raise ValueError(f"Generic residual must permit all groups: {country}, {origin}")
            row["possible"] = possible
            if allocation == "historical":
                row["successors"] = set(_text(row, "successor_codes").split(";"))
                if origin in row["successors"]:
                    raise ValueError(f"Historical origin cannot be its own successor: {country}, {origin}")
        else:
            raise ValueError(f"Unknown allocation method: {country}, {origin}, {allocation}")
        row["allocation"], row["group"] = allocation, group
        by_country[country].append(row)
    return by_country, ignored_anchor_rows


def _allocations(by_country):
    allocated = {}
    audit = []
    unknown_totals = {}
    for country, rows in sorted(by_country.items()):
        rows.sort(key=lambda row: row["origin_code"])
        direct = {group: math.fsum(row["population"] for row in rows
                                  if row["allocation"] == "direct" and row["group"] == group)
                  for group in GROUPS}
        if any(row["allocation"] == "unallocated" and row["population"] > 0 for row in rows):
            if any(direct[group] <= 0 for group in GROUPS):
                raise ValueError(f"{country}: positive unallocated stock with a zero direct group; obtain observed origins")
        country_parts = {"primary": {group: [] for group in GROUPS}}
        country_parts.update({name: {group: [] for group in GROUPS} for name in UNKNOWN_SCENARIOS})
        unknown_totals[country] = math.fsum(row["population"] for row in rows
                                          if row["allocation"] != "direct")
        for row in rows:
            kind = row["allocation"]
            if kind == "direct":
                weights = {group: float(group == row["group"]) for group in GROUPS}
                basis = "Observed origin mapped directly to its group"
            else:
                if kind == "historical":
                    observed = [item for item in rows if item["allocation"] == "direct"
                                and item["origin_code"] in row["successors"]]
                    if any(item["group"] not in row["possible"] for item in observed):
                        raise ValueError(f"{country} {row['origin_code']}: successor has incompatible group")
                    amounts = {group: math.fsum(item["population"] for item in observed
                                               if item["group"] == group) for group in GROUPS}
                    basis = "Observed same-host successor-origin population shares by group"
                else:
                    amounts = direct
                    basis = "Observed same-host directly mapped origin population shares by group"
                total = math.fsum(amounts.values())
                if total <= 0:
                    raise ValueError(f"{country} {row['origin_code']}: no positive observations for {kind} allocation")
                weights = {group: amounts[group] / total if group in row["possible"] else 0.0
                           for group in GROUPS}
            for group in GROUPS:
                value = row["population"] * weights[group]
                country_parts["primary"][group].append(value)
                audit.append({
                    "country": country, "origin_code": row["origin_code"],
                    "origin_name": row.get("origin_name", ""),
                    "raw_population": row["population"], "group": group,
                    "allocated_population": value, "weight": weights[group],
                    "allocation": kind, "allocation_basis": basis,
                    "possible_groups": "|".join(row["possible"]),
                    "reference_period": row["reference_period"],
                    "source": row.get("source", ""), "source_url": row.get("source_url", ""),
                    "status_flag": row.get("status_flag", ""),
                })
                for name, target in UNKNOWN_SCENARIOS.items():
                    alternative = value
                    if kind != "direct" and target in row["possible"]:
                        alternative = row["population"] if group == target else 0.0
                    country_parts[name][group].append(alternative)
        allocated[country] = {
            scenario: {group: math.fsum(parts) for group, parts in groups.items()}
            for scenario, groups in country_parts.items()
        }
        raw_total = math.fsum(row["population"] for row in rows)
        for scenario, values in allocated[country].items():
            if not math.isclose(math.fsum(values.values()), raw_total, rel_tol=1e-12, abs_tol=1e-7):
                raise ValueError(f"Allocation does not conserve population: {country}, {scenario}")
    return allocated, audit, unknown_totals


def calculate(input_rows, calibration_rows, anchors):
    """Return country rows, seven scenarios, matched factors and an allocation audit.

    ``anchors`` must contain the five ANCHORED country keys and all three group
    keys. Its numbers are preserved exactly. This function accepts subsets of
    modeled countries for testing; ``rebuild`` requires all 32 countries.
    Calibration dictionary keys are integer years. Scenario country rows have
    the same fields as primary rows. Generic residuals use only directly mapped
    observations for central shares; historical origins use their successors.
    """
    if set(anchors) != set(ANCHORED):
        raise ValueError(f"Expected exactly the five national anchors: {ANCHORED}")
    clean_anchors = {}
    for country in ANCHORED:
        if set(anchors[country]) != set(GROUPS):
            raise ValueError(f"Incomplete anchor groups: {country}")
        clean_anchors[country] = {
            group: _number(anchors[country][group], f"{country} anchor {group}") for group in GROUPS
        }
    calibration, excluded = _calibrate(calibration_rows)
    by_country, ignored = _prepare_inputs(input_rows, clean_anchors)
    allocated, audit, unknown_totals = _allocations(by_country)
    scenario_settings = {
        "primary": (PRIMARY_YEAR, "primary", 1.0),
        "calibration_2023": (2023, "primary", 1.0),
        "foreign_born_only_for_27": (None, "primary", 1.0),
        "later_generation_completion_for_27": (PRIMARY_YEAR, "primary", LATER_GENERATION_FACTOR),
        **{name: (PRIMARY_YEAR, name, 1.0) for name in UNKNOWN_SCENARIOS},
    }
    scenario_rows = {}
    for name, (year, allocation_name, later_factor) in scenario_settings.items():
        rows = []
        for country in sorted(set(by_country) | set(clean_anchors)):
            period = ("National anchor; see population_estimates.csv" if country in clean_anchors
                      else "; ".join(sorted({row["reference_period"] for row in by_country[country]})))
            for group in GROUPS:
                if country in clean_anchors:
                    population, foreign = clean_anchors[country][group], ""
                    method = "Fixed national descendant-inclusive estimate; see population_estimates.csv"
                else:
                    foreign = allocated[country][allocation_name][group]
                    factor = calibration[year][group]["factor"] if year else 1.0
                    population = round(foreign * factor * later_factor, 1)
                    method = ("Observed birthplace stock with documented origin allocation; "
                              + (f"Swedish {year} matched-group first-generation-plus-children / "
                                 f"first-generation factor {factor:.12g}" if year else "no descendant addition"))
                    if later_factor != 1.0:
                        method += f"; Dutch later-generation completion factor {later_factor:.12g}"
                    if allocation_name != "primary":
                        method += f"; unknown stock assigned to {UNKNOWN_SCENARIOS[allocation_name]} where compatible"
                rows.append({"country": country, "group": group, "population": population,
                             "foreign_born_input": foreign,
                             "anchored": "yes" if country in clean_anchors else "no",
                             "reference_period": period, "method": method})
        scenario_rows[name] = rows
    scenarios = {
        name: {group: math.fsum(row["population"] for row in rows if row["group"] == group)
               for group in GROUPS}
        for name, rows in scenario_rows.items()
    }
    return {
        "rows": scenario_rows["primary"], "scenarios": scenarios,
        "scenario_country_rows": scenario_rows, "calibration": calibration,
        "allocation_rows": audit,
        "diagnostics": {
            "modeled_countries": sorted(by_country), "anchored_countries": list(ANCHORED),
            "ignored_anchor_input_rows": ignored, "excluded_calibration_rows": excluded,
            "unknown_foreign_born_by_country": unknown_totals,
            "later_generation_completion_factor": LATER_GENERATION_FACTOR,
        },
    }


def write_csv(path, rows, fieldnames=OUTPUT_FIELDS):
    """Write portable UTF-8 CSV with a stable column order and line endings."""
    with Path(path).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def rebuild(data_dir):
    """Load the three bundled input CSVs and rewrite only the main output CSV."""
    data_dir = Path(data_dir)

    def read(name):
        with (data_dir / name).open(encoding="utf-8-sig", newline="") as handle:
            return list(csv.DictReader(handle))

    national = read("population_estimates.csv")
    anchors = {}
    for row in national:
        country = _text(row, "country")
        if country in anchors:
            raise ValueError(f"Duplicate national estimate: {country}")
        first = _number(row.get("muslim_majority"), f"{country} muslim_majority")
        black = _number(row.get("black"), f"{country} black")
        total = _number(row.get("immigrant_origin_total"), f"{country} immigrant_origin_total")
        # Preserve the precision of the existing published country/group table.
        anchors[country] = dict(zip(GROUPS, (round(first, 1), round(black, 1), round(total - first - black, 1))))
    result = calculate(read("population_foreign_born.csv"), read("population_calibration.csv"), anchors)
    countries = {row["country"] for row in result["rows"]}
    if countries != COUNTRIES or len(result["rows"]) != 96:
        raise ValueError(f"Expected all 32 countries and 96 rows; missing {sorted(COUNTRIES - countries)}")
    write_csv(data_dir / "population_all_europe_approx.csv", result["rows"])
    return result


if __name__ == "__main__":
    rebuild(Path(__file__).resolve().parents[1] / "data")
