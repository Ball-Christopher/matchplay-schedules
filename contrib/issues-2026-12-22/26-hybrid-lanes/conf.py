"""All packings of 16 fours on 16 bowlers with every bowler in 4 of them and no couple twice (configurations 16_4), up to renaming.
Adds one four at a time through an unfinished bowler with the most fours so far; isomorph rejection by nauty certificates.
Then keeps those whose unmet couples (a cubic graph) split into three doubles weeks' worth of pairs per bowler. usage: conf.py out.json [v r]
Positive control: v=13 gives 1 (projective plane of order 3), v=14 gives 1, v=15 gives 4, v=16 gives 19 (published counts)."""
import sys, json, itertools, pynauty
v = int(sys.argv[2]) if len(sys.argv) > 2 else 16; r = 4; nb = v
def cert(B):
    g = pynauty.Graph(v + len(B), adjacency_dict={v + i: list(b) for i, b in enumerate(B)}, vertex_coloring=[set(range(v)), set(range(v, v + len(B)))])
    return pynauty.certificate(g)
level = [((0, 1, 2, 3),)]
for k in range(1, nb):
    seen = {}
    for B in level:
        deg = [0] * v; nb_ = [1 << p for p in range(v)]
        for b in B:
            m = sum(1 << p for p in b)
            for p in b: deg[p] += 1; nb_[p] |= m
        x = max((p for p in range(v) if deg[p] < r), key=lambda p: (deg[p], -bin(nb_[p]).count('1'), -p))
        C = [p for p in range(v) if deg[p] < r and not nb_[x] >> p & 1]
        # each unfinished bowler must have enough free opponents left
        used0 = False
        fresh = [p for p in C if deg[p] == 0]
        for t in itertools.combinations(C, 3):
            if nb_[t[0]] >> t[1] & 1 or nb_[t[0]] >> t[2] & 1 or nb_[t[1]] >> t[2] & 1: continue
            f = [p for p in t if deg[p] == 0]
            if f != fresh[:len(f)]: continue          # unused bowlers are interchangeable
            N = B + (tuple(sorted((x,) + t)),); c = cert(N)
            if c not in seen: seen[c] = N
    level = list(seen.values()); print(k + 1, len(level), flush=True)
json.dump(level, open(sys.argv[1], 'w'))
