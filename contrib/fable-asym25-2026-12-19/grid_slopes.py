"""Grid skeleton, idea 1: four 'row weeks' made from slope lines of the 5x5 affine plane.

Players are cells (r, c) of a 5x5 grid.  Row week r (r = 1..4) has hole = row r
(pair + triangle) and five full foursomes: the lines of slope m[r] with their
row-r point removed.  The five 'column weeks' have hole = column j (pair + trio)
and are otherwise free.  Exact test: can the column weeks score every remaining
couple exactly once with the 1/1/7 mix?

uv run --with ortools python grid_slopes.py
"""
import itertools, sys
from ortools.sat.python import cp_model

P = lambda r, c: 5 * r + c
E = lambda a, b: (min(a, b), max(a, b))

def run(m, tlimit=120, exact=True):
    used = set()
    for r in range(1, 5):
        for b in range(5):
            line = [P((m[r] * c + b) % 5, c) for c in range(5)]
            four = [p for p in line if p // 5 != r]
            assert len(four) == 4
            for a, b2 in itertools.combinations(four, 2):
                assert E(a, b2) not in used
                used.add(E(a, b2))
    free = {E(a, b) for a, b in itertools.combinations(range(25), 2)} - used
    adj = {p: {q for q in range(25) if q != p and E(p, q) in free} for p in range(25)}
    M = cp_model.CpModel()
    cover = {e: [] for e in free}
    deg = {(p, d): [] for p in range(25) for d in (1, 2)}
    nvar = 0
    def add(week_lists, players, edges):
        nonlocal nvar
        v = M.NewBoolVar(""); nvar += 1
        d = dict.fromkeys(players, 0)
        for a, b in edges:
            cover[E(a, b)].append(v); d[a] += 1; d[b] += 1
        for p, k in d.items():
            assert k >= 1
            if k < 3: deg[p, k].append(v)
            week_lists[p].append(v)
        return v
    # row weeks: only the hole is free
    for r in range(1, 5):
        row = [P(r, c) for c in range(5)]
        opts = []
        for pair in itertools.combinations(row, 2):
            trio = [p for p in row if p not in pair]
            wl = {p: [] for p in row}
            opts.append(add(wl, row, [pair] + list(itertools.combinations(trio, 2))))
        M.AddExactlyOne(opts)
    diam, star, paw = [], [], []
    for j in range(5):
        col = [P(r, j) for r in range(5)]
        wl = {p: [] for p in range(25)}
        pairs, trios, fours = [], [], []
        for pair in itertools.combinations(col, 2):
            pairs.append(add(wl, pair, [pair]))
        for trio in itertools.combinations(col, 3):
            trios.append(add(wl, trio, list(itertools.combinations(trio, 2))))
            for cen in trio:
                trios.append(add(wl, trio, [(cen, q) for q in trio if q != cen]))
        rest = [p for p in range(25) if p % 5 != j]
        for g in itertools.combinations(rest, 4):
            es = [E(a, b) for a, b in itertools.combinations(g, 2)]
            ok = [e in free for e in es]
            if all(ok):
                fours.append(add(wl, g, es))
            for miss in es:                      # diamond
                sc = [e for e in es if e != miss]
                if all(e in free for e in sc):
                    v = add(wl, g, sc); fours.append(v); diam.append(v)
            for cen in g:                        # star
                sc = [E(cen, q) for q in g if q != cen]
                if all(e in free for e in sc):
                    v = add(wl, g, sc); fours.append(v); star.append(v)
                for pend in g:                   # paw: cen-pend, triangle on cen + other two
                    if pend == cen: continue
                    tri = [q for q in g if q != pend]
                    sc = [E(cen, pend)] + [E(a, b) for a, b in itertools.combinations(tri, 2)]
                    if all(e in free for e in sc):
                        v = add(wl, g, sc); fours.append(v); paw.append(v)
        M.AddExactlyOne(pairs); M.AddExactlyOne(trios); M.Add(sum(fours) == 5)
        for p in range(25):
            M.AddExactlyOne(wl[p])
    for e in free:
        M.AddExactlyOne(cover[e])
    for k, vs in deg.items():
        M.Add(sum(vs) == 1)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tlimit; S.parameters.num_workers = 12
    st = S.Solve(M)
    return S.StatusName(st), nvar, S.WallTime()

if __name__ == "__main__":
    seen = set()
    for perm in itertools.permutations([1, 2, 3, 4]):
        m = {r: perm[r - 1] for r in range(1, 5)}
        # symmetry (r,c)->(a r, d c): slope of row a*r becomes a*m/d
        key = min(tuple((a * m[(pow(a, -1, 5) * r) % 5] * pow(d, -1, 5)) % 5 for r in range(1, 5))
                  for a in range(1, 5) for d in range(1, 5))
        if key in seen: continue
        seen.add(key)
        print(perm, run(m), flush=True)
