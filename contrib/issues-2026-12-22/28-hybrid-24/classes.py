"""usage: classes.py cfgname solfile...  Splits seasons into isomorphism classes (weeks ignored, then weeks kept); writes one of each to seasons/."""
import sys, json, os, collections, itertools, layout, pynauty
def blocks(name, path):
    d = json.load(open(f'cfgs/{name}.json')); G = layout.close([tuple(g) for g in d['gens']]); L = open(path).read().split('\n'); n = len(d['reps']); seen = set()
    for i in range(0, len(L) - n + 1, n):
        k = hash(tuple(L[i:i + n]))
        if k in seen: continue
        seen.add(k)
        weeks = {}
        for w, l in zip(d['reps'], L[i:i + n]):
            gs = [list(map(int, b.split())) for b in l.split('|') if b.strip()]
            for g in G: weeks.setdefault(g[w], set()).update(frozenset(g[p] for p in b) for b in gs)
        yield [sorted(sorted(p + 1 for p in b) for b in weeks[w]) for w in sorted(weeks)]
def check(W):
    c = collections.Counter(q for w in W for g in w for q in itertools.combinations(g, 2)); assert len(c) == 276 and set(c.values()) == {1}
    for w in W: assert sorted(p for g in w for p in g) == list(range(1, 25))
    for p in range(1, 25): assert sorted(len(g) for w in W for g in w if p in g) == [2, 3, 3, 4, 4, 4, 4, 4, 4]
def graph(W, wk=True):
    B = [(i, b) for i, w in enumerate(W) for b in w]; n = 24 + len(B) + (len(W) if wk else 0); adj = {}
    for k, (i, b) in enumerate(B): adj[24 + k] = [p - 1 for p in b] + ([24 + len(B) + i] if wk else [])
    return pynauty.Graph(n, adjacency_dict=adj, vertex_coloring=[set(range(24)), set(range(24, 24 + len(B)))] + ([set(range(24 + len(B), n))] if wk else []))
cert = pynauty.certificate
def autos(g): a = pynauty.autgrp(g); return round(a[1] * 10 ** a[2])
if __name__ == '__main__':
    name = sys.argv[1]; cl = []
    for path in sys.argv[2:]:
        n = 0
        for W in blocks(name, path):
            n += 1; check(W); g = graph(W); h = cert(g)
            for c in cl:
                if c[0] == h: c[3] += 1; break
            else: cl.append([h, g, W, 1])
        print(path, n, 'seasons, all valid')
    os.makedirs('seasons', exist_ok=True); u = []
    for i, (h, g, W, n) in enumerate(cl):
        b = graph(W, False); h = cert(b); k = u.index(h) if h in u else len(u)
        if k == len(u): u.append(h)
        json.dump({'weeks': W, 'layout': name}, open(f'seasons/{name}_{i}.json', 'w'))
        print(i, 'copies', n, 'symmetries', autos(g), 'groups class', k, 'symmetries of the groups alone', autos(b), 'group counts by week', [''.join(str(sum(len(g) == s for g in w)) + '/' for s in (2, 3, 4))[:-1] for w in W])
