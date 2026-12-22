"""usage: expandp.py base.txt raw.json. Expands zpanneal output to full weeks and checks couples, mix and weeks."""
import sys, json, itertools, collections
L = open(sys.argv[1]).read().split('\n'); p, v, f, name = L[0].split(); p, v, f = int(p), int(v), int(f); m = v - f
s = lambda a, k: a if a >= m else a // p * p + (a + k) % p
W = []
for l in L[1:]:
    if not l: continue
    t = [(x[0], list(map(int, x[2:].split(',')))) for x in l.split()[1:]]
    if l[0] == 'B': W += [[[s(a, k) + 1 for a in g] for _, g in t] for k in range(p)]
    else:
        w = []
        for k, g in t: w += [[s(a, i) + 1 for a in g] for i in range(p)] if k == 'T' else [sorted({s(a, i) + 1 for a in g for i in range(p)})]
        W.append(w)
c = collections.Counter(q for w in W for g in w for q in itertools.combinations(sorted(g), 2)); mix = {tuple(sum(len(g) == z for w in W for g in w if a in g) for z in (2, 3, 4)) for a in range(1, v + 1)}
assert all(sorted(a for g in w for a in g) == list(range(1, v + 1)) for w in W) and len(c) == v * (v - 1) // 2 and set(c.values()) == {1} and len(mix) == 1
print(name, len(W), 'weeks, mix', mix); json.dump({'weeks': W, 'symmetry': f'order {p}, {f} fixed bowlers, layout {name}'}, open(sys.argv[2], 'w'))
