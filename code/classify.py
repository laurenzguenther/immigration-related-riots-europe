#!/usr/bin/env python3
"""Rule engine: apply the definition (docs/DEFINITION.md) to the coded gate facts.

Every candidate receives `clear`, `borderline` or `out`. The engine is
parameterised so that the robustness analysis can re-run the same rules with
alternative cutoffs and alternative readings of the size, destruction and death
gates. The only input is data/gate_facts.json.
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / 'data/gate_facts.json'

MAIN = {
    'stage1_cutoff': 50,        # 50 or more violent participants
    'arrest_cutoff': 50,        # 50 or more arrests or detentions
    'stage1_mode': 'main',      # main: lower >= C passes, range straddling C is borderline
    'crowd_mode': 'whole',      # whole crowd present where the violence happens
    'crowd_cutoff': 1000,
    'destruction_objects': 25,  # 25 burned or damaged buildings or vehicles
    'destruction_eur': 1_000_000,  # or EUR 1 million in today's money
    'death_mode': 'any',        # any death from violence during the riot
    'localities': 3,
    'days': 3,
    'near_margin': 0.10,        # a passing value less than 10% above a cutoff is "near"
    'max_gap_days': 7,          # no gap between consecutive violent days above 7 days
}
ADDBACK_GROUPS = ['size_cutoff', 'crowd_1000', 'destruction', 'deaths', 'inferred_composition',
                  'counter_protest', 'border', 'wave_rule', 'stage2_not_documented']


def load_ledger():
    return json.loads(LEDGER.read_text())


def _near(value, cutoff, margin):
    return value is not None and cutoff <= value < cutoff * (1 + margin)


def classify(candidate, params=None):
    """Return the classification record for one candidate under `params`."""
    p = dict(MAIN)
    p.update(params or {})
    eid = candidate['event_id']
    fixed = candidate.get('fixed_out')
    if fixed:
        return {'event_id': eid, 'classification': 'out', 'main_series': False,
                'out_groups': [fixed['group']], 'gates_passed': [],
                'reason': fixed['reason'], 'borderline_reasons': []}
    f = candidate['facts']
    border, fails, notes = [], [], []
    margin = p['near_margin']

    # Composition: direct evidence or the specified population inference.
    comp = f.get('composition', {'basis': 'direct'})
    if comp.get('basis') == 'inferred':
        share = comp.get('youth_share')
        if share is None:
            border.append('youth share not available: composition inferred from place without a '
                          'descendant-inclusive youth figure')
        elif share >= 0.5:
            border.append(f"composition inferred from place: {100*share:.1f}% of young residents are "
                          f"immigrants or children of immigrants, at least 50%")
        else:
            fails.append(('inferred_composition', f"youth immigrant-origin share {100*share:.1f}% is below 50%"))
    elif comp.get('basis') == 'borderline':
        border.append(comp['reason'])

    # Stage 1: violent-crowd threshold; both crowds together in direct clashes.
    c = p['stage1_cutoff']
    lo, hi = f.get('violent_low'), f.get('violent_high')
    if hi is None:
        hi = lo
    status = f.get('violent_count_status', 'counted')
    if status == 'uncounted-qualitative':
        # no invented number. Pass only on explicit qualitative evidence of a violent crowd clearly
        # larger than 50; the floor implied by the wording ("hundreds" = 200, "thousands" = 2,000) serves the
        # cutoff sensitivities. Without such evidence the event is borderline in the main reading.
        floor, qual = f.get('violent_qualitative_floor'), f.get('violent_qualitative_pass', False)
        if qual and f.get('violent_qualitative_basis') == 'localities' and (f.get('localities') or 0) < 5:
            qual = False  # Locality rule: "many localities" means crowd clashes in at least five localities at once
        if floor is not None and floor >= c:
            pass
        elif qual and floor is None and c <= 50:
            pass
        elif f.get('violent_stage1_not_shown'):
            fails.append(('size_cutoff', 'number of violent participants not documented and no group of 50 shown: ' + f.get('violent_evidence_text', '')))
        elif p['stage1_mode'] == 'upper':
            border.append(f'violent participants uncounted; counted as reaching {c} under the upper reading')
        elif p['stage1_mode'] == 'lower' or c > 50:
            # DEFINITION section 5: an uncounted event without "hundreds"/"thousands" wording passes cutoffs above 50
            # only in the upper reading.
            fails.append(('size_cutoff', f'violent participants uncounted; qualitative evidence does not establish {c} or more'))
        else:
            border.append('violent crowd uncounted and the qualitative evidence does not clearly establish more than 50: ' + f.get('violent_evidence_text', ''))
        lo = None
        hi = None
        status_done = True
    else:
        status_done = False
    if status_done:
        pass
    elif lo is None:
        fails.append(('size_cutoff', 'number of violent participants not documented'))
    elif (f.get('violent_count_precision') == 'approximate source estimate'
          and f.get('violent_high') is None and lo == c):
        # A rounded estimate at the cutoff does not establish a minimum.
        if p['stage1_mode'] == 'upper':
            border.append(f'approximately {lo:g} violent participants: the permissive reading includes the uncertain cutoff of {c}')
        else:
            fails.append(('size_cutoff', f'approximately {lo:g} violent participants does not establish at least {c}'))
    else:
        if p['stage1_mode'] == 'upper':
            value_ok = hi >= c
            if value_ok and _near(hi, c, margin):
                border.append(f'violent participants {hi:g} (upper estimate) at the cutoff of {c}')
        elif p['stage1_mode'] == 'lower':
            value_ok = lo >= c
            if value_ok and _near(lo, c, margin):
                border.append(f'violent participants {lo:g} at the cutoff of {c}')
        else:
            value_ok = lo >= c or hi >= c
            if lo < c <= hi:
                border.append(f'violent participants {lo:g}–{hi:g}: the range straddles the cutoff of {c}')
            elif _near(lo, c, margin):
                border.append(f'violent participants {lo:g}: within 10% of the cutoff of {c}')
        if not value_ok:
            fails.append(('size_cutoff', f'violent participants {lo:g}–{hi:g} below {c}'))
    if f.get('stage1_thin'):
        border.append(f['stage1_thin'])

    # Stage 2: one independent gate.
    passed, near = [], []
    loc = f.get('localities')
    if loc is not None and loc >= p['localities']:
        passed.append('three localities')
    crowd = f.get('crowd_total') if p['crowd_mode'] == 'whole' else f.get('violent_low')
    if crowd is not None and crowd >= p['crowd_cutoff']:
        passed.append('1,000 crowd')
        if _near(crowd, p['crowd_cutoff'], margin):
            near.append('1,000 crowd')
    deaths = f.get('deaths_any', 0) if p['death_mode'] == 'any' else f.get('deaths_rioters', 0)
    if deaths and deaths >= 1:
        passed.append('death')
    obj, eur = f.get('destr_objects'), f.get('destr_eur_today')
    by_obj = obj is not None and obj >= p['destruction_objects']
    by_eur = p['destruction_eur'] is not None and eur is not None and eur >= p['destruction_eur']
    if f.get('unresolved_gate'):
        border.append(f['unresolved_gate'])
    if by_obj or by_eur:
        passed.append('destruction')
        if not (by_obj and not _near(obj, p['destruction_objects'], margin)) and not (by_eur and not _near(eur, p['destruction_eur'], margin)):
            near.append('destruction')
    arrests = f.get('arrests')
    if arrests is not None and arrests >= p['arrest_cutoff']:
        passed.append('arrests')
        if _near(arrests, p['arrest_cutoff'], margin):
            near.append('arrests')
    thin = dict(f.get('thin_gates', {}))
    vdates = f.get('violent_dates') or []
    precision = f.get('date_precision')
    days = f.get('days')
    if len(vdates) >= p['days']:
        passed.append('three days')
    elif days is not None and days >= p['days']:
        # The duration threshold counts documented violent days.
        passed.append('three days')
        thin.setdefault('three days', f'only {len(vdates)} violent day(s) documented to the day '
                        f'(date precision: {precision or "not recorded"}); the three-day gate rests on an undated narrative of {days:g} days')
    elif (f.get('duration_qualitative_floor') or 0) >= p['days']:
        # A qualitative minimum is not an exact observed duration.
        passed.append('three days')
        thin.setdefault('three days', f"only {len(vdates)} violent day(s) documented to the day; "
                        + f"qualitative duration minimum {f['duration_qualitative_floor']:g}: "
                        + f.get('duration_qualitative_basis', 'see duration evidence'))
    if len(vdates) >= 2:
        from datetime import date
        ds = sorted(date.fromisoformat(x) for x in vdates)
        gap = max((b - a).days for a, b in zip(ds, ds[1:]))
        if gap > p['max_gap_days']:
            fails.append(('wave_rule', f'gap of {gap} days between violent days breaks the one-week wave rule; split the event'))
    if precision in ('month', 'year') and days is not None and days >= 2:
        border.append(f'violent days known only to the {precision}: the one-week wave rule cannot be verified')
    strong = [g for g in passed if g not in near and g not in thin]
    if not passed:
        fails.append((f.get('stage2_fail_group', 'no_stage2_gate'), 'no Stage 2 gate met: ' + f.get('stage2_fail_note', 'see gate facts')))
    elif not strong:
        detail = '; '.join(thin.get(g, f'{g} value within 10% of its cutoff') for g in passed)
        border.append('Stage 2 rests only on weak or near-cutoff gates: ' + detail)
    if f.get('route_thin'):
        border.append(f['route_thin'])
    for extra in f.get('forced_borderline', []):
        border.append(extra)

    if fails:
        groups = sorted({g for g, _ in fails})
        return {'event_id': eid, 'classification': 'out', 'main_series': False, 'out_groups': groups,
                'gates_passed': passed, 'reason': '; '.join(r for _, r in fails), 'borderline_reasons': border}
    if border:
        return {'event_id': eid, 'classification': 'borderline', 'main_series': True, 'out_groups': [],
                'gates_passed': passed, 'reason': 'main series, borderline: ' + '; '.join(border),
                'borderline_reasons': border}
    return {'event_id': eid, 'classification': 'clear', 'main_series': True, 'out_groups': [],
            'gates_passed': passed,
            # name only the strong gates; weak or near-cutoff gates that also pass are listed separately.
            'reason': 'passes every rule on documented facts; Stage 2 via ' + ', '.join(strong)
                      + ('' if len(strong) == len(passed) else ' (also passed, but weak or near the cutoff: ' + ', '.join(g for g in passed if g not in strong) + ')'),
            'borderline_reasons': []}


def classify_all(ledger=None, params=None):
    ledger = ledger or load_ledger()
    return {c['event_id']: classify(c, params) for c in ledger['candidates']}


if __name__ == '__main__':
    from collections import Counter
    res = classify_all()
    print(Counter(r['classification'] for r in res.values()))
