"""Every measure of a schedule, counted from its weeks alone. Usage: python3 measure.py FILE.json ...  (default: every one-round file)"""
import sys, json
from pathlib import Path
from itertools import combinations
from collections import Counter
LIB = Path(__file__).resolve().parents[3]
def measure(d, blocks=None):
    v, k, W = d['players'], d['group'], d['weeks']; vac = d.get('vacant'); n = v // k; r = len(W)
    P = [p for p in range(1, v + 1) if p != vac]; G = [[[x for x in w[i:i + k] if x != vac] for i in range(0, v, k)] for w in W]
    pos = [{x: l for l, g in enumerate(w) for x in g} for w in G]; met = [{c for g in w for c in combinations(sorted(g), 2)} for w in G]
    C = Counter({c: 0 for c in combinations(P, 2)}); L = {p: [0] * n for p in P}; Q = {p: [0] * k for p in P}
    sp, gap, pg = [], [], []
    for t in range(r):
        for c in met[t]: C[c] += 1
        sp.append(max(C.values()) - min(C.values()))
        for p in P: L[p][pos[t][p]] += 1
        gap += [max(L[p]) - min(L[p]) for p in P]
        for l in range(n):
            for q in range(k):
                x = W[t][l * k + q]
                if x != vac: Q[x][q] += 1
        pg.append(max(max(q) - min(q) for q in Q.values()))
    lo, hi = r // n, -(-r // n); m = {}
    m['season'] = sum(max(0, c - hi) + max(0, lo - c) for p in P for c in L[p]); m['bowlers_off'] = sum(max(L[p]) > hi or min(L[p]) < lo for p in P)
    m['spread'] = (max(sp), sp.count(max(sp)), sum(sp)); g = max(gap); m['gap'] = (g, gap.count(g)); m['gapsum'] = sum(gap)
    m['stay'] = sum(pos[t][p] == pos[t - 1][p] for t in range(1, r) for p in P); m['consec'] = sum(len(met[t] & met[t - 1]) for t in range(1, r))
    m['walk'] = sum(abs(pos[t][p] - pos[t - 1][p]) for t in range(1, r) for p in P); m['posgap'] = max(pg)
    m['pos_ok'] = all(r // k <= c <= -(-r // k) for q in Q.values() for c in q)
    gs = Counter(tuple(sorted(g)) for w in G for g in w); m['repgroups'] = sum(c - 1 for c in gs.values()); m['meet'] = sorted(set(C.values()))
    b = blocks or d.get('blocks')
    if b:
        ex = rep = i = 0
        for x in b:
            c = Counter(e for s in met[i:i + x] for e in s); rep += sum(y - 1 for y in c.values())
            for p in P:
                u = Counter(pos[t][p] for t in range(i, i + x)); ex += sum(max(0, u[l] - -(-x // n)) + max(0, x // n - u[l]) for l in range(n))
            i += x
        assert i == r; m['patt'] = ex; m['pattrep'] = rep; m['blocks'] = b
    # vacancy: visits of the empty slot
    if vac: m['vac'] = [sum(vac in w[l * k:l * k + k] for w in W) for l in range(n)]
    m['weeks'] = r; m['lanes'] = n; m['bow'] = len(P); return m
if __name__ == '__main__':
    F = [Path(a) for a in sys.argv[1:]] or [p for D in ('3way', '4way') for p in sorted((LIB / D).glob('v*.json')) if 'x2' not in p.name]
    for p in F:
        m = measure(json.loads(p.read_text())); mv = m['bow'] * (m['weeks'] - 1)
        print(f"{p.parent.name}/{p.stem:15} b{m['bow']} L{m['lanes']} W{m['weeks']} season {m['season']} spread {m['spread']} gap {m['gap']} stay {m['stay']} ({100*m['stay']/mv:.1f}%) consec {m['consec']} walk {m['walk']/mv:.2f} posgap {m['posgap']} rep {m['repgroups']}" + (f" patt {m['patt']} clash {m['pattrep']} {m['blocks']}" if 'patt' in m else '') + (f" vac {m['vac']}" if 'vac' in m else ''))
