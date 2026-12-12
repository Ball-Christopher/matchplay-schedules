"""Exhaustive: regular hybrid for 14 bowlers in 6 weeks. The only mix that counts out is 1/3/2 (2-/3-/4-way nights):
7 foursomes, every bowler in two. No couple repeats, so foursomes are the vertices and bowlers the edges of a simple
4-regular graph on 7 vertices: the complement of C7 or of C3+C4. Foursomes in one week are disjoint, i.e. cliques of
that complement. For every split of the 7 foursomes into weeks (up to graph automorphism; weeks are interchangeable),
SAT decides the trios and pairs."""
from itertools import combinations, permutations
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
import sys
def splits(items, ok, k):
    """partitions of items into at most k cells, each cell pairwise ok"""
    def rec(i, cells):
        if i == len(items): yield [tuple(c) for c in cells]; return
        x = items[i]
        for c in cells:
            if all(ok(x, y) for y in c): c.append(x); yield from rec(i + 1, cells); c.pop()
        if len(cells) < k: cells.append([x]); yield from rec(i + 1, cells); cells.pop()
    yield from rec(0, [])
def decide(quads, weeks, v=14, R=6, a2=1):
    used = {e for q in quads for e in combinations(q, 2)}; n = 0; cl = []; cover = {e: [] for e in combinations(range(v), 2) if e not in used}
    pairnight = {p: [] for p in range(v)}
    for w in range(R):
        busy = {p for q in (weeks[w] if w < len(weeks) else ()) for p in quads[q]}; free = [p for p in range(v) if p not in busy]
        at = {p: [] for p in free}
        for k in (2, 3):
            for b in combinations(free, k):
                es = list(combinations(b, 2))
                if any(e in used for e in es): continue
                n += 1
                for e in es: cover[e].append(n)
                for p in b: at[p].append(n)
                if k == 2:
                    for p in b: pairnight[p].append(n)
        cl += list(at.values())
    cl = [(c, 1) for c in cl + list(cover.values())] + [(c, a2) for c in pairnight.values()]
    if any(len(c) < b for c, b in cl): return False
    s = Cadical153(); top = n
    for c, b in cl:
        if not b:
            for x in c: s.add_clause([-x])
            continue
        e = CardEnc.equals(lits=c, bound=b, top_id=top, encoding=EncType.seqcounter if len(c) > 5 or b > 1 else EncType.pairwise)
        top = max(top, e.nv)
        for x in e.clauses: s.add_clause(x)
    r = s.solve(); m = s.get_model() if r else None; s.delete(); return m if r else False
# positive controls: the published hybrids must come back SAT when only their foursomes are kept
import json, os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'hybrid', 'files')
for f, a2 in (('v12_2-3-1', 2), ('v14_7-0-2_mixed', 7), ('v16_0-3-3_mixed', 0)):
    d = json.load(open(f'{F}/{f}.json')); quads, weeks = [], []
    for wk in d['weeks']:
        q = [tuple(sorted(p - 1 for p in g)) for g in wk if isinstance(g, list) and len(g) == 4]
        weeks.append(tuple(range(len(quads), len(quads) + len(q)))); quads += q
    r = decide(quads, weeks, d['players'], len(weeks), a2); print('control', f, 'SAT' if r else 'UNSAT'); assert r
for name, comp in (('C7', [(i, (i + 1) % 7) for i in range(7)]), ('C3+C4', [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (5, 6), (3, 6)])):
    C = {frozenset(e) for e in comp}; pts = [e for e in combinations(range(7), 2) if frozenset(e) not in C]; assert len(pts) == 14
    quads = [tuple(i for i, e in enumerate(pts) if q in e) for q in range(7)]
    aut = [p for p in permutations(range(7)) if all(frozenset((p[a], p[b])) in C for a, b in comp)]
    seen = set(); tested = sat = 0
    for s in splits(range(7), lambda a, b: frozenset((a, b)) in C, 6):
        key = min(tuple(sorted(tuple(sorted(p[x] for x in c)) for c in s)) for p in aut)
        if key in seen: continue
        seen.add(key); tested += 1; r = decide(quads, s); sat += bool(r)
        print(name, s, 'SAT' if r else 'UNSAT', flush=True)
    print(name, 'automorphisms', len(aut), 'splits', tested, 'feasible', sat, flush=True)
