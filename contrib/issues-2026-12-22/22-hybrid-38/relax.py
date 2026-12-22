"""Rewrite near misses of one layout as starts for a layout with less symmetry.
usage: relax.py cfgname nearfile newname word... ; a word is a product of generator numbers, e.g. 1 010 (A4 -> V4: 1 0010)"""
import sys, json, itertools, layout
layout.SLOTS = (20, 9, 10)
name, near, new, *words = sys.argv[1:]
d = json.load(open(f'cfgs/{name}.json')); g = [tuple(x) for x in d['gens']]; G = layout.close(g); N = layout.N
def word(w):
    p = tuple(range(len(g[0])))
    for c in w: p = tuple(p[i] for i in g[int(c)])
    return p
H = [word(w) for w in words]; layout.cfg(new, [h[:N] for h in H], [[x - N for x in h[N:]] for h in H], d['mix'])
reps = json.load(open(f'cfgs/{new}.json'))['reps']; HG = layout.close(H); S = {w: [h for h in HG if h[w] == w] for w in reps}
print(len(G), '->', len(HG), 'base weeks', len(reps))
L = open(near).read().split('\n'); out = []; k = len(d['reps']) + 1
for i in range(0, len(L) - 1, k):
    W = {}
    for w, l in zip(d['reps'], L[i + 1:i + k]):
        for b in l.split('|'):
            b = list(map(int, b.split()))
            if b:
                for h in G: W.setdefault(h[w], set()).add(frozenset(h[p] for p in b))
    out.append(L[i])
    for w in reps:
        left = set(W[w]); r = []
        while left:
            b = min(left, key=sorted); r.append(b); left -= {frozenset(h[p] for p in b) for h in S[w]}
        out.append(' | '.join(' '.join(map(str, sorted(b))) for b in r) + ' |')
open(f's/{new}.start', 'w').write('\n'.join(out) + '\n')
