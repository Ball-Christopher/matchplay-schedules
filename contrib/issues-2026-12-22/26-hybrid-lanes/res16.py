"""Independent check of the 16-bowler case: for each 16_4 configuration, can its groups be split into 7 weeks at all (any lanes)?
Plain backtracking, no solver: list every week (partition of the 16 bowlers into groups), then exact cover of the 40 groups by 7 weeks."""
import json, itertools, sys
C = json.load(open('tmp/conf16.json')); sys.setrecursionlimit(10000)
for n, F in enumerate(C):
    met = {p for b in F for p in itertools.combinations(sorted(b), 2)}
    B = [tuple(b) for b in F] + [p for p in itertools.combinations(range(16), 2) if p not in met]
    M = [sum(1 << p for p in b) for b in B]; by = [[i for i, b in enumerate(B) if p in b] for p in range(16)]; W = []
    def rec(c, u):
        if c == 65535: W.append(u); return
        p = next(p for p in range(16) if not c >> p & 1)
        for i in by[p]:
            if not M[i] & c: rec(c | M[i], u | 1 << i)
    rec(0, 0); at = [[w for w in W if w >> i & 1] for i in range(40)]; ALL = (1 << 40) - 1; nodes = 0
    def cover(u, k):
        global nodes; nodes += 1
        if u == ALL: return k == 7
        if nodes > 3000000: return None
        best = min((i for i in range(40) if not u >> i & 1), key=lambda i: sum(1 for w in at[i] if not w & u))
        for w in at[best]:
            if not w & u:
                r = cover(u | w, k + 1)
                if r is not False: return r
        return False
    print(n, 'weeks', len(W), 'splits into 7 weeks:', cover(0, 0), 'nodes', nodes, flush=True)
