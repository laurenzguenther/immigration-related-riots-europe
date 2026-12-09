#!/usr/bin/env python3
"""Rebuild the six published figures from the released event data."""
from pathlib import Path
from collections import Counter
import csv
import hashlib
import json
import os

os.environ.setdefault('MPLCONFIGDIR', '/tmp/riot-article-figures-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, to_rgb
from matplotlib.patches import Patch
from matplotlib.ticker import MaxNLocator
import numpy as np
from PIL import Image, ImageOps, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
RELEASE = ROOT
OUT = ROOT / 'figures'
OUT.mkdir(exist_ok=True)
TYPES = {
    'immigrant riot': {'label': 'Riots by immigrants', 'color': '#2E6E8E', 'marker': 'o'},
    'native riot': {'label': 'Riots by natives', 'color': '#C44E4E', 'marker': 's'},
    'native–immigrant clash': {'label': 'Native–immigrant clashes', 'color': '#7B4FA0', 'marker': '^'},
    'inter-immigrant clash': {'label': 'Inter-immigrant clashes', 'color': '#C99A3C', 'marker': 'D'},
}
GROUPS = ('Muslim-majority origin (non-Black)', 'Black', 'Other immigrant origins')
GROUP_COLORS = ['#2E6E8E', '#7B4FA0', '#C99A3C']
GROUP_LABELS = ['Muslim-majority origins\n(non-Black)', 'Black', 'Other immigrant origins']
NAMES = {'UK': 'United Kingdom', 'FR': 'France', 'DE': 'Germany', 'BE': 'Belgium',
         'NL': 'Netherlands', 'SE': 'Sweden', 'IT': 'Italy', 'ES': 'Spain', 'GR': 'Greece',
         'NO': 'Norway', 'AT': 'Austria', 'IE': 'Ireland', 'CY': 'Cyprus', 'MT': 'Malta',
         'BG': 'Bulgaria', 'BA': 'Bosnia and Herzegovina', 'RO': 'Romania', 'RS': 'Serbia',
         'SK': 'Slovakia', 'UA': 'Ukraine', 'DK': 'Denmark', 'PT': 'Portugal'}
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 14,
                     'axes.labelsize': 15, 'xtick.labelsize': 13, 'ytick.labelsize': 14,
                     'legend.fontsize': 13, 'axes.spines.top': False,
                     'axes.spines.right': False, 'axes.linewidth': .8,
                     'svg.hashsalt': 'europe-riots-2026-12-09', 'savefig.dpi': 300})


def read(name):
    with (RELEASE / name).open(newline='', encoding='utf-8') as stream:
        return list(csv.DictReader(stream))


EVENTS = [r for r in read('data/events.csv') if r['main_series'] == 'yes']
MAIN = json.loads((RELEASE / 'results/main_results.json').read_text())
BLOCKS = sorted(MAIN['blocks_11'], key=lambda x: x['covered_from'])
X = np.arange(len(BLOCKS))
PERIOD_LABELS = [f"{b['covered_from']}\n–{b['end']}" for b in BLOCKS]
PERIOD_LABELS[-1] = '2016\n–Nov 2026'
VALIDATION = {'included_events': len(EVENTS), 'periods': [], 'figures': {}, 'source_sha256': {}}


def save(fig, name):
    fig.savefig(OUT / f'{name}.png', dpi=300, bbox_inches='tight',
                metadata={'Software': 'European riots dataset, 2026-12-09'})
    fig.savefig(OUT / f'{name}.svg', dpi=300, bbox_inches='tight',
                metadata={'Creator': 'European riots article update', 'Date': '2026-12-09'})
    width_inches = Image.open(OUT / f'{name}.png').width / 300
    font_sizes = sorted({t.get_fontsize() for t in fig.findobj(matplotlib.text.Text)
                         if t.get_visible() and t.get_text()})
    effective_fonts = [round(size * 6 / width_inches, 3) for size in font_sizes]
    VALIDATION.setdefault('export_appearance', {})[name] = {
        'width_inches_at_300_dpi': width_inches,
        'font_sizes_points': font_sizes,
        'effective_font_points_at_six_inches': effective_fonts,
        'minimum_effective_font_points_at_six_inches': min(effective_fonts),
        'axes_limits': [{'x': list(ax.get_xlim()), 'y': list(ax.get_ylim())} for ax in fig.axes],
    }
    plt.close(fig)


def grid(ax, axis='y'):
    ax.grid(axis=axis, color='#6B7280', alpha=.16, linewidth=.7)
    ax.set_axisbelow(True)


def period_axis(ax):
    ax.set_xticks(X, PERIOD_LABELS)
    ax.set_xlim(-.15, len(BLOCKS) - .85)
    ax.set_xlabel('Period')
    grid(ax)


def type_lines(ax, field):
    values = {}
    for direction, spec in TYPES.items():
        yy = [b[direction][field] for b in BLOCKS]
        ax.plot(X, yy, color=spec['color'], marker=spec['marker'], markersize=6.5,
                lw=2.3, label=spec['label'], zorder=3, clip_on=False)
        values[direction] = yy
    ax.set_ylim(0, max(max(v) for v in values.values()) * 1.15)
    ax.yaxis.set_major_locator(MaxNLocator(nbins=5, integer=True))
    period_axis(ax)
    return values


def validate_inputs():
    assert len(EVENTS) == 155
    csv_blocks = {(r['block'], r['direction']): r for r in read('results/blocks_11_years.csv')}
    for b in BLOCKS:
        exposure = b['end'] - b['covered_from'] + 1
        if b['end'] == 2026:
            exposure -= 31 / 365
        assert abs(b['years_covered'] - exposure) < 1e-10
        subset = [r for r in EVENTS if b['covered_from'] <= int(r['year']) <= b['end']]
        for direction in ('all', *TYPES):
            rr = subset if direction == 'all' else [r for r in subset if r['direction'] == direction]
            expected = {'events': len(rr), 'spread': sum(int(r['spread_main']) for r in rr),
                        'crowd': sum(int(r['crowd_main']) for r in rr)}
            for key, value in expected.items():
                assert b[direction][key] == value
                assert int(csv_blocks[(b['block'], direction)][key]) == value
                rate = 'per_year' if key == 'events' else key + '_per_year'
                assert abs(b[direction][rate] - value / exposure) < 1e-10
        VALIDATION['periods'].append({'period': b['block'], 'years_covered': exposure,
                                      'events': len(subset), 'events_per_year': len(subset) / exposure})
    for path in ('data/events.csv', 'data/origin_assignments.csv', 'data/target_assignments.json',
                 'results/blocks_11_years.csv', 'results/main_results.json',
                 'results/origin_comparison_1990_2024.csv'):
        VALIDATION['source_sha256'][path] = hashlib.sha256((RELEASE / path).read_bytes()).hexdigest()


def frequency():
    fig, ax = plt.subplots(figsize=(10.2, 5.2))
    VALIDATION['figures']['fig1_frequency'] = type_lines(ax, 'events')
    ax.set_ylabel('Number of events')
    ax.legend(loc='upper left', frameon=False, ncol=1)
    fig.tight_layout()
    save(fig, 'fig1_frequency')


def geography():
    counts = Counter(r['country'] for r in EVENTS)
    countries = sorted(counts, key=lambda x: (-counts[x], NAMES.get(x, x)))
    m = np.array([[sum(r['country'] == c and b['covered_from'] <= int(r['year']) <= b['end']
                       for r in EVENTS) for b in BLOCKS] for c in countries])
    assert list(m.sum(axis=0)) == [b['all']['events'] for b in BLOCKS]
    fig, (top, ax) = plt.subplots(2, 1, figsize=(10.2, 10.1), sharex=True,
                                  gridspec_kw={'height_ratios': [1, len(countries)], 'hspace': .12})
    top.imshow(np.ones((1, len(BLOCKS))), cmap=ListedColormap(['#E8EAED']), aspect='auto')
    top.set_yticks([0], ['Europe total'])
    top.tick_params(axis='x', bottom=False, labelbottom=False)
    for j, v in enumerate(m.sum(axis=0)):
        top.text(j, 0, str(v), ha='center', va='center', weight='bold')
    cmap = plt.colormaps['Blues'].copy()
    cmap.set_under('white')
    im = ax.imshow(m, cmap=cmap, vmin=.5, vmax=max(1, m.max()), aspect='auto')
    for i in range(len(countries)):
        for j in range(len(BLOCKS)):
            if m[i, j]:
                ax.text(j, i, str(m[i, j]), ha='center', va='center', fontsize=13,
                        color='white' if m[i, j] > m.max() * .55 else '#27323C')
    ax.set_yticks(range(len(countries)), [NAMES.get(c, c) for c in countries])
    ax.set_xticks(X, PERIOD_LABELS)
    ax.set_xlabel('Period')
    ax.set_ylabel('Host country')
    for panel in (top, ax):
        for spine in panel.spines.values():
            spine.set_visible(False)
    fig.subplots_adjust(left=.25, right=.90, bottom=.10, top=.99)
    cax = fig.add_axes([.925, .25, .02, .50])
    cbar = fig.colorbar(im, cax=cax)
    cbar.set_label('Events')
    cbar.locator = MaxNLocator(integer=True, nbins=5)
    cbar.update_ticks()
    VALIDATION['figures']['fig2_geography'] = {'countries': countries, 'counts': m.tolist()}
    save(fig, 'fig2_geography')


def severity():
    fig, axs = plt.subplots(2, 1, figsize=(10.2, 8.2), sharex=True)
    values = {}
    for ax, field in zip(axs, ('spread', 'crowd')):
        values[field] = type_lines(ax, field)
        ax.set_ylabel('Total geographic-spread\nscore' if field == 'spread' else 'Total crowd-size\nscore')
    axs[0].set_xlabel('')
    axs[0].legend(loc='upper left', frameon=False, ncol=1)
    fig.subplots_adjust(left=.13, right=.98, bottom=.10, top=.99, hspace=.18)
    VALIDATION['figures']['fig3_severity_scores'] = values
    save(fig, 'fig3_severity_scores')


def origins():
    native = [dict(r) for r in EVENTS if r['direction'] == 'native riot']
    immigrant = [r for r in EVENTS if r['direction'] == 'immigrant riot']
    judgments = json.loads((ROOT / 'data/target_assignments.json').read_text())['overrides']
    raw_counts = Counter(r['target_origin_concept'] for r in native)
    for r in native:
        if r['event_id'] in judgments:
            assert r['target_origin_concept'] == 'Mixed or unknown'
            r['target_origin_concept'] = judgments[r['event_id']]['group']
    nc = Counter(r['target_origin_concept'] for r in native)
    ic = Counter(r['origin_assignment'] for r in immigrant)
    native_counts = [nc['Muslim-associated origin regions'], nc['Black origin regions'], nc['Other identified region']]
    immigrant_counts = [ic[g] for g in GROUPS]
    assert native_counts == [17, 5, 4] and immigrant_counts == [47, 14, 3]
    nd, iden = sum(native_counts), sum(immigrant_counts)
    native_pct = np.array(native_counts) / nd * 100
    immigrant_pct = np.array(immigrant_counts) / iden * 100
    with plt.rc_context({'font.size': 15, 'axes.labelsize': 15, 'xtick.labelsize': 14, 'ytick.labelsize': 15}):
        fig, (left, center, right) = plt.subplots(1, 3, figsize=(10.4, 4.6), sharey=True,
            gridspec_kw={'width_ratios': [1, .77, 1], 'wspace': .025})
        yy = np.arange(3)
        for ax, values, color, panel in (
            (left, native_pct, '#C44E4E', f'Targets of riots by natives\n(n={nd})'),
            (right, immigrant_pct, '#2E6E8E', f'Origins of riots by immigrants\n(n={iden})')):
            ax.barh(yy, values, height=.60, color=color, zorder=3)
            ax.set_ylim(2.55, -.55)
            ax.set_xticks([0, 20, 40, 60, 80])
            ax.set_yticks(yy, [''] * 3)
            ax.tick_params(axis='y', length=0)
            ax.set_xlabel('Share of assigned events (%)', labelpad=8)
            grid(ax, 'x')
            ax.text(.5, 1.035, panel, ha='center', va='bottom', color=color,
                    fontsize=15, transform=ax.transAxes)
            for y, value in zip(yy, values):
                ax.text(value + 1.4, y, f'{value:.0f}%', va='center',
                        ha='right' if ax is left else 'left', fontsize=15)
        left.set_xlim(85, 0); right.set_xlim(0, 85)
        center.set_xlim(0, 1); center.axis('off')
        for y, label in enumerate(['Muslim-associated /\nMuslim-majority origins', 'Black', 'Other']):
            center.text(.5, y, label, ha='center', va='center', fontsize=15, linespacing=1.15)
        fig.subplots_adjust(left=.025, right=.985, bottom=.14, top=.86)
        save(fig, 'fig4_origins_targets')
    VALIDATION['figures']['fig4_origins_targets'] = {
        'left_native_targets': native_counts, 'right_immigrant_origins': immigrant_counts,
        'native_denominator': nd, 'immigrant_denominator': iden,
        'native_percentages': native_pct.tolist(), 'immigrant_percentages': immigrant_pct.tolist(),
        'excluded_native_events': len(native) - nd, 'excluded_immigrant_events': len(immigrant) - iden,
        'native_unassigned_components': {'unresolved': nc['Mixed or unknown'], 'target_inapplicable': nc['not applicable']},
        'row_order': ['Muslim-associated / Muslim-majority origins', 'Black', 'Other'],
        'common_percentage_range': [0, 85]}
    # Publish both the principal judgments and their stated alternatives.
    variants = {'principal target assignments': native_counts,
                'all six judgments unassigned': [raw_counts['Muslim-associated origin regions'], raw_counts['Black origin regions'], raw_counts['Other identified region']],
                'Athens and Rome assigned Black': [native_counts[0] - 2, native_counts[1] + 2, native_counts[2]]}
    target_rows = []
    for variant, counts in variants.items():
        for group, value in zip(['Muslim-associated origin regions', 'Black origin regions', 'Other identified region'], counts):
            target_rows.append({'variant': variant, 'group': group, 'events': value,
                'assigned_events': sum(counts), 'unassigned_events': len(native) - sum(counts),
                'share_assigned': value / sum(counts), 'share_all_native': value / len(native)})
    with (ROOT / 'results/target_comparison.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(target_rows[0]), lineterminator='\n')
        writer.writeheader(); writer.writerows(target_rows)


def population():
    comp = MAIN['origin_comparison_1990_2024']['groups']
    assert [r['group'] for r in comp] == list(GROUPS)
    shares = np.array([r['share_of_assigned_riots'] * 100 for r in comp])
    pops = np.array([r['population_share'] * 100 for r in comp])
    lows = pops - np.array([r['population_share_lower'] * 100 for r in comp])
    highs = np.array([r['population_share_upper'] * 100 for r in comp]) - pops
    assert sum(r['assigned_riots'] for r in comp) == 33
    fig, ax = plt.subplots(figsize=(10.2, 5.3))
    y = np.arange(3)
    light = [tuple(.74 + .26 * k for k in to_rgb(c)) for c in GROUP_COLORS]
    ax.barh(y - .18, shares, .31, color=GROUP_COLORS)
    ax.barh(y + .18, pops, .31, color=light, edgecolor=GROUP_COLORS, hatch='///',
            linewidth=.8, xerr=[lows, highs],
            error_kw={'capsize': 4, 'lw': 1.3, 'ecolor': '#26323D'})
    ax.set_yticks(y, GROUP_LABELS)
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel('Share (%)')
    grid(ax, 'x')
    ax.legend(handles=[Patch(facecolor='#46535E', label='Assigned immigrant-riot episodes, 1990–2024'),
                       Patch(facecolor='#E1E5E8', edgecolor='#46535E', hatch='///',
                             label='Immigrant-origin population, including descendants')],
              loc='upper left', bbox_to_anchor=(0, -.18), frameon=False)
    fig.subplots_adjust(left=.30, right=.98, top=.99, bottom=.28)
    VALIDATION['figures']['fig5_population_comparison'] = {
        'groups': list(GROUPS), 'episode_shares': shares.tolist(), 'population_shares': pops.tolist(),
        'population_lower': (pops - lows).tolist(), 'population_upper': (pops + highs).tolist(),
        'assigned_episodes': 33, 'undetermined_excluded': 9,
        'countries': ['France', 'Germany', 'Netherlands', 'Sweden', 'United Kingdom']}
    save(fig, 'fig5_population_comparison')


def triggers():
    keys = [('PoliceIncident', 'Police contact'), ('CrimeByImmigrantMinority', 'Crime by immigrant'),
            ('RumouredCrime', 'Crime rumour'), ('AsylumShelterSiting', 'Asylum accommodation'),
            ('MigrantCampConditions', 'Migrant-camp conditions'), ('FootballCelebration', 'Sports event'),
            ('OrganisedMarchNoSingleIncident', 'Organised march or gathering'),
            ('ReligiousOffence', 'Religious offence'), ('Other', 'Other trigger')]
    fig, ax = plt.subplots(figsize=(10.2, 6.7))
    y = np.arange(len(keys)); width = .18; values = {}
    for i, (direction, spec) in enumerate(TYPES.items()):
        rr = [r for r in EVENTS if r['direction'] == direction]
        counts = [sum(r['immediate_trigger'] == key for r in rr) for key, _ in keys]
        assert sum(counts) == len(rr)
        vals = [100 * n / len(rr) for n in counts]
        ax.barh(y + (i - 1.5) * width, vals, height=width * .91, color=spec['color'],
                label=f"{spec['label']} (n={len(rr)})")
        values[direction] = {'events': len(rr), 'counts': counts, 'percent': vals}
    ax.set_yticks(y, [name for _, name in keys]); ax.invert_yaxis()
    ax.set_xlim(0, 55); ax.set_xlabel('Share of each event type (%)'); grid(ax, 'x')
    ax.legend(loc='upper left', bbox_to_anchor=(0, -.13), frameon=False, ncol=2,
              columnspacing=1.6)
    fig.subplots_adjust(left=.33, right=.99, top=.99, bottom=.20)
    VALIDATION['figures']['fig6_triggers'] = {'trigger_order': [k for k, _ in keys], 'by_type': values}
    save(fig, 'fig6_triggers')


CAPTIONS = {'fig1_frequency': 'Figure 1: Large immigration-related riots in Europe by type. Each point gives the number of events in the period shown. Periods cover eleven years, except for 1948–49 and the last period, which ends on 30 November 2026. Lines connect the period totals. Source: the accompanying event dataset.', 'fig2_geography': 'Figure 2: Included events by host country and period. The gray row gives European totals. The periods match Figure 1; cells show counts, with 1948–49 and 2016–November 2026 covering less than eleven full years. White cells contain no included event. Source: the accompanying event dataset.', 'fig3_severity_scores': 'Figure 3: Total geographic-spread and crowd-size scores by riot type, in the same periods as Figure 1. Each event receives one to four points for spread and one to four for violent-crowd size. Points show the sum of these scores within each period. Source: the accompanying event dataset.', 'fig4_origins_targets': 'Figure 4: Shares among 26 native riots with an assigned principal target group (left) and 64 immigrant riots with an assigned primary origin (right), 1948–30 November 2026. Seventeen native and fourteen immigrant events without an assignment are excluded. Mixed targets are assigned to the best-supported principal group; the six judgments and alternatives are documented in data/target_assignments.json and results/target_comparison.csv. Muslim-majority origins exclude Black origins; Black Muslims remain in the Black category. Primary origin assignments use participant evidence or, where necessary, local population evidence. Source: the accompanying event dataset.', 'fig5_population_comparison': 'Figure 5: Origin-group shares of assigned immigrant-riot episodes in France, Germany, the Netherlands, Sweden and the United Kingdom, 1990–2024, compared with shares of their immigrant-origin population, including descendants, anchored around 2020. The episode shares cover 33 assigned events; nine origin-undetermined events are excluded. Whiskers show the stated population-assumption ranges. Sources: the event dataset and population estimates.', 'fig6_triggers': 'Figure 6: Immediate triggers as shares of each riot type, 1948–30 November 2026. The legend gives the number of included events of each type. The coding records the preceding event. Source: the accompanying event dataset.'}


def contact_sheet():
    names = list(CAPTIONS)
    canvas = Image.new('RGB', (1600, 2100), 'white')
    draw = ImageDraw.Draw(canvas)
    for i, name in enumerate(names):
        im = Image.open(OUT / (name + '.png')).convert('RGB')
        im.thumbnail((770, 635))
        x = (i % 2) * 800 + (800 - im.width) // 2
        y = (i // 2) * 700 + 45 + (635 - im.height) // 2
        canvas.paste(im, (x, y))
        draw.text(((i % 2) * 800 + 20, (i // 2) * 700 + 15), f'Figure {i + 1}', fill='#222222')
    canvas.save(OUT / 'contact_sheet.png')


def main():
    validate_inputs()
    frequency(); geography(); severity(); origins(); population(); triggers()
    (OUT / 'captions.json').write_text(json.dumps(CAPTIONS, indent=2, ensure_ascii=False) + '\n')
    (OUT / 'numeric_validation.json').write_text(json.dumps(VALIDATION, indent=2, ensure_ascii=False) + '\n')
    contact_sheet()
    print('Built six PNG/SVG figure pairs; exact event/block calculations validated.')


if __name__ == '__main__':
    main()
