"""Ring of nine: a circle-method scaffold on 9 players for all nine weeks.

Players 0..8 are a ring Z_9.  A 'starter' partitions the ring into parts whose
inside pairs use each difference 1..4 exactly once; week w uses the starter
shifted by w, so the 36 ring pairs are met exactly once.  The other 16 players
(9..24) are free: each week they join ring parts or form groups of their own.
Scoring is free inside the two forced profiles (full foursomes, one diamond,
a star or paw, triangles, paths, pairs).

  uv run --with ortools python ring9.py STARTER MODE SECONDS [out.json]
STARTER: pairs  = {1,8}{2,7}{3,6}{4,5}{0}      (classic circle method)
         triple = {0,1,3}{4,8}{2}{5}{6}{7}
         or an explicit list like "1-8,2-7,3-6,4-5,0"
MODE:    exact  = every couple exactly once (feasibility)
         max    = maximise distinct couples (repeats allowed)
"""
import itertools, sys, json
from ortools.sat.python import cp_model
E = lambda a, b: (min(a, b), max(a, b))
K = lambda g: [E(a, b) for a, b in itertools.combinations(g, 2)]
A = list(range(9, 25))
STARTERS = {"pairs": "1-8,2-7,3-6,4-5,0", "triple": "0-1-3,4-8,2,5,6,7"}

def shapes(g):
    """(kind, edges) for every allowed scoring of group g."""
    g = list(g)
    if len(g) == 2: return [("pair", K(g))]
    if len(g) == 3:
        return [("triangle", K(g))] + [("path", [E(c, q) for q in g if q != c]) for c in g]
    out = [("k4", K(g))]
    out += [("diamond", [e for e in K(g) if e != m]) for m in K(g)]
    out += [("star", [E(c, q) for q in g if q != c]) for c in g]
    out += [("paw", [E(c, p)] + K([q for q in g if q != p])) for c in g for p in g if p != c]
    return out

def build(starter, mode):
    parts0 = [tuple(int(x) for x in p.split("-")) for p in STARTERS.get(starter, starter).split(",")]
    assert sorted(x for p in parts0 for x in p) == list(range(9))
    diffs = sorted(min((a - b) % 9, (b - a) % 9) for p in parts0 for a, b in itertools.combinations(p, 2))
    assert diffs == [1, 2, 3, 4], diffs
    M = cp_model.CpModel()
    cover = {E(a, b): [] for a, b in itertools.combinations(range(25), 2)}
    deg = {(p, d): [] for p in range(25) for d in (1, 2)}
    kinds = {}; info = []
    for w in range(9):
        wl = {p: [] for p in range(25)}; size = {2: [], 3: [], 4: []}
        def add(g, kind, edges):
            v = M.NewBoolVar(""); info.append((v, w, tuple(g), tuple(edges)))
            d = dict.fromkeys(g, 0)
            for a, b in edges:
                cover[E(a, b)].append(v); d[a] += 1; d[b] += 1
            for p, k in d.items():
                if k < 3: deg[p, k].append(v)
                wl[p].append(v)
            size[len(g)].append(v); kinds.setdefault(kind, []).append(v)
        def consider(rpart, extra):
            g = list(rpart) + list(extra)
            for kind, edges in shapes(g):
                # ring pairs meet only here, so they must be scored
                if any(E(a, b) not in edges for a, b in itertools.combinations(rpart, 2)): continue
                if kind in ("diamond",):
                    if w != 0 or any(a > 12 for a in extra): continue      # WLOG week 0, labels 9..12
                if kind in ("star", "paw") and any(a > 16 for a in extra): continue   # WLOG labels 9..16
                add(g, kind, edges)
        for p0 in parts0:
            rp = tuple((x + w) % 9 for x in p0)
            for k in range(max(0, 2 - len(rp)), 5 - len(rp)):
                for extra in itertools.combinations(A, k): consider(rp, extra)
        for k in (2, 3, 4):
            for extra in itertools.combinations(A, k): consider((), extra)
        M.Add(sum(size[4]) == 5); M.AddExactlyOne(size[3]); M.AddExactlyOne(size[2])
        for p in range(25): M.AddExactlyOne(wl[p])
    for k, vs in deg.items(): M.AddExactlyOne(vs)
    if mode == "exact":
        for e, vs in cover.items(): M.AddExactlyOne(vs)
        M.AddExactlyOne(kinds["diamond"]); M.Add(sum(kinds["star"]) + sum(kinds["paw"]) == 1)
    else:
        ys = []
        for e, vs in cover.items():
            y = M.NewBoolVar(""); M.AddBoolOr(vs).OnlyEnforceIf(y); ys.append(y)
        M.Maximize(sum(ys))
    return M, info

if __name__ == "__main__":
    starter, mode, t = sys.argv[1], sys.argv[2], float(sys.argv[3])
    out = sys.argv[4] if len(sys.argv) > 4 else f"ring9_{starter}_{mode}.json"
    M, info = build(starter, mode)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = t
    S.parameters.num_workers = int(sys.argv[5]) if len(sys.argv) > 5 else 8
    S.parameters.log_search_progress = True
    st = S.Solve(M)
    print("RESULT", starter, mode, S.StatusName(st), len(info), "vars", round(S.WallTime()), "s",
          S.ObjectiveValue() if mode == "max" and st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else "", flush=True)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        weeks = [[] for _ in range(9)]
        for v, w, g, edges in info:
            if S.Value(v):
                weeks[w].append({"group": [p + 1 for p in g], "scored": [[a + 1, b + 1] for a, b in edges]})
        json.dump(weeks, open(out, "w"))
