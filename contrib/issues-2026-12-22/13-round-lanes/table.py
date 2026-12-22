"""TABLE.md: every season of hybrid/seasons, library value and new value on every measure (measure.py, plus check_multi.py's verdict on new files)"""
import json, os, glob
from measure import measure
L = '../../../hybrid/seasons/'
def cells(m): return [f"{m['season_off']} ({m['season_out']})", f"{m['out']} ({'+'.join(map(str, m['round_out']))})", '+'.join(map(str, m['round_off'])), f"{m['same']} ({m['same_max']})", m['run'], m['wraps'], '/'.join(map(str, m['rep'])), f"{m['pos']} ({'/'.join(map(str, m['pos_after']))})", m['shared_again'], m['walk']]
H = ['Season', 'Lane pairs', 'Bowlers off (visits out), season', 'Visits out within rounds', 'Bowlers off within rounds', 'Same lane pair two weeks running (most for one)', 'Longest stay (weeks)', 'Wraps', 'Repeated groups 2/3/4', 'Position spread (after each round)', 'Shared again, unscored', 'Mean walk']
O = ['# Every season, library → new', '', 'Made by `table.py`. One value means no change. "Visits out" counts visits outside floor to ceiling of weeks / lane pairs. Bold: worse than the library.', '', '| ' + ' | '.join(H) + ' |', '|' + '---|' * len(H)]
rows = []; t = {2: [0, 0], 3: [0, 0]}
for f in glob.glob(L + '*.json'):
    n = os.path.basename(f); a = measure(f); g = 'draws/' + n; b = measure(g) if os.path.exists(g) else a; assert b['valid'] and a['valid'] and b['mix'] == a['mix'] and b['n'] == a['n'] and b['blocks'] == a['blocks']
    k = len(a['blocks']); t[k][0] += a['out']; t[k][1] += b['out']; r = [n[:-5], a['n']]
    raw = lambda m: [(m['season_off'], m['season_out']), m['out'], sum(m['round_off']), (m['same'], m['same_max']), m['run'], m['wraps'], m['rep'], (m['pos'], sum(m['pos_after'])), m['shared_again'], m['walk']]
    for x, y, p, q in zip(cells(a), cells(b), raw(a), raw(b)): r.append(str(x) if x == y else f'{x} → {y}' if not q > p else f'{x} → **{y}**')
    rows.append((-a['out'], -a['season_out'], n, r))
for *_, r in sorted(rows): O.append('| ' + ' | '.join(map(str, r)) + ' |')
O += ['', '## Options, not replacements', '', '| ' + ' | '.join(H) + ' |', '|' + '---|' * len(H)]
for f in sorted(glob.glob('options/*.json')): m = measure(f); assert m['valid']; O.append('| ' + ' | '.join(map(str, [m['file'][:-5], m['n']] + cells(m))) + ' |')
O.insert(4, f'Totals within rounds: two meetings {t[2][0]} → {t[2][1]}, three meetings {t[3][0]} → {t[3][1]}.\n'); open('TABLE.md', 'w').write('\n'.join(O) + '\n'); print(t, len(rows))
