"""finish.py LIBFILE(3way/v24) LINE_FILE [TAG]: best strict line of joint.cpp (or the line given) -> draws/3way_v24.json/.toml in the library's format.
Positions: tools/positions.py's method (each run of k weeks is properly coloured), so every bowler stays within one of even after every week."""
import sys, json, re, shutil
from pathlib import Path
from collections import Counter
from measure import measure, LIB
sys.path.insert(0, str(LIB / 'tools'))
from positions import assign
HERE = Path(__file__).parent
NOTE = 'Week order and lane pairs chosen together on 22 December 2026 (contrib/issues-2026-12-22/04-order-and-lanes)'
def better(a, b):
    """a no worse than b on every measure -> list of measures improved, else None"""
    keys = ['season', 'bowlers_off', 'spread', 'gap', 'stay', 'consec', 'walk', 'posgap', 'repgroups'] + (['patt', 'pattrep'] if 'patt' in b else [])
    if any(a[k] > b[k] for k in keys): return None
    return [k for k in keys if a[k] < b[k]]
def build(lib, flat, blocks, new_vac=False, tag=''):
    old = json.loads((LIB / f'{lib}.json').read_text()); v, k = old['players'], old['group']; n = v // k; W = [[flat[w * v + l * k:w * v + l * k + k] for l in range(n)] for w in range(len(flat) // v)]
    W = assign([[[x + 1 for x in g] for g in w] for w in W], k); flat2 = [[x for g in w for x in g] for w in W]; r = len(W); vac = old.get('vacant')
    d = dict(old); d['weeks'] = flat2
    if 'blocks' in old: d['blocks'] = blocks
    real = [p for p in range(1, v + 1) if p != vac]; keys = old.get('lane_counts', {}).keys()
    lane = Counter((p, l) for w in W for l, g in enumerate(w) for p in g); pos = Counter((p, q) for w in W for g in w for q, p in enumerate(g))
    if 'lane_counts' in old: d['lane_counts'] = {p: [lane[int(p), l] for l in range(n)] for p in keys}
    if 'position_counts' in old: d['position_counts'] = {p: [pos[int(p), q] for q in range(k)] for p in old['position_counts']}
    meet = Counter(); ps, pg = [], []; run = Counter()
    from itertools import combinations
    cp = list(combinations(real, 2))
    for w in W:
        for g in w:
            meet.update(combinations(sorted(g), 2)); run.update((p, q) for q, p in enumerate(g))
        x = [meet[c] for c in cp]; ps.append(max(x) - min(x)); pg.append(max(max(run[p, q] for q in range(k)) - min(run[p, q] for q in range(k)) for p in real))
    d['prefix_spread'] = ps
    for key in ('position_prefix_spread', 'prefix_position_spread'):
        if key in d: d[key] = pg
    if 'worst_prefix_spread' in d: d['worst_prefix_spread'] = max(ps)
    m, mo = measure(d), measure(old)
    if 'lane_off_bowlers' in d: d['lane_off_bowlers'] = m['bowlers_off']
    d['lane_balance_exact'] = m['bowlers_off'] == 0
    if isinstance(d.get('lane_off'), dict) and m['bowlers_off'] == 0: d['lane_off'] = {}
    base = re.sub(r'\s*Lanes and week order re-laid on 13 December 2026.*?(\.(?=\s|$)|$)', '', old.get('method', '')).rstrip()
    d['method'] = base + (' ' if base else '') + NOTE + '.'
    head, tail = (LIB / f'{lib}.toml').read_text().split('[schedule]', 1); H = []; put = False
    for ln in head.rstrip('\n').split('\n'):
        if 're-laid on 13 December 2026' in ln: ln = f'# {NOTE}.'; put = True
        if re.match(r'#   block \d+:', ln): continue
        if ln.startswith('# Oil-pattern blocks'):
            rest = ln.split(f'= {r} weeks', 1)[1]; H.append(f"# Oil-pattern blocks (consecutive weeks): {' + '.join(map(str, blocks))} = {r} weeks{rest}")
            if '#   block 1' in head:
                a = 0
                for i, b in enumerate(blocks): H.append(f'#   block {i + 1}: weeks {a + 1}-{a + b}'); a += b
            continue
        H.append(re.sub(r'([Ww]orst prefix spread) \d+', lambda z: f'{z[1]} {max(ps)}', ln))
    if not put: H.append(f'# {NOTE}.')
    out = HERE / 'draws'; out.mkdir(exist_ok=True); stem = lib.replace('/', '_') + tag
    (out / f'{stem}.json').write_text(json.dumps(d, indent=1) + '\n')
    (out / f'{stem}.toml').write_text('\n'.join(H) + '\n[schedule]' + tail.split('weeks = [')[0] + 'weeks = [\n' + ''.join(f'  {json.dumps(w)},\n' for w in flat2) + ']\n')
    return m, mo
def parse(line):
    a = line.split('|'); b = list(map(int, a[1].split()[1:])); return list(map(int, a[2].split())), b
if __name__ == '__main__':
    lib, f = sys.argv[1:3]; tag = sys.argv[3] if len(sys.argv) > 3 else ''; L = [x for x in open(f) if x.startswith('BEST')]; flat, b = parse(min(L, key=lambda x: float(x.split()[1])))
    m, mo = build(lib, flat, b, tag=tag); print(lib + tag, 'better on', better(m, mo)); 
    for k in ('season', 'spread', 'gap', 'gapsum', 'stay', 'consec', 'walk', 'posgap', 'repgroups', 'patt', 'vac'): 
        if k in m: print(f'   {k}: {mo[k]} -> {m[k]}')
