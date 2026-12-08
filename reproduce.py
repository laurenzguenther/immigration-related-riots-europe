#!/usr/bin/env python3
"""Reproduce the supplied tables and figures from the released data files.

Usage: python3 reproduce.py
Reads data/, writes results/ and figures/. Offline and deterministic. Requires numpy and matplotlib
(versions in requirements.txt).
"""
from pathlib import Path
import csv, itertools, json, os, sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'code'))
from classify import classify_all, load_ledger, ADDBACK_GROUPS  # noqa: E402
from population import rebuild as rebuild_population

DATA, RES, FIG = ROOT / 'data', ROOT / 'results', ROOT / 'figures'
DIRECTIONS = ('immigrant riot', 'native riot', 'native–immigrant clash', 'inter-immigrant clash')
GROUPS = ('Muslim-majority origin (non-Black)', 'Black', 'Other immigrant origins')
GKEY = {'Muslim-majority origin (non-Black)': 'muslim_majority', 'Black': 'black', 'Other immigrant origins': 'other'}
LABEL = {'Muslim-majority origin (non-Black)': 'Muslim-majority (non-Black)', 'Black': 'Black', 'Other immigrant origins': 'Other'}
HOSTS = {'DE', 'FR', 'NL', 'SE', 'UK'}
CUTOFFS = [25, 40, 45, 50, 60, 75, 100]


def read_csv(name):
    with (DATA / name).open(encoding='utf-8') as f:
        return list(csv.DictReader(f))


def write_csv(name, rows):
    with (RES / name).open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def fmt(x):
    return round(x, 6) if isinstance(x, float) else x


# ---------------------------------------------------------------- data
def load_events():
    rows = read_csv('events.csv')
    for r in rows:
        r['year'] = int(r['year'])
        for f in ('spread', 'crowd'):
            if r[f + '_main']:
                r[f] = {k: int(r[f'{f}_{k}']) for k in ('main', 'lower', 'upper')}
        r['deaths_by_rioters'] = int(r['deaths_inflicted_by_rioters'] or 0)
    return rows


def window(rows, a, b):
    return [r for r in rows if a <= r['year'] <= b]


def comparison(rows, field=None, kind='main'):
    def val(rs):
        return len(rs) if field is None else sum(r[field][kind] for r in rs)
    recent = val(window(rows, 2020, 2024))
    old = [(a, a + 4, val(window(rows, a, a + 4))) for a in range(1948, 2016)]
    peak = max(v for _, _, v in old)
    return {'recent_2020_2024': recent, 'previous_peak': peak, 'previous_peak_windows': [f'{a}-{b}' for a, b, v in old if v == peak],
            'ratio': recent / peak if peak else None, 'latest_complete_2021_2025': val(window(rows, 2021, 2025))}


# equal 11-year blocks counted back from 2026; 2026 runs to 30 November (334 of 365 days).
def block_bounds():
    out, b = [], 2026
    while b >= 1948:
        a = b - 10
        s = max(a, 1948)
        out.append({'block': f'{s}-{b}', 'start': a, 'end': b, 'covered_from': s, 'years_covered': (b - s + 1) - (1 - 334 / 365 if b == 2026 else 0)})
        b = a - 1
    return out


def blocks11(rows):
    out = []
    for b in block_bounds():
        rs = window(rows, b['covered_from'], b['end'])
        x = dict(b)
        for d in ('all',) + DIRECTIONS:
            sub = rs if d == 'all' else [r for r in rs if r['direction'] == d]
            y = b['years_covered']
            x[d] = {'events': len(sub), 'per_year': len(sub) / y, 'spread': sum(r['spread']['main'] for r in sub), 'crowd': sum(r['crowd']['main'] for r in sub),
                    'spread_per_year': sum(r['spread']['main'] for r in sub) / y, 'crowd_per_year': sum(r['crowd']['main'] for r in sub) / y}
        out.append(x)
    return out


def block_summary(rows):
    bl = blocks11(rows)
    res = {}
    for name, key in (('frequency', 'per_year'), ('spread', 'spread_per_year'), ('crowd', 'crowd_per_year')):
        best = max(bl[1:], key=lambda z: z['all'][key])
        res[name] = {'latest_block': bl[0]['block'], 'latest_per_year': bl[0]['all'][key], 'previous_block': bl[1]['block'], 'previous_per_year': bl[1]['all'][key],
                     'ratio_latest_to_previous': bl[0]['all'][key] / bl[1]['all'][key] if bl[1]['all'][key] else None,
                     'highest_earlier_block': best['block'], 'ratio_latest_to_highest_earlier': bl[0]['all'][key] / best['all'][key] if best['all'][key] else None,
                     'two_latest_above_all_earlier': min(bl[0]['all'][key], bl[1]['all'][key]) > max(z['all'][key] for z in bl[2:])}
    return bl, res


def block_envelope(rows, field):
    """Combined coding envelope on the main 11-year comparison: 2016-26 against 2005-15 per year; borderline events
    optional, every recorded score alternative allowed. Lower ratio: drop every borderline event of 2016-26, keep every 2005-15 event
    at its highest score; upper ratio: the reverse. Not a confidence interval."""
    def score(r, end):
        if end == 'lower' and r['classification'] == 'borderline':
            return 0
        return 1 if field is None else r[field][end]
    b = block_bounds()
    def tot(blk, end):
        return sum(score(r, end) for r in window(rows, blk['covered_from'], blk['end']))
    lo0, hi0, lo1, hi1 = tot(b[0], 'lower'), tot(b[0], 'upper'), tot(b[1], 'lower'), tot(b[1], 'upper')
    y0, y1 = b[0]['years_covered'], b[1]['years_covered']
    return {'latest_range': [lo0, hi0], 'previous_range': [lo1, hi1], 'ratio_lower': (lo0 / y0) / (hi1 / y1), 'ratio_upper': (hi0 / y0) / (lo1 / y1)}


def envelope(rows, field):
    """Combined coding envelope on the five-year comparison (robustness only): borderline events optional, every recorded score alternative allowed."""
    def score(r, end):
        if end == 'lower' and r['classification'] == 'borderline':
            return 0
        return 1 if field is None else r[field][end]
    def tot(rs, end):
        return sum(score(r, end) for r in rs)
    recent = window(rows, 2020, 2024)
    prev = [window(rows, a, a + 4) for a in range(1948, 2016)]
    lo, hi = tot(recent, 'lower'), tot(recent, 'upper')
    plo, phi = max(tot(p, 'lower') for p in prev), max(tot(p, 'upper') for p in prev)
    return {'ratio_lower': lo / phi, 'ratio_upper': hi / plo}


def population():
    rows = read_csv('population_estimates.csv')
    num = lambda r, k: float(r[k])
    total = sum(num(r, 'immigrant_origin_total') for r in rows)
    mm, bl = sum(num(r, 'muslim_majority') for r in rows), sum(num(r, 'black') for r in rows)
    def variant(col):
        first = sum(num(r, col) for r in rows)
        return {GROUPS[0]: first, GROUPS[1]: bl, GROUPS[2]: total - first - bl}
    variants = {'main': variant('muslim_majority'), 'regional_definition': variant('muslim_majority_regional_definition'),
                'bosnia_excluded': variant('muslim_majority_bosnia_excluded'), 'without_nl_indonesia': variant('muslim_majority_without_nl_indonesia')}
    corners = []
    sums = {k: [sum(num(r, f'{k}_lower') for r in rows), sum(num(r, f'{k}_upper') for r in rows)] for k in ('immigrant_origin_total', 'muslim_majority', 'black')}
    for t, a, b in itertools.product(sums['immigrant_origin_total'], sums['muslim_majority'], sums['black']):
        corners.append({GROUPS[0]: a, GROUPS[1]: b, GROUPS[2]: t - a - b})
    residents = sum(num(r, 'resident_population') for r in rows)
    return variants, corners, residents


def load_weights():
    out = {}
    for r in read_csv('origin_assignments.csv'):
        for k in r:
            if '__' in k:
                v, g = k.split('__')
                out.setdefault(v, {}).setdefault(r['event_id'], {})[next(x for x in GROUPS if GKEY[x] == g)] = float(r[k])
    return out


# ---------------------------------------------------------------- headline row
def headline(events, weights, popn, residents):
    f, s, c = comparison(events), comparison(events, 'spread'), comparison(events, 'crowd')
    row = {'events': len(events), 'complete_years': sum(r['year'] < 2026 for r in events)}
    bl, bs = block_summary(events)
    row.update({'events 2016-26': bl[0]['all']['events'], 'per year 2016-26': bl[0]['all']['per_year'], 'events 2005-15': bl[1]['all']['events'],
                'per year 2005-15': bl[1]['all']['per_year'], 'highest block before 2016': bs['frequency']['highest_earlier_block'],
                'block ratio 2016-26 / 2005-15': bs['frequency']['ratio_latest_to_previous'], 'block ratio 2016-26 / highest earlier': bs['frequency']['ratio_latest_to_highest_earlier'],
                'two latest blocks above all earlier': bs['frequency']['two_latest_above_all_earlier'],
                'spread block ratio 2016-26 / 2005-15': bs['spread']['ratio_latest_to_previous'], 'crowd block ratio 2016-26 / 2005-15': bs['crowd']['ratio_latest_to_previous']})
    for d in DIRECTIONS:
        row[d + ' 2016-26'] = bl[0][d]['events']
        row[d + ' 2005-15'] = bl[1][d]['events']
    for d in DIRECTIONS:
        dc = comparison([r for r in events if r['direction'] == d])
        row[d] = sum(r['direction'] == d for r in events)
        row[d + ' 2020-24'] = dc['recent_2020_2024']
        row[d + ' prior peak'] = dc['previous_peak']
    row.update({'2020-24': f['recent_2020_2024'], 'prior peak': f['previous_peak'], 'prior peak windows': ' '.join(f['previous_peak_windows']),
                'ratio': f['ratio'], '2021-25': f['latest_complete_2021_2025'], 'spread 2020-24': s['recent_2020_2024'], 'spread prior peak': s['previous_peak'],
                'spread ratio': s['ratio'], 'crowd 2020-24': c['recent_2020_2024'], 'crowd prior peak': c['previous_peak'], 'crowd ratio': c['ratio'],
                'deaths by rioters': sum(r['deaths_by_rioters'] for r in events)})
    # Origin comparison (origin-undetermined riots have zero weight: they enter neither numerator nor denominator).
    # main window 1990-2024 in the five countries; 2020-24 kept as robustness columns.
    for g in GROUPS:
        row[f'{LABEL[g]} population share'] = popn[g] / sum(popn.values())
        row[f'{LABEL[g]} share of all residents'] = popn[g] / residents
    for (a, b), suffix in (((1990, 2024), ''), ((2020, 2024), ' 2020-24')):
        matched = [r for r in events if r['direction'] == DIRECTIONS[0] and r['country'] in HOSTS and a <= r['year'] <= b]
        credits = {g: sum(weights.get(r['event_id'], {}).get(g, 0) for r in matched) for g in GROUPS}
        total = sum(credits.values())
        tag = '1990-2024' if not suffix else '2020-24'
        row[f'five-country episodes {tag}'] = len(matched)
        row[f'five-country origin-undetermined episodes {tag}'] = sum(1 for r in matched if not sum(weights.get(r['event_id'], {}).values()))
        for g in GROUPS:
            row[f'{LABEL[g]} episode share{suffix}'] = credits[g] / total if total else None
        for g in GROUPS[:2]:
            row[f'{LABEL[g]} rate vs Other{suffix}'] = (credits[g] / popn[g]) / (credits[GROUPS[2]] / popn[GROUPS[2]]) if credits[GROUPS[2]] else None
        row[f'{LABEL[GROUPS[0]]} rate vs Black{suffix}'] = (credits[GROUPS[0]] / popn[GROUPS[0]]) / (credits[GROUPS[1]] / popn[GROUPS[1]]) if credits[GROUPS[1]] else None
    return row


def main():
    RES.mkdir(exist_ok=True)
    FIG.mkdir(exist_ok=True)
    population_model = rebuild_population(DATA)
    allrows = load_events()
    ledger = load_ledger()
    check = classify_all(ledger)
    for r in allrows:  # the released classification must be what the rule engine gives
        assert check[r['event_id']]['classification'] == r['classification'], r['event_id']
    events = sorted([r for r in allrows if r['main_series'] == 'yes'], key=lambda r: (r['year'], r['event_id']))
    pool = {r['event_id']: r for r in allrows if r.get('spread')}
    addback = [r for r in allrows if r['addback_eligible'] == 'yes']
    weights = load_weights()
    popvar, corners, residents = population()

    # Main results.
    main_res = {'main_series_events': len(events), 'classification_counts': {k: sum(r['classification'] == k for r in allrows) for k in ('clear', 'borderline', 'out')},
                'events_by_type': {d: sum(r['direction'] == d for r in events) for d in DIRECTIONS},
                'blocks_11': blocks11(events), 'blocks_11_summary': block_summary(events)[1],
                'five_year_windows_robustness_only': {'frequency': comparison(events), 'spread': comparison(events, 'spread'), 'crowd': comparison(events, 'crowd')},
                'by_type': {d: comparison([r for r in events if r['direction'] == d]) for d in DIRECTIONS},
                'deaths_inflicted_by_rioters': sum(r['deaths_by_rioters'] for r in events),
                'combined_coding_envelope_blocks_11': {k: block_envelope(events, f) for k, f in (('frequency', None), ('spread', 'spread'), ('crowd', 'crowd'))},
                'combined_coding_envelope_five_year_robustness_only': {k: envelope(events, f) for k, f in (('frequency', None), ('spread', 'spread'), ('crowd', 'crowd'))}}
    # Origin comparison: main = five countries, 1990-2024; robustness = five countries 2020-24 and all
    # Europe 1990-2024 with the approximate population of data/population_all_europe_approx.csv.
    w = weights['main']
    popn = popvar['main']
    def origin_comp(rows_, popn_, corners_):
        credits = {g: sum(w.get(r['event_id'], {}).get(g, 0) for r in rows_) for g in GROUPS}
        comp_ = []
        for g in GROUPS:
            ratios = [(credits[g] / p[g]) / (credits[GROUPS[2]] / p[GROUPS[2]]) for p in corners_] if credits[GROUPS[2]] else []
            pshares = [p[g] / sum(p.values()) for p in corners_] or [popn_[g] / sum(popn_.values())]
            comp_.append({'group': g, 'assigned_riots': int(credits[g]), 'share_of_assigned_riots': credits[g] / sum(credits.values()) if sum(credits.values()) else None,
                          'immigrant_origin_population': round(popn_[g]), 'population_share': popn_[g] / sum(popn_.values()),
                          'population_share_lower': min(pshares), 'population_share_upper': max(pshares),
                          'rate_vs_other': (credits[g] / popn_[g]) / (credits[GROUPS[2]] / popn_[GROUPS[2]]) if credits[GROUPS[2]] else None,
                          'rate_vs_other_population_lower': min(ratios) if ratios else None, 'rate_vs_other_population_upper': max(ratios) if ratios else None})
        direct = [(credits[GROUPS[0]] / p[GROUPS[0]]) / (credits[GROUPS[1]] / p[GROUPS[1]]) for p in corners_] if credits[GROUPS[1]] else []
        info = {'immigrant_riots': len(rows_), 'origin_undetermined': sum(1 for r in rows_ if not sum(w.get(r['event_id'], {}).values())), 'groups': comp_,
                'muslim_majority_rate_vs_black': {'main': (credits[GROUPS[0]] / popn_[GROUPS[0]]) / (credits[GROUPS[1]] / popn_[GROUPS[1]]) if credits[GROUPS[1]] else None,
                                                  'population_lower': min(direct) if direct else None, 'population_upper': max(direct) if direct else None}}
        return comp_, info
    imm = [r for r in events if r['direction'] == DIRECTIONS[0]]
    matched = [r for r in imm if r['country'] in HOSTS and 1990 <= r['year'] <= 2024]
    comp, main_res['origin_comparison_1990_2024'] = origin_comp(matched, popn, corners)
    comp2024, main_res['origin_comparison_2020_24'] = origin_comp([r for r in matched if r['year'] >= 2020], popn, corners)
    allpop, hosts32 = {}, set()
    for r in read_csv('population_all_europe_approx.csv'):
        allpop[r['group']] = allpop.get(r['group'], 0.0) + float(r['population'])
        hosts32.add(r['country'])
    # the population covers 32 countries (EU27, EFTA4, UK), not all of Europe; the numerator is restricted to them.
    in32 = [r for r in imm if 1990 <= r['year'] <= 2024 and r['country'] in hosts32]
    compall, main_res['origin_comparison_32_countries_1990_2024'] = origin_comp(in32, allpop, list(population_model['scenarios'].values()))
    main_res['origin_comparison_32_countries_1990_2024']['note'] = ('Approximate population for 32 host countries (EU27, EFTA4, UK): five national ancestry anchors; 27 countries from '
                                                                    'birthplace stocks around 2020, scaled with matched Swedish 2021 immigrant-and-child ratios. Population ranges span the seven stated scenarios, not confidence intervals. Riots by immigrants outside these 32 countries in 1990-2024: '
                                                                    + str(sum(1 for r in imm if 1990 <= r['year'] <= 2024 and r['country'] not in hosts32)))
    scenario_rows = []
    for name, scenario_population in population_model['scenarios'].items():
        comparison_rows, info = origin_comp(in32, scenario_population, [])
        for row in comparison_rows:
            scenario_rows.append({'scenario': name, 'group': row['group'],
                                  'immigrant_origin_population': row['immigrant_origin_population'],
                                  'population_share': row['population_share'],
                                  'assigned_riots': row['assigned_riots'],
                                  'share_of_assigned_riots': row['share_of_assigned_riots'],
                                  'rate_vs_other': row['rate_vs_other'],
                                  'muslim_majority_rate_vs_black': info['muslim_majority_rate_vs_black']['main']})
    write_csv('population_32_country_scenarios.csv', [{k: fmt(v) for k,v in row.items()} for row in scenario_rows])
    # bounds on the five-country shares when the origin-undetermined riots may take any group.
    und = main_res['origin_comparison_1990_2024']['origin_undetermined']
    main_res['origin_comparison_1990_2024']['missing_origin_bounds'] = {
        g: {'share_of_all_riots_lower': sum(w.get(r['event_id'], {}).get(g, 0) for r in matched) / len(matched),
            'share_of_all_riots_upper': (sum(w.get(r['event_id'], {}).get(g, 0) for r in matched) + und) / len(matched)} for g in GROUPS}
    full = {g: sum(w.get(r['event_id'], {}).get(g, 0) for r in imm) for g in GROUPS}
    main_res['assigned_immigrant_riots_all_years'] = full
    (RES / 'main_results.json').write_text(json.dumps(main_res, ensure_ascii=False, indent=2, default=fmt) + '\n')
    write_csv('origin_comparison_1990_2024.csv', [{k: fmt(v) for k, v in r.items()} for r in comp])
    write_csv('origin_comparison_32_countries_1990_2024.csv', [{k: fmt(v) for k, v in r.items()} for r in compall])
    write_csv('origin_comparison_2020_24.csv', [{k: fmt(v) for k, v in r.items()} for r in comp2024])

    # Annual counts and five-year windows.
    annual = [{'year': y, 'direction': d, 'events': len(es), 'spread': sum(r['spread']['main'] for r in es), 'crowd': sum(r['crowd']['main'] for r in es)}
              for y in range(1948, 2027) for d in DIRECTIONS for es in [[r for r in events if r['year'] == y and r['direction'] == d]]]
    write_csv('annual_counts.csv', annual)
    rolling = []
    for end in range(1952, 2026):
        es = window(events, end - 4, end)
        for d in ('all',) + DIRECTIONS:
            sub = es if d == 'all' else [r for r in es if r['direction'] == d]
            rolling.append({'start': end - 4, 'end': end, 'direction': d, 'events': len(sub),
                            **{f'{f}_{k}': sum(r[f][k] for r in sub) for f in ('spread', 'crowd') for k in ('main', 'lower', 'upper')}})
    write_csv('rolling_five_years.csv', rolling)
    write_csv('blocks_11_years.csv', [{'block': b['block'], 'covered_from': b['covered_from'], 'end': b['end'], 'years_covered': round(b['years_covered'], 4), 'direction': d,
                                       'events': b[d]['events'], 'events_per_year': round(b[d]['per_year'], 4), 'spread': b[d]['spread'], 'spread_per_year': round(b[d]['spread_per_year'], 4),
                                       'crowd': b[d]['crowd'], 'crowd_per_year': round(b[d]['crowd_per_year'], 4)} for b in main_res['blocks_11'] for d in ('all',) + DIRECTIONS])

    # Robustness.
    rows = []
    def add(family, variant, evs, note='', wts=None, popkey='main'):
        r = {'family': family, 'variant': variant}
        r.update(headline(evs, wts or w, popvar[popkey], residents))
        r['changed_events'] = note
        rows.append({k: fmt(v) for k, v in r.items()})
    add('main', 'main series', events)
    clear = [r for r in events if r['classification'] == 'clear']
    add('(a) borderline removed', 'clear events only', clear, 'removed: ' + ', '.join(r['event_id'] for r in events if r['classification'] != 'clear'))
    for g in ADDBACK_GROUPS:
        extra = [r for r in addback if {x.strip() for x in r['out_rule_groups'].split(';') if x.strip()} <= {g}]
        add('(b) out events added back', g, sorted(events + extra, key=lambda r: (r['year'], r['event_id'])), 'added: ' + ', '.join(r['event_id'] for r in extra))
    add('(b) out events added back', 'all rule groups', events + addback, 'added: ' + ', '.join(r['event_id'] for r in addback))
    base = {r['event_id'] for r in events}
    def by_params(family, variant, params):
        res = classify_all(ledger, params)
        ids = {e for e, c in res.items() if c['main_series']}
        assert not ids - set(pool), (variant, ids - set(pool))
        evs = sorted((pool[e] for e in ids), key=lambda r: (r['year'], r['event_id']))
        add(family, variant, evs, 'added: ' + ', '.join(sorted(ids - base)) + ' | removed: ' + ', '.join(sorted(base - ids)))
    for mode, label in [('main', 'straddling ranges kept as borderline'), ('lower', 'lower estimate must reach C'), ('upper', 'upper/permissive reading')]:
        for c in CUTOFFS:
            by_params('(c) size cutoff', f'C={c}, {label}', {'stage1_cutoff': c, 'arrest_cutoff': c, 'stage1_mode': mode})
    by_params('(d) crowd gate', 'violent-only 1,000 gate', {'crowd_mode': 'violent'})
    by_params('(d) destruction gate', 'objects only, no money criterion', {'destruction_eur': None})
    for n in (15, 50, 100):
        by_params('(d) destruction gate', f'{n} objects or EUR 1 million', {'destruction_objects': n})
    for e in (500_000, 2_000_000):
        by_params('(d) destruction gate', f'25 objects or EUR {e/1e6:g} million', {'destruction_eur': e})
    by_params('(d) death gate', 'deaths caused by rioters only', {'death_mode': 'rioters'})
    by_params('(d) all three gates', 'all three alternative readings', {'crowd_mode': 'violent', 'destruction_eur': None, 'death_mode': 'rioters'})
    variants = [('Muslim-majority origin (non-Black), one origin per riot (main)', 'main', 'main'),
                ('equal split across identified groups', 'equal_split', 'main'),
                ('North African, Middle Eastern, Afghan and Pakistani origins, one origin per riot', 'regional_single_origin', 'regional_definition'),
                ('North African, Middle Eastern, Afghan and Pakistani origins, equal split', 'regional_equal_split', 'regional_definition'),
                ('Bosnia and Herzegovina excluded from the Muslim-majority group', 'main', 'bosnia_excluded'),
                ('Netherlands Indonesia-origin population moved to Other', 'main', 'without_nl_indonesia'),
                ('alternative case-level origin allocations', 'alternative_origin_allocation', 'main'),
                ('alternative allocations with uncertain plurality unassigned', 'alternative_origin_allocation_plurality_restricted', 'main'),
                ('low-confidence assignments set to origin undetermined', 'low_confidence_undetermined', 'main'),
                ('selected-case stress test: 23 origin assignments set to undetermined', 'selected_cases_undetermined', 'main'),
                ('low-confidence assignments and the selected 23 cases set to undetermined', 'low_and_selected_cases_undetermined', 'main'),
                ('medium-confidence (press-description) assignments set to origin undetermined', 'medium_undetermined', 'main'),
                ('strict rule: only counts, court records or official statements (medium and low undetermined)', 'strict_counts_only', 'main')]
    for label, v, popkey in variants:
        for scope, evs in [('main series', events), ('clear events only', clear)]:
            add('(e) origin groups and assignment', f'{label}; {scope}', evs, '', weights[v], popkey)
    write_csv('robustness.csv', rows)
    figures(events, rolling, annual, main_res, comp, len(matched) - main_res['origin_comparison_1990_2024']['origin_undetermined'])
    trend = [r['ratio'] for r in rows if not r['family'].startswith('(e)')]
    e = main_res['combined_coding_envelope_blocks_11']
    mr = 'Muslim-majority (non-Black) rate vs Other'
    rng = [r[mr] for r in rows if r['variant'].startswith(('Muslim-majority origin (non-Black), one origin per riot (main); main', 'low-confidence assignments set to origin undetermined; main'))]
    f = main_res['five_year_windows_robustness_only']['frequency']
    bs = main_res['blocks_11_summary']['frequency']
    print(f"Main series: {len(events)} events. 11-year blocks (events per year): " + '; '.join(f"{b['covered_from']}-{b['end']} {b['all']['events']} ({b['all']['per_year']:.2f})" for b in main_res['blocks_11']) + '.')
    print(f"2016-26 against 2005-15: {bs['ratio_latest_to_previous']:.2f}; block ratio across robustness variants {min(r['block ratio 2016-26 / 2005-15'] for r in rows if not r['family'].startswith('(e)')):.2f}-{max(r['block ratio 2016-26 / 2005-15'] for r in rows if not r['family'].startswith('(e)')):.2f}.")
    print(f"Robustness only: 2020-24 {f['recent_2020_2024']} against the highest earlier five-year window {f['previous_peak']} ({', '.join(f['previous_peak_windows'])}); ratio {f['ratio']:.2f}.")
    print(f"Robustness only: spread ratio {main_res['five_year_windows_robustness_only']['spread']['ratio']:.2f}; crowd ratio {main_res['five_year_windows_robustness_only']['crowd']['ratio']:.2f}; five-year frequency ratios {min(trend):.2f}-{max(trend):.2f}; five-year combined envelope {main_res['combined_coding_envelope_five_year_robustness_only']['frequency']['ratio_lower']:.2f}-{main_res['combined_coding_envelope_five_year_robustness_only']['frequency']['ratio_upper']:.2f}.")
    print(f"Combined coding envelope on the 11-year blocks (robustness file): frequency {e['frequency']['ratio_lower']:.2f}-{e['frequency']['ratio_upper']:.2f}, spread {e['spread']['ratio_lower']:.2f}-{e['spread']['ratio_upper']:.2f}, crowd {e['crowd']['ratio_lower']:.2f}-{e['crowd']['ratio_upper']:.2f}.")
    nd = lambda x: 'not defined (no assigned Other riot)' if x is None else f'{x:.2f}'
    d = main_res['origin_comparison_1990_2024']['muslim_majority_rate_vs_black']
    print(f"Muslim-majority rate vs Other, five countries 1990-2024: {nd(rng[0])} as assigned, {nd(rng[1])} with the low-confidence assignments undetermined. Muslim-majority rate vs Black: {nd(d['main'])}.")
    print(f'Wrote {len(list(RES.iterdir()))} tables to results/ and {len(list(FIG.glob("*.png")))} figures to figures/.')


# ---------------------------------------------------------------- figures
def figures(events, rolling, annual, main_res, comp, n_assigned):
    os.environ.setdefault('MPLCONFIGDIR', str(Path('/tmp') / 'europe-riots-mpl'))
    import numpy as np
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap
    from matplotlib.ticker import MaxNLocator
    # the published post's colours for the four event types in every figure.
    colors = dict(zip(DIRECTIONS, ['#2E6E8E', '#C44E4E', '#7B4FA0', '#C99A3C']))
    ocolors = ['#2E6E8E', '#7B4FA0', '#C99A3C']
    names = {'UK': 'United Kingdom', 'FR': 'France', 'DE': 'Germany', 'BE': 'Belgium', 'NL': 'Netherlands', 'SE': 'Sweden', 'IT': 'Italy', 'ES': 'Spain', 'GR': 'Greece',
             'NO': 'Norway', 'AT': 'Austria', 'IE': 'Ireland', 'CY': 'Cyprus', 'MT': 'Malta', 'BG': 'Bulgaria', 'BA': 'Bosnia and Herzegovina', 'RO': 'Romania', 'RS': 'Serbia',
             'SK': 'Slovakia', 'UA': 'Ukraine', 'CH': 'Switzerland', 'DK': 'Denmark', 'PL': 'Poland', 'LT': 'Lithuania', 'PT': 'Portugal', 'HU': 'Hungary', 'CZ': 'Czechia', 'FI': 'Finland', 'LU': 'Luxembourg', 'SI': 'Slovenia', 'HR': 'Croatia', 'MK': 'North Macedonia', 'EE': 'Estonia', 'LV': 'Latvia', 'XK': 'Kosovo', 'AL': 'Albania'}
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12, 'axes.labelsize': 12, 'xtick.labelsize': 11, 'ytick.labelsize': 11, 'legend.fontsize': 10.5,
                         'axes.spines.top': False, 'axes.spines.right': False, 'svg.hashsalt': 'europe-riots-v6-7', 'savefig.dpi': 300})
    def save(fig, name):
        fig.savefig(FIG / f'{name}.png', bbox_inches='tight', dpi=300, metadata={'Software': 'europe-riots v6.9'})
        fig.savefig(FIG / f'{name}.svg', bbox_inches='tight', dpi=300, metadata={'Creator': 'europe-riots v6.9', 'Date': '2026-11-30'})
        plt.close(fig)
    def grid(ax, axis='y'):
        ax.grid(axis=axis, alpha=.17)
        ax.set_axisbelow(True)
    # Figure 1: smoothed annual frequency. Annual counts by type, smoothed with a
    # Gaussian kernel (sigma 1.6 years, weights renormalised inside the data range); 1948-2025, partial 2026 omitted.
    years = np.arange(1948, 2026)
    def smooth(v, sigma=1.6):
        idx = np.arange(len(v))
        return np.array([float((v * np.exp(-.5 * ((idx - i) / sigma) ** 2)).sum() / np.exp(-.5 * ((idx - i) / sigma) ** 2).sum()) for i in idx])
    published = {DIRECTIONS[0]: ('#2E6E8E', 'Riots by immigrants', 2.6), DIRECTIONS[1]: ('#C44E4E', 'Riots by natives', 2.6),
                 DIRECTIONS[2]: ('#7B4FA0', 'Clashes: natives vs immigrants', 2.0), DIRECTIONS[3]: ('#C99A3C', 'Clashes: immigrants vs immigrants', 2.0)}
    with plt.rc_context({'font.size': 11, 'axes.labelsize': 11, 'xtick.labelsize': 10, 'ytick.labelsize': 10, 'legend.fontsize': 9.2}):
        fig, ax = plt.subplots(figsize=(9.4, 5.6))
        for d in DIRECTIONS:
            vals = np.array([sum(1 for r in events if r['direction'] == d and r['year'] == y) for y in years], dtype=float)
            color, label, lw = published[d]
            ax.plot(years, smooth(vals), color=color, lw=lw, label=label, zorder=3)
        ax.set_xlim(1948, 2025)
        ax.set_ylim(bottom=0)
        ax.grid(axis='y', color='#777777', alpha=.13, lw=.7)
        ax.set_ylabel('Qualifying events per year (smoothed)')
        ax.set_xlabel('Year')
        ax.legend(frameon=False, loc='upper left')
        save(fig, 'fig1_frequency')
    # Figure 2: geography.
    # Figure 2: events by country and eleven-year block.
    periods = [(x['covered_from'], x['end']) for x in sorted(block_bounds(), key=lambda x: x['covered_from'])]
    n = len(periods)
    countries = sorted({r['country'] for r in events}, key=lambda c: (-sum(r['country'] == c for r in events), names.get(c, c)))
    m = np.array([[sum(r['country'] == c and a <= r['year'] <= b for r in events) for a, b in periods] for c in countries])
    fig, (top, ax) = plt.subplots(2, 1, figsize=(9.6, 8.8), gridspec_kw={'height_ratios': [1, len(countries)], 'hspace': .13}, sharex=True)
    top.imshow(np.ones((1, n)), cmap=ListedColormap(['#E7E9EC']), aspect='auto')
    top.set_yticks([0], ['Europe total'])
    top.tick_params(axis='x', bottom=False, labelbottom=False)
    for j, v in enumerate(m.sum(axis=0)):
        top.text(j, 0, str(v), ha='center', va='center', weight='bold')
    cmap = plt.colormaps['Blues'].copy()
    cmap.set_under('white')
    im = ax.imshow(m, cmap=cmap, vmin=.5, vmax=max(1, m.max()), aspect='auto')
    for i in range(len(countries)):
        for j in range(n):
            if m[i, j]:
                ax.text(j, i, str(m[i, j]), ha='center', va='center', color='white' if m[i, j] > m.max() * .55 else '#27323C', fontsize=10.5)
    ax.set_yticks(range(len(countries)), [names.get(c, c) for c in countries])
    ax.set_xticks(range(n), [f'{a}\n–{b}' if b != 2026 else f'{a}\n–Nov 2026' for a, b in periods])
    ax.set_xlabel('11-year block (1948–49 and 2016–Nov 2026 are partial)')
    ax.set_ylabel('Host country')
    for a in (top, ax):
        for sp in a.spines.values():
            sp.set_visible(False)
    fig.colorbar(im, ax=[top, ax], shrink=.65, pad=.025, label='Events')
    save(fig, 'fig2_geography')
    # Figure 3: spread and crowd scores.
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.2))
    for ax, field in zip(axs, ('spread', 'crowd')):
        prev = tuple(int(x) for x in main_res['five_year_windows_robustness_only'][field]['previous_peak_windows'][0].split('-'))
        sel = sorted([r for r in rolling if r['direction'] == 'all' and (r['start'], r['end']) in [prev, (2020, 2024), (2021, 2025)]], key=lambda r: r['end'])
        vals = [r[f'{field}_main'] for r in sel]
        lo = [v - r[f'{field}_lower'] for v, r in zip(vals, sel)]
        hi = [r[f'{field}_upper'] - v for v, r in zip(vals, sel)]
        ax.barh(range(3), vals, color=['#AAB7C0', colors[DIRECTIONS[0]], '#8E9EAA'], height=.56, xerr=[lo, hi], error_kw={'capsize': 4, 'lw': 1.4, 'ecolor': '#26323D'})
        ax.set_yticks(range(3), [f"{r['start']}–{r['end']}" for r in sel])
        ax.invert_yaxis()
        ax.set_xlabel(f'Five-year sum of {field} points')
        ax.set_xlim(0, max(v + x for v, x in zip(vals, hi)) * 1.19)
        for i, (v, x) in enumerate(zip(vals, hi)):
            ax.text(v + x + 1, i, str(v), va='center', fontsize=12)
        grid(ax, 'x')
    fig.tight_layout(w_pad=2)
    save(fig, 'fig3_severity_scores')
    # Figure 4: origins and targets.
    labels = ['Muslim-majority origin\n(non-Black)', 'Black', 'Other immigrant origins']
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.0))
    vals = [main_res['assigned_immigrant_riots_all_years'][g] for g in GROUPS]
    axs[0].barh(range(3), vals, color=ocolors, height=.6)
    axs[0].set_yticks(range(3), labels)
    axs[0].invert_yaxis()
    axs[0].set_xlabel('Immigrant-riot episodes by assigned origin group\n1948–30 November 2026; origin undetermined excluded')
    axs[0].set_xlim(0, max(vals) * 1.19)
    for i, v in enumerate(vals):
        axs[0].text(v + .35, i, f'{v:g}', va='center')
    concepts = ['Muslim-associated origin regions', 'Black origin regions', 'Other identified region']
    vals = [sum(r['direction'] == DIRECTIONS[1] and r['target_origin_concept'] == c for r in events) for c in concepts]
    axs[1].barh(range(3), vals, color=ocolors, height=.6)
    axs[1].set_yticks(range(3), ['Muslim-associated', 'Black', 'Other identified'])
    axs[1].invert_yaxis()
    axs[1].set_xlabel('Native riots by identified target group\n1948–30 November 2026\nMixed, unknown and inapplicable\ntarget groups excluded', fontsize=11)
    axs[1].set_xlim(0, max(vals) * 1.19)
    for i, v in enumerate(vals):
        axs[1].text(v + .15, i, str(v), va='center')
    fig.tight_layout(w_pad=2.6)
    save(fig, 'fig4_origins_targets')
    # Figure 5: population comparison.
    shares = [r['share_of_assigned_riots'] * 100 for r in comp]
    ps = [r['population_share'] * 100 for r in comp]
    lo = [(r['population_share'] - r['population_share_lower']) * 100 for r in comp]
    hi = [(r['population_share_upper'] - r['population_share']) * 100 for r in comp]
    fig, ax = plt.subplots(figsize=(10, 5.4))
    y = np.arange(3)
    ax.barh(y - .18, shares, .32, label=f'Share of immigrant-riot episodes with an assigned origin, 1990–2024 ({n_assigned} episodes)', color=colors[DIRECTIONS[0]])
    ax.barh(y + .18, ps, .32, label='Share of the immigrant-origin population (immigrants and their descendants), around 2020', color='#AAB7C0', xerr=[lo, hi], error_kw={'capsize': 4, 'lw': 1.3, 'ecolor': '#26323D'})
    for i, (a, b, x) in enumerate(zip(shares, ps, hi)):
        ax.text(a + .8, i - .18, f'{a:.1f}%', va='center', fontsize=10.5)
        ax.text(b + x + .8, i + .18, f'{b:.1f}%', va='center', fontsize=10.5)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel('Share (%) in France, Germany, the Netherlands, Sweden and the UK\nPopulation: immigrant-origin population (immigrants and descendants), around 2020\nRiots: 1990–2024; origin-undetermined episodes excluded')
    ax.legend(loc='upper center', bbox_to_anchor=(.5, -.30), ncol=1, frameon=False)
    grid(ax, 'x')
    save(fig, 'fig5_population_comparison')
    # Figure 6: triggers.
    triggers = [('PoliceIncident', 'Police contact'), ('CrimeByImmigrantMinority', 'Crime by immigrant'), ('RumouredCrime', 'Crime rumour'), ('AsylumShelterSiting', 'Asylum accommodation'),
                ('MigrantCampConditions', 'Migrant-camp conditions'), ('FootballCelebration', 'Sports event'), ('OrganisedMarchNoSingleIncident', 'Organised march or gathering'),
                ('ReligiousOffence', 'Religious offence'), ('Other', 'Other trigger')]
    fig, ax = plt.subplots(figsize=(10, 6.2))
    y = np.arange(len(triggers))
    width = .17
    allv = []
    for i, d in enumerate(DIRECTIONS):
        sub = [r for r in events if r['direction'] == d]
        vals = [sum(r['immediate_trigger'] == k for r in sub) / len(sub) * 100 for k, _ in triggers]
        allv += vals
        ax.barh(y + (i - 1.5) * width, vals, height=width * .92, color=colors[d], label=f'{d.capitalize()} (n={len(sub)})')
    ax.set_yticks(y, [lab for _, lab in triggers])
    ax.invert_yaxis()
    ax.set_xlabel('Share of each event type (%)')
    ax.set_xlim(0, max(allv) * 1.1)
    grid(ax, 'x')
    ax.legend(loc='upper center', bbox_to_anchor=(.5, -.13), ncol=2, frameon=False)
    save(fig, 'fig6_triggers')


if __name__ == '__main__':
    main()
