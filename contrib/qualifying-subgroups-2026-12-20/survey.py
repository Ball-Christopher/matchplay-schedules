import json, sys
from itertools import combinations
from math import comb
from collections import defaultdict
S = json.load(open('/Users/chris/Documents/projects/League/schedules/qualifying/schemes.json'))['schemes']
rows = []
for s in S:
    d, M, K, B = s['draw'], s['M'], s['K'], s['B']
    n = M * K
    # bowler ids may be 0- or 1-based
    ids = sorted({x for blk in d for pr in blk for x in pr}); idx = {x: i for i, x in enumerate(ids)}
    pairs = [set() for _ in range(n)]
    par = list(range(n))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for blk in d:
        for p, pr in enumerate(blk):
            for x in pr: pairs[idx[x]].add(p)
            for a, b in combinations(pr, 2): par[f(idx[a])] = f(idx[b])
    comps = defaultdict(int)
    for i in range(n): comps[f(i)] += 1
    # pair co-visits
    co = {e: 0 for e in combinations(range(M), 2)}
    for P in pairs:
        for e in combinations(sorted(P), 2): co[e] += 1
    cov = list(co.values())
    # half split: bowlers confined to one side of a split of the pairs into two halves
    best = (0, None)
    if M >= 4:
        h = M // 2
        for S1 in combinations(range(M), h):
            S1 = set(S1)
            c = sum(1 for P in pairs if P <= S1 or not (P & S1))
            if c > best[0]: best = (c, sorted(S1))
        # expected under random distinct pair sets (B <= M, each bowler's pairs a random B-set)
        bb = min(B, M)
        exp = n * (comb(h, bb) + comb(M - h, bb)) / comb(M, bb) if bb <= M else 0
    else:
        exp = 0
    rows.append((s['id'], M, K, B, len(comps), sorted(comps.values()), min(cov) if cov else None, max(cov) if cov else None, best[0], round(exp, 1), n))
json.dump(rows, open('survey.json', 'w'))
print("draws with the meeting graph split into separate groups:")
for r in rows:
    if r[4] > 1 and r[3] > 1: print(" ", r[0], "groups", r[5])
print("\ndraws where some two pairs are never visited by the same bowler (B>=2):")
z = [r for r in rows if r[3] >= 2 and r[6] == 0]
print(" ", len(z), [r[0] for r in z][:60])
print("\nhalf-split: bowlers confined to one half of the pairs, worst 25 by ratio to random:")
h = sorted([r for r in rows if r[1] >= 4 and r[3] >= 2], key=lambda r: -(r[8] / max(r[9], 0.5)))
for r in h[:25]: print(f"  {r[0]:12s} confined {r[8]}/{r[10]}  random ~{r[9]}  covisit min/max {r[6]}/{r[7]}")
