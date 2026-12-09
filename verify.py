#!/usr/bin/env python3
"""Check release integrity and core accounting without third-party dependencies.

Run before reproduction, or afterwards with the pinned environment. Checksums
detect changes against this copy's manifest; they do not authenticate its author.
"""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rows(name):
    with (ROOT / 'data' / name).open(encoding='utf-8', newline='') as handle:
        return list(csv.DictReader(handle))


def main():
    manifest = json.loads((ROOT / 'MANIFEST.json').read_text(encoding='utf-8'))
    sums = {}
    for line in (ROOT / 'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        digest, name = line.split('  ', 1)
        require(name not in sums, f'Duplicate checksum: {name}')
        sums[name] = digest
    require(set(sums) == set(manifest['files']) | {'MANIFEST.json'}, 'Checksum inventory differs')
    for name, digest in sums.items():
        path = ROOT / name
        require(path.resolve().is_relative_to(ROOT) and not path.is_symlink(), f'Unsafe path: {name}')
        require(path.is_file(), f'Missing file: {name}')
        require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, f'Checksum mismatch: {name}')
        if name in manifest['files']:
            entry = manifest['files'][name]
            require(entry['sha256'] == digest and entry['bytes'] == path.stat().st_size, f'Manifest mismatch: {name}')

    events = rows('events.csv')
    require(len(events) == 381, 'Candidate count differs')
    require(len({r['event_id'] for r in events}) == len(events), 'Duplicate event identifiers')
    included = [r for r in events if r['main_series'] == 'yes']
    result = json.loads((ROOT / 'results/main_results.json').read_text(encoding='utf-8'))
    require(len(included) == result['main_series_events'] == 155, 'Main-series count differs')
    require(dict(Counter(r['classification'] for r in events)) == result['classification_counts'], 'Classification counts differ')
    require(dict(Counter(r['direction'] for r in included)) == result['events_by_type'], 'Event types differ')
    deaths = sum(int(r['deaths_inflicted_by_rioters'] or 0) for r in included)
    require(deaths == result['deaths_inflicted_by_rioters'] == 18, 'Death totals differ')
    cases = rows('death_cases.csv')
    require(len({r['case_id'] for r in cases}) == len(cases), 'Duplicate death-case identifiers')
    require(sum(r['main_series'] == 'True' and r['included_in_rioter_inflicted_count'] == 'True' for r in cases) == deaths, 'Death-case evidence differs')
    origins = rows('origin_assignments.csv')
    require(len({r['event_id'] for r in origins}) == len(origins), 'Duplicate origin-event identifiers')
    require({r['event_id'] for r in origins} == {r['event_id'] for r in included if r['direction'] == 'immigrant riot'}, 'Origin event coverage differs')
    for row in origins:
        weights = [float(row['main__' + group]) for group in ('muslim_majority', 'black', 'other')]
        require(all(0 <= weight <= 1 for weight in weights) and sum(weights) in (0, 1), f'Origin event counted incorrectly: {row["event_id"]}')
    london = next(r for r in origins if r['event_id'] == 'EU-190-LONDON')
    require(float(london['main__black']) == 1, 'London primary origin differs')
    for prefix in ('equal_split', 'regional_equal_split'):
        require([float(london[prefix + '__' + group]) for group in ('muslim_majority', 'black', 'other')] == [.5, .5, 0], 'London mixed-origin alternative differs')
    target = json.loads((ROOT / 'data/target_assignments.json').read_text())['overrides']
    require(len(target) == 6, 'Principal target judgment count differs')
    native = [r for r in included if r['direction'] == 'native riot']
    require(set(target) <= {r['event_id'] for r in native}, 'Target judgment lacks an included native event')
    counts = Counter(target.get(r['event_id'], {}).get('group', r['target_origin_concept']) for r in native)
    require([counts[k] for k in ('Muslim-associated origin regions', 'Black origin regions', 'Other identified region', 'Mixed or unknown', 'not applicable')] == [17, 5, 4, 13, 4], 'Target assignment totals differ')
    figure = json.loads((ROOT / 'figures/numeric_validation.json').read_text())['figures']
    require(figure['fig4_origins_targets']['native_denominator'] == 26 and figure['fig4_origins_targets']['immigrant_denominator'] == 64, 'Figure 4 denominators differ')
    require(figure['fig5_population_comparison']['assigned_episodes'] == 33, 'Figure 5 denominator differs')
    components = rows('population_components.csv')
    require(len(components) == len({r['component_id'] for r in components}) == 107, 'Population components differ')
    print(f'Verified {len(sums)} file checksums; 381 candidates, 155 included events, 18 deaths; origin weights, target assignments, figure denominators and population component identifiers passed.')


if __name__ == '__main__':
    main()
