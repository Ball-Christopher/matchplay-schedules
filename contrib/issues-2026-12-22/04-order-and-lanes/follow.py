"""follow.py SINGLE X2 : for a two-round file with a pattern across both rounds. Round 1 takes the new week order and lane names of draws/SINGLE; round 2 only takes
the same lane names, so every pattern keeps its weeks. Round 2's positions by CP-SAT."""
import sys, json, re
from measure import measure, LIB
from finish import NOTE, better, HERE
import x2write
single, x2 = sys.argv[1:3]; H = HERE / 'draws'; new = json.loads((H / (single.replace('/', '_') + '.json')).read_text()); o1 = json.loads((LIB / f'{single}.json').read_text()); old = json.loads((LIB / f'{x2}.json').read_text())
v, k = old['players'], old['group']; n = v // k; r = len(new['weeks']); G = lambda W: [[w[i:i + k] for i in range(0, v, k)] for w in W]
assert new['blocks'] == o1['blocks']; A, O = G(new['weeks']), G(old['weeks']); at = {tuple(sorted(tuple(sorted(g)) for g in w)): w for w in O[:r]}; mp = {}
for w in A:
    q = at[tuple(sorted(tuple(sorted(g)) for g in w))]
    for l, g in enumerate(q):
        l2 = [sorted(x) for x in w].index(sorted(g)); assert mp.setdefault(l, l2) == l2, 'lanes changed by more than names'
R = [[None] * n for _ in O[r:]]
for i, w in enumerate(O[r:]):
    for l in range(n): R[i][mp[l]] = w[l]
best = None
for cap in (1, 2):
    try: W = x2write.positions(A + R, r, k, v, cap)[0]; break
    except AssertionError: pass
d = dict(old); d['weeks'] = [[x for g in w for x in g] for w in W]; m, mo = measure(d), measure(old); P = range(1, v + 1)
d['lane_counts'] = {str(p): [sum(p in w[l] for w in W) for l in range(n)] for p in P}; d['position_counts'] = {str(p): [sum(g[q] == p for w in W for g in w) for q in range(k)] for p in P}
from itertools import combinations
c = {x: 0 for x in combinations(P, 2)}; ps = []
for w in W:
    for g in w:
        for x in combinations(sorted(g), 2): c[x] += 1
    ps.append(max(c.values()) - min(c.values()))
d['prefix_spread'] = ps; d['method'] = old['method'].rstrip() + ' ' + NOTE + '.'
h, t = (LIB / f'{x2}.toml').read_text().split('[schedule]', 1); s = H / x2.replace('/', '_')
h = h.rstrip('\n')
s.with_suffix('.json').write_text(json.dumps(d, indent=1) + '\n'); s.with_suffix('.toml').write_text(h + f'\n# {NOTE}.\n[schedule]' + t.split('weeks = [')[0] + 'weeks = [\n' + ''.join(f'  {json.dumps(w)},\n' for w in d['weeks']) + ']\n')
print(x2, better(m, mo), {q: (mo[q], m[q]) for q in m if m[q] != mo[q]})
