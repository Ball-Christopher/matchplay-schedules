"""Groups + lanes -> library files. usage: finish.py weeks.json lanes.txt L out_asym.json out_hybrid.json method
lanes.txt: one line per played week: week index, then the cell of each group. Lane pairs are renumbered to shorten walks."""
import json, sys, random
from itertools import combinations
sys.dont_write_bytecode = True; sys.path.insert(0, '../../../tools')
from positions import assign
W = json.load(open(sys.argv[1])); L = int(sys.argv[3]); cells = []
for line in open(sys.argv[2]):
    w, *l = map(int, line.split()); row = [[] for _ in range(L)]
    for g, x in zip(W[w], l): row[x].append(sorted(g))
    cells.append(row)
at = [{p: l for l, c in enumerate(r) for g in c for p in g} for r in cells]
F = [[sum(at[t][p] == a and at[t + 1][p] == b or at[t][p] == b and at[t + 1][p] == a for t in range(12) for p in range(1, 39)) for b in range(L)] for a in range(L)]
cost = lambda q: sum(F[a][b] * abs(q[a] - q[b]) for a in range(L) for b in range(a))
random.seed(1); best = (10**9,)
for _ in range(200):
    q = list(range(L)); random.shuffle(q); c = cost(q); go = True
    while go:
        go = False
        for a, b in combinations(range(L), 2):
            q[a], q[b] = q[b], q[a]; d = cost(q)
            if d < c: c = d; go = True
            else: q[a], q[b] = q[b], q[a]
    best = min(best, (c, q))
q = best[1]; new = []
for r in cells:
    n = [None] * L
    for l, c in enumerate(r): n[q[l]] = c
    new.append(n)
cells = new
def order(weeks, k):   # weeks: list of dict lane -> group
    o = assign([list(w.values()) for w in weeks], k); return [dict(zip(w, map(list, r))) for w, r in zip(weeks, o)]
phys = [{l: sorted(p for g in c for p in g) for l, c in enumerate(r) if c} for r in cells]
p4 = order([{l: g for l, g in w.items() if len(g) == 4} for w in phys], 4); p2 = order([{l: g for l, g in w.items() if len(g) == 2} for w in phys], 2)
weeks = []; off = 0
for r, a, b in zip(cells, p4, p2):
    o = {**a, **b}; weeks.append([{'lane': l + 1, 'group': o[l], 'scored': sorted(list(e) for g in r[l] for e in combinations(g, 2))} for l in sorted(o)])
seen = lambda p, l: sum(p in w.get(l, []) for w in phys)
off = sum(any(not 13 // L <= seen(p, l) <= -(-13 // L) for l in range(L)) for p in range(1, 39))
def dump(d, f):
    head = [json.dumps(k) + ': ' + json.dumps(v) for k, v in d.items() if k != 'weeks']
    open(f, 'w').write('{\n ' + ',\n '.join(head + ['"weeks": [\n' + ',\n'.join('  ' + json.dumps(w) for w in d['weeks']) + '\n ]']) + '\n}\n')
dump({'players': 38, 'weeks_count': 13, 'lane_pairs': L, 'mix_1_2_3': [1, 0, 12], 'lane_bowlers_off': off, 'method': sys.argv[6], 'weeks': weeks}, sys.argv[4])
d2 = [[g for c in r if c for g in c if len(g) == 2] for r in cells]; f4 = [[g for c in r if c for g in c if len(g) == 4] for r in cells]
i2, i4 = iter(sum(assign(d2, 2), [])), iter(sum(assign(f4, 4), []))
q2 = {tuple(sorted(g)): list(g) for g in i2}; q4 = {tuple(sorted(g)): list(g) for g in i4}; hyb = []
for r in cells:
    row = []
    for c in r:
        g = [(q2 if len(x) == 2 else q4)[tuple(x)] for x in c]; row.append(None if not g else g[0] if len(g) == 1 else {'wrapped': g})
    hyb.append(row)
dump({'players': 38, 'lane_pairs': L, 'mix_2_3_4': [1, 0, 12], 'lane_bowlers_off': off, 'wrapped_lanes': sum(isinstance(e, dict) for w in hyb for e in w), 'method': sys.argv[6], 'weeks': hyb}, sys.argv[5])
print('off', off, 'walk', best[0])
