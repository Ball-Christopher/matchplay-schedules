"""Exact best takeover balance when a draw's groups (and bowling orders) are kept:
every lane layout (block 1 fixed, every bowler on distinct pairs, so B <= M)
times every block order.  Independent of full.cpp; for B <= 8.

    python3 exact_fixed.py ID ...      -> best (succ_max, succ_sum) with those groups
"""
import itertools, json, sys
import numpy as np
from pathlib import Path
Q = Path(__file__).resolve().parents[2] / "qualifying"
S = {s['id']: s for s in json.load(open(Q / "schemes.json"))['schemes']}

def layouts(G, M, B):
    used = {x: {g} for g, pr in enumerate(G[0]) for x in pr}
    lay = [list(range(M))] + [None] * (B - 1)
    def place(b, g, row, taken):
        if b == B: yield [r[:] for r in lay]; return
        if g == M:
            lay[b] = row[:]; yield from place(b + 1, 0, [None] * M, set()); return
        for p in range(M):
            if p in taken or any(p in used[x] for x in G[b][g]): continue
            for x in G[b][g]: used[x].add(p)
            row[g] = p
            yield from place(b, g + 1, row, taken | {p})
            for x in G[b][g]: used[x].discard(p)
    yield from place(1, 0, [None] * M, set())

def best(id, cap=None, with_draw=False):
    """Best (succ_max, succ_sum) over layouts x block orders; None if more than cap layouts.
    with_draw: also return one best draw (0-based, blocks in their new order)."""
    s = S[id]; M, K, B = s['M'], s['K'], s['B']; N = M * K
    G = [[pr for pr in b] for b in s['draw']]
    if cap is not None:
        n = 0
        for _ in layouts(G, M, B):
            n += 1
            if n > cap: return None
    perms = np.array(list(itertools.permutations(range(B))))      # perms[i][b] = position of block b
    out = None; bd = None
    for lay in layouts(G, M, B):
        # for each pair p, the bowlers there in each block
        on = [[None] * M for _ in range(B)]
        for b in range(B):
            for g, p in enumerate(lay[b]): on[b][p] = G[b][g]
        diff = {}   # couple (a<c) -> list of (block of a, block of c) on a shared pair
        for p in range(M):
            for t in range(B):
                for u in range(B):
                    if t == u: continue
                    for a in on[t][p]:
                        for c in on[u][p]:
                            if a < c: diff.setdefault((a, c), []).append((t, u))
        tot = np.zeros((len(perms), len(diff)), int)
        for j, lst in enumerate(diff.values()):
            for t, u in lst:     # +1 when c bowls there later than a (c takes over from a)
                tot[:, j] += np.sign(perms[:, u] - perms[:, t])
        a = np.abs(tot); key = a.max(1) * 10**6 + a.sum(1)
        i = int(key.argmin()); k = int(key[i]); r = (k // 10**6, k % 10**6)
        if out is None or r < out:
            out = r
            d = [None] * B
            for b in range(B): d[perms[i][b]] = [[x - 1 for x in on[b][p]] for p in range(M)]
            bd = d
    return (out, bd) if with_draw else out

if __name__ == "__main__":
    if sys.argv[1] == "--json":          # one id, capped, with its draw (used by run_all.py)
        r = best(sys.argv[2], cap=50, with_draw=True)
        print(json.dumps(None if r is None else {"key": r[0], "draw": r[1]}))
    else:
        for id in sys.argv[1:]: print(id, best(id))
