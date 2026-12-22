"""Separate check and measures of a season file (either format): measure.py file..."""
import json, sys
from collections import Counter
for f in sys.argv[1:]:
    d = json.load(open(f)); v, L, lam, B, W = d['players'], d['lane_pairs'], d['lambda'], d['blocks'], d['weeks']; T = len(W); assert sum(B) == T
    score = Counter(); share = Counter(); where = []; pos = Counter(); mix = [Counter() for _ in range(v + 1)]; grp = Counter(); shared = 0; per = []; perl = []; st = 0; again = 0; mixr = []
    for b in B:
        r = Counter(); ln = Counter(); rs = Counter(); mr = [Counter() for _ in range(v + 1)]
        for wk in W[st:st + b]:
            assert len(wk) == L; h = {}
            for l, e in enumerate(wk):
                if not e: continue
                if isinstance(e, list): gs = [(e, [(a, c) for i, a in enumerate(e) for c in e[:i]])]
                elif 'wrapped' in e: gs = [(g, [tuple(g)]) for g in e['wrapped']]; shared += 1
                else: gs = [(e['group'], [tuple(c) for c in e['scored']])]; shared += len(e['scored']) == 2 and len({x for c in e['scored'] for x in c}) == 4
                for g, s in gs:
                    grp[frozenset(g)] += 1
                    for i, p in enumerate(g): assert p not in h; h[p] = l; ln[p, l] += 1; pos[p, len(g), i] += 1
                    for a, c in s: assert a in g and c in g; r[frozenset((a, c))] += 1; score[frozenset((a, c))] += 1
                    for p in g: k = sum(p in c for c in s); mix[p][k] += 1; mr[p][k] += 1
                    for i, a in enumerate(g):
                        for c in g[:i]: rs[frozenset((a, c))] += 1
            assert sorted(h) == list(range(1, v + 1)); where.append(h)
        assert max(r.values()) == 1; per.append(sum(max(0, b // L - ln[p, l], ln[p, l] - -(-b // L)) for p in range(1, v + 1) for l in range(L))); again += sum(x > 1 for x in rs.values()); st += b; mixr.append(len({tuple(sorted(m.items())) for m in mr[1:]}) == 1)
    assert len(score) == v * (v - 1) // 2 and set(score.values()) == {lam} and len({tuple(sorted(m.items())) for m in mix[1:]}) == 1
    tot = Counter((p, l) for h in where for p, l in h.items()); lo, hi = T // L, -(-T // L); off = sum(any(not lo <= tot[p, l] <= hi for l in range(L)) for p in range(1, v + 1))
    stay = Counter(p for a, b in zip(where, where[1:]) for p in a if a[p] == b[p]); joins = []; s = 0
    for b in B[:-1]: s += b; joins.append(sum(where[s - 1][p] == where[s][p] for p in range(1, v + 1)))
    sp = max(max(x) - min(x) for p in range(1, v + 1) for k in (2, 3, 4) for x in [[pos[p, k, i] for i in range(k)]])
    print(f"{f.split('/')[-1]}: OK weeks {T} {B} mix {[mix[1][k] for k in (1, 2, 3)]} same mix each round {all(mixr)} lane pairs {L} off {off} | out within rounds {per} | shared {shared} | repeated groups {[sum(c - 1 for g, c in grp.items() if len(g) == k) for k in (2, 3, 4)]} | same lane {sum(stay.values())} (joins {joins}, most for one bowler {max(stay.values(), default=0)}) | walk {sum(abs(a[p] - b[p]) for a, b in zip(where, where[1:]) for p in a) / v / (T - 1):.2f} | positions {sp} | sharing again in a round {again}")
