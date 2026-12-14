"""How many lane layouts do a draw's groups allow?  Block 1 is fixed (renaming
pairs is a symmetry); every bowler must be on B distinct pairs (B <= M).
Counts placements, with block order ignored, up to a cap."""
import json, sys
S = {s['id']: s for s in json.load(open('../../qualifying/schemes.json'))['schemes']}
def count(id, cap=10**6):
    s = S[id]; M, B = s['M'], s['B']
    G = [[set(pr) for pr in b] for b in s['draw']]
    used = {x: {g} for g, pr in enumerate(G[0]) for x in pr}
    n = 0
    def place(b, g, taken):
        nonlocal n
        if n >= cap: return
        if b == B: n += 1; return
        if g == M: return place(b + 1, 0, set())
        for p in range(M):
            if p in taken or any(p in used[x] for x in G[b][g]): continue
            for x in G[b][g]: used[x].add(p)
            place(b, g + 1, taken | {p})
            for x in G[b][g]: used[x].discard(p)
    place(1, 0, set())
    return n
for id in sys.argv[1:]: print(id, count(id))
