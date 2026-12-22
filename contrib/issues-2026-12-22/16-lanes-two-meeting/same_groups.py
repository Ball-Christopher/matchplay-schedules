"""Is each round of NEW a renaming of the same round of OLD? Backtracking on bowlers. python3 same_groups.py NEW OLD"""
import json, sys
from collections import Counter
def rounds(f):
    d = json.load(open(f)); t = 0
    for b in d['blocks']:
        yield d['players'], [[frozenset(g) for e in w if e for g in (e['wrapped'] if isinstance(e, dict) else [e])] for w in d['weeks'][t:t + b]]; t += b
def iso(v, A, B):
    size = lambda R: {frozenset(c): (len(g), t) for t, w in enumerate(R) for g in w for c in [(a, b) for a in g for b in g if a < b]}
    a, b = size(A), size(B); wk, f = {}, {}
    def go(p):
        if p > v: return Counter(frozenset(f[x] for x in g) for w in A for g in w) == Counter(g for w in B for g in w)
        for q in range(1, v + 1):
            if q in f.values(): continue
            new = {}; ok = True
            for r in range(1, p):
                (s, t), (z, u) = a[frozenset((p, r))], b[frozenset((q, f[r]))]; k = wk.get(t, new.get(t))
                if s != z or (k is not None and k != u) or (k is None and (u in wk.values() or u in new.values())): ok = False; break
                new[t] = u if k is None else k
            if not ok: continue
            add = [t for t in new if t not in wk]; wk.update(new); f[p] = q
            if go(p + 1): return True
            del f[p]
            for t in add: del wk[t]
        return False
    return go(1)
for i, ((v, A), (_, B)) in enumerate(zip(rounds(sys.argv[1]), rounds(sys.argv[2])), 1): print(sys.argv[1], 'round', i, 'same groups up to renaming:', iso(v, A, B))
