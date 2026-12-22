"""24 bowlers in 8 weeks (0/1/7) on 7 lane pairs, every possible set of groups. Such a season is six weeks of 6 fours and two of 4 trios + 3 fours.
The six fours weeks are a six-week packing; all of them are saved by packing24-check-2026-12-13 (complete, 25,607 rows, 3,331 classes).
For each, find every pair of mixed weeks that uses exactly the couples left over. Writes the distinct seasons (up to renaming) to r8/."""
import itertools, glob, sys, pynauty
P = '../../packing24-check-2026-12-13/'; sys.path.insert(0, P)
CYC = [(2, 2, 2), (3, 3), (4, 2), (6,)]
def base(t):
    h = set(); s = 0
    for k in CYC[t]:
        for i in range(k): h |= {(s + i, s + i), (s + (i + 1) % k, s + i)}
        s += k
    c = [(i, j) for i in range(6) for j in range(6) if (i, j) not in h]; return [x[0] for x in c], [x[1] for x in c]
def mixed(adj):
    """all weeks of 3 fours + 4 trios made of couples in adj (bitmask per bowler)"""
    K4 = []
    for a in range(24):
        for b in range(a + 1, 24):
            if adj[a] >> b & 1:
                m = adj[a] & adj[b]
                for c in range(b + 1, 24):
                    if m >> c & 1:
                        for d in range(c + 1, 24):
                            if m >> d & 1 and adj[c] >> d & 1: K4.append((a, b, c, d))
    if len(K4) < 6: return []
    out = []
    for f in itertools.combinations(K4, 3):
        if len(set(sum(f, ()))) < 12: continue
        rest = [p for p in range(24) if p not in sum(f, ())]
        def rec(left, cur):
            if not left: out.append(f + tuple(cur)); return
            a = left[0]
            for b, c in itertools.combinations([x for x in left[1:] if adj[a] >> x & 1], 2):
                if adj[b] >> c & 1: rec([x for x in left if x not in (a, b, c)], cur + [(a, b, c)])
        rec(rest, [])
    return out
prs = lambda w: frozenset(frozenset(p) for g in w for p in itertools.combinations(g, 2))
def cert(weeks):
    n = 24; adj = {}; G = []; 
    gi = 24
    for t, w in enumerate(weeks):
        for g in w: G.append((gi, g, t)); gi += 1
    W0 = gi; adj = {i: list(g) + [W0 + t] for i, g, t in G}
    return pynauty.certificate(pynauty.Graph(W0 + 8, adjacency_dict=adj, vertex_coloring=[set(range(24)), set(range(24, W0)), set(range(W0, W0 + 8))]))
def finishes(ws):
    adj = [sum(1 << q for q in range(24) if all(x[p] != x[q] for x in ws)) for p in range(24)]
    assert len(ws) == 6 and all(bin(a).count('1') == 5 for a in adj)
    m = mixed(adj); e = [prs(w) for w in m]
    return [(m[i], m[j]) for i in range(len(m)) for j in range(i) if not e[i] & e[j]]
T = [l.split() for l in open(P + 'out/triples.txt')]; n = hit = 0; seen = {}
for f in sorted(glob.glob(P + 'out/A?.p6')):
    for l in open(f):
        w = l.split(); t = T[int(w[0])]; ws = [*base(int(t[0]))] + [list(map(int, x)) for x in [t[4]] + w[4:]]; n += 1
        for a, b in finishes(ws):
            hit += 1; S = [[tuple(p for p in range(24) if x[p] == c) for c in range(6)] for x in ws] + [list(a), list(b)]; seen.setdefault(cert(S), S)
print('six-week packings', n, 'finishes', hit, 'different seasons', len(seen))
# control: the published season's six fours weeks must be finished by its own mixed weeks
import json
d = json.load(open('../../../hybrid/files/v24_0-1-7_mixed.json')); W = [[tuple(p - 1 for p in g) for g in w if g] for w in d['weeks']]
ws = [[next(i for i, g in enumerate(w) if p in g) for p in range(24)] for w in W if len(w) == 6]
print('control: finishes of the published fours weeks', len(finishes(ws)), 'published season in the list', cert([w for w in W if len(w) == 6] + [w for w in W if len(w) == 7]) in seen)
for i, S in enumerate(seen.values()):
    open(f'r8/s{i}.txt', 'w').write('24 7 8\n' + '\n'.join(f'{len(w)} ' + '  '.join(f'{len(g)} ' + ' '.join(map(str, g)) for g in w) for w in S) + '\n')
