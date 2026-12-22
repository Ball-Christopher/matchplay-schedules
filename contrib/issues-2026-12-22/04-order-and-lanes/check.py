"""Independent check of draws/: written apart from joint.cpp, measure.py and finish.py (plain loops, different counting).
Same groups as the library file (as a set of weeks, up to a renaming only where the file is a vacancy or round 2 of a two-round file), couples, lanes, positions, vacancy, patterns, toml = json; then the
library's verify.py on a temporary copy of the library with the new files in place."""
import json, sys, re, shutil, tempfile, subprocess
from pathlib import Path
H = Path(__file__).resolve().parent; LIB = H.parents[2]; bad = 0
def rows(d): k = d['group']; return [[w[i:i + k] for i in range(0, len(w), k)] for w in d['weeks']]
tmp = Path(tempfile.mkdtemp()); [shutil.copytree(LIB / x, tmp / x) for x in ('3way', '4way')]; shutil.copy(LIB / 'verify.py', tmp)
def M(d):
    R = rows(d); vac = d.get('vacant'); P = [p for p in range(1, d['players'] + 1) if p != vac]; L = len(R[0]); k = d['group']; r = len(R)
    where = [[None] * (d['players'] + 1) for _ in R]; seat = [[None] * (d['players'] + 1) for _ in R]
    for t, w in enumerate(R):
        assert sorted(x for g in w for x in g) == list(range(1, d['players'] + 1))
        for l, g in enumerate(w):
            for q, x in enumerate(g): where[t][x] = l; seat[t][x] = q
    m = dict(spread_worst=0, weeks_at_2plus=0, gap=0, gap_bw=0, stay=0, consec=0, walk=0, season_off=0, posgap=0); tot = [[0] * (d['players'] + 1) for _ in range(d['players'] + 1)]
    allg = []
    for t in range(r):
        lo, hi = 10 ** 9, 0
        for a in P:
            for b in P:
                if a < b:
                    tot[a][b] += where[t][a] == where[t][b]; lo = min(lo, tot[a][b]); hi = max(hi, tot[a][b])
                    if t and where[t][a] == where[t][b] and where[t - 1][a] == where[t - 1][b]: m['consec'] += 1
        m['spread_worst'] = max(m['spread_worst'], hi - lo); m['weeks_at_2plus'] += hi - lo >= 2
        for a in P:
            v = [sum(where[u][a] == l for u in range(t + 1)) for l in range(L)]; allg.append(max(v) - min(v)); s = [sum(seat[u][a] == q for u in range(t + 1)) for q in range(k)]; m['posgap'] = max(m['posgap'], max(s) - min(s))
            if t: m['stay'] += where[t][a] == where[t - 1][a]; m['walk'] += abs(where[t][a] - where[t - 1][a])
    m['gap'] = max(allg); m['gap_bw'] = allg.count(m['gap'])
    for a in P:
        v = [sum(where[u][a] == l for u in range(r)) for l in range(L)]; m['season_off'] += sum(x < r // L or x > -(-r // L) for x in v)
    m['meet'] = sorted({tot[a][b] for a in P for b in P if a < b}); m['vac'] = [sum(where[t][vac] == l for t in range(r)) for l in range(L)] if vac else None
    if d.get('blocks'):
        i = c = 0; e = 0
        for b in d['blocks']:
            for a in P:
                for x in P:
                    if a < x: c += max(0, sum(where[u][a] == where[u][x] for u in range(i, i + b)) - 1)
                v = [sum(where[u][a] == l for u in range(i, i + b)) for l in range(L)]; e += sum(max(0, x - -(-b // L), b // L - x) for x in v)
            i += b
        assert i == r; m['clash'] = c; m['patt'] = e
    return m
T = ['| File | spread: worst, weeks | lane gap: worst, bowler-weeks | same lane | consecutive | walking | patterns |', '|---|---|---|---|---|---|---|']
import pynauty, aut
def cert(d): return pynauty.certificate(aut.G(d))
for f in sorted((H / 'draws').glob('*.json')):
    way, stem = f.stem.split('_', 1); lib = LIB / way / f'{stem}.json'
    if not lib.exists(): print('skip', f.stem); continue
    d, o = json.loads(f.read_text()), json.loads(lib.read_text()); a, b = M(o), M(d); err = []
    x2 = '_x2' in stem
    same = lambda A, B: sorted(sorted(map(sorted, w)) for w in rows(A)) == sorted(sorted(map(sorted, w)) for w in rows(B))
    if x2:
        n = len(o['weeks']) // 2
        for part in (slice(0, n), slice(n, None)):
            u, z = dict(d, weeks=d['weeks'][part]), dict(o, weeks=o['weeks'][part])
            if not (same(u, z) or cert(u) == cert(z)): err.append('groups differ')
        s = [x for x in (H / 'draws').glob(f'{way}_*.json') if '_x2' not in x.stem and json.loads(x.read_text())['weeks'] == d['weeks'][:n]]
        if not s: err.append('round 1 is not a new one-round file')
    elif not same(d, o):
        # a vacancy file may have another bowler as the empty slot: then the full groups must match
        A, B = dict(d), dict(o); A.pop('vacant', None); B.pop('vacant', None)
        if not (d.get('vacant') and cert(A) == cert(B)): err.append('groups differ')
        else: err_note = True
    if b['meet'] != a['meet'] or len(b['meet']) != 1: err.append('couples')
    worse = [k for k in b if k not in ('meet', 'vac', 'gap_bw', 'weeks_at_2plus', 'patt', 'clash') and b[k] > a[k]] + [k for k, w in (('gap_bw', 'gap'), ('weeks_at_2plus', 'spread_worst')) if b[w] == a[w] and b[k] > a[k]]
    if 'blocks' in d and ('oil' in stem or stem in ('v12', 'v12_x2', 'v12_vacant', 'v32_vacant')): worse += [k for k in ('patt', 'clash') if b[k] > a[k]]
    if d.get('blocks') and b['clash'] > a['clash']: err.append('clash in a pattern')
    if d.get('vacant'):
        off = lambda v: sum(max(0, x - -(-sum(v) // len(v)), sum(v) // len(v) - x) for x in v)
        if off(b['vac']) > off(a['vac']): err.append('empty slot lanes')
    t = f.with_suffix('.toml').read_text(); tw = [json.loads(x) for x in re.findall(r'^\s+(\[[0-9, ]+\]),$', t.split('weeks = [', 1)[1], re.M)]
    if tw != d['weeks']: err.append('toml')
    bad += bool(err or worse); shutil.copy(f, tmp / way / f'{stem}.json'); shutil.copy(f.with_suffix('.toml'), tmp / way / f'{stem}.toml')
    ar = lambda x, y: f'{x} → {y}' if x != y else f'{x}'
    T.append(f"| `{way}/{stem}` | {ar(f'{a['spread_worst']}, {a['weeks_at_2plus']}', f'{b['spread_worst']}, {b['weeks_at_2plus']}')} | {ar(f'{a['gap']}, {a['gap_bw']}', f'{b['gap']}, {b['gap_bw']}')} | {ar(a['stay'], b['stay'])} | {ar(a['consec'], b['consec'])} | {ar(a['walk'], b['walk'])} | {ar(len(o['blocks']), len(d['blocks'])) if d.get('blocks') else ''} |")
    print(f.stem, 'WORSE ' + str({k: (a[k], b[k]) for k in worse}) if worse else 'no worse', 'ERROR ' + str(err) if err else 'ok', 'season', a['season_off'], b['season_off'], 'pos', a['posgap'], b['posgap'], 'patt', a.get('patt'), b.get('patt'), flush=True)
(H / 'table.md').write_text('\n'.join(T) + '\n')
r = subprocess.run([sys.executable, str(tmp / 'verify.py')], capture_output=True, text=True); print(r.stdout.strip().split('\n')[-1], '(verify.py on a copy)', [x for x in r.stdout.split('\n') if 'FAIL' in x][:9])
shutil.rmtree(tmp); print('ALL GOOD' if not bad else f'{bad} files with a problem')
