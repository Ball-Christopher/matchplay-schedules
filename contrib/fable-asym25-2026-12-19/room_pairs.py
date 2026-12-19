"""Ring of ten with two Room-square layers (the 10/15 split).

R = ring Z_9 plus a centre (player 9).  Week w has the five circle-method pairs
{centre, w}, {w+d, w-d}.  Each of the other 15 players (A) must meet the ten R
players once, so in the clean version each A owns a perfect matching of R with
its five edges in five different weeks (a 'rainbow' matching), and sits with
that R pair in that week.  Each R player needs one pair night and one trio
night, so five R pairs (E0, a rainbow matching) play alone as the weekly pair
and five (E1, another rainbow matching) take one A as a triangle.  Every other R pair
takes two A's as a full foursome.

Template tested here: the A's split 8 + 7 so that two A's of the same side
never share an R pair.  Then side one is a one-factorisation G of K10 orthogonal
to the circle one with E0 removed, and side two is another, G', with E0 and E1
removed: two Room squares of side 9 sharing a row.  Everything left is small:
each week the idle A's (5 to 8 of them) form the remaining groups.

For every (E0, G, G', E1) we maximise distinct couples exactly with CP-SAT.

uv run --with ortools python room_pairs.py [outprefix [E0 class 0..4]]
"""
import itertools, sys, json
from ortools.sat.python import cp_model
INF = 9
E = lambda a, b: (min(a, b), max(a, b))
K = lambda g: [E(a, b) for a, b in itertools.combinations(g, 2)]
def week(x, y):
    if y == INF: return x
    if x == INF: return y
    return ((x + y) * 5) % 9
edges = [(x, y) for x in range(10) for y in range(x + 1, 10)]
eid = {e: i for i, e in enumerate(edges)}
rm = []
def rec(rem, used, cur):
    if not rem: rm.append(tuple(cur)); return
    x = rem[0]
    for y in rem[1:]:
        w = week(x, y)
        if not used >> w & 1: rec([z for z in rem[1:] if z != y], used | 1 << w, cur + [(x, y)])
rec(list(range(10)), 0, [])
masks = [sum(1 << eid[e] for e in m) for m in rm]
weeks_of = [frozenset(week(*e) for e in m) for m in rm]
byedge = {e: [i for i, m in enumerate(rm) if e in m] for e in edges}
FULL = (1 << 45) - 1
def mates(cov, cur, out):
    if cov == FULL: out.append(tuple(cur)); return
    best = None
    for e in edges:
        if cov >> eid[e] & 1: continue
        opts = [i for i in byedge[e] if not masks[i] & cov]
        if best is None or len(opts) < len(best): best = opts
        if not opts: return
    for i in best: mates(cov | masks[i], cur + [i], out)
def img(m, u, t):
    f = lambda x: x if x == INF else (u * x + t) % 9
    return tuple(sorted(tuple(sorted((f(a), f(b)))) for a, b in m))
GRP = [(u, t) for u in (1, 2, 4, 5, 7, 8) for t in range(9)]
reps = sorted({min(img(m, u, t) for u, t in GRP) for m in rm})

def shapes4(g):
    out = [("k4", K(g))]
    out += [("diamond", [e for e in K(g) if e != m]) for m in K(g)]
    out += [("star", [E(c, q) for q in g if q != c]) for c in g]
    out += [("paw", [E(c, p)] + K([q for q in g if q != p])) for c in g for p in g if p != c]
    return out
def shapes3(g):
    return [("triangle", K(g))] + [("path", [E(c, q) for q in g if q != c]) for c in g]

def solve(e0, G, Gp, e1, want=None):
    """Players: R = 0..9, side one = 10..17 (G minus e0), side two = 18..24."""
    A1 = [i for i in G if i != e0]; A2 = [i for i in Gp if i not in (e0, e1)]
    name = {("1", m): 10 + k for k, m in enumerate(A1)}; name.update({("2", m): 18 + k for k, m in enumerate(A2)})
    cell = {}                                   # edge -> list of A players
    for m in A1:
        for e in rm[m]: cell.setdefault(e, []).append(name["1", m])
    for m in A2:
        for e in rm[m]: cell.setdefault(e, []).append(name["2", m])
    M = cp_model.CpModel()
    cover = {}; deg = {(p, d): [] for p in range(10, 25) for d in (1, 2)}; info = []
    def add(w, g, edges_):
        v = M.NewBoolVar(""); info.append((v, w, tuple(g), tuple(edges_)))
        d = dict.fromkeys(g, 0)
        for a, b in edges_:
            d[a] += 1; d[b] += 1
            if a >= 10 and b >= 10: cover.setdefault(E(a, b), []).append(v)
        for p, k in d.items():
            if p >= 10 and k < 3: deg[p, k].append(v)
        return v
    fixed = []
    for w in range(9):
        busy = set()
        for e in edges:
            if week(*e) != w: continue
            a = cell.get(e, []); busy |= set(a); g = list(e) + a
            if len(a) == 0: fixed.append((w, g, K(g)))
            elif len(a) == 1:
                v = add(w, g, K(g)); M.Add(v == 1)
            else:
                opts = [add(w, g, K(g)), add(w, g, [x for x in K(g) if x != E(*a)])]
                M.AddExactlyOne(opts)
        idle = [p for p in range(10, 25) if p not in busy]
        opts = []
        def four(g):
            return [add(w, g, es) for _, es in shapes4(g)]
        def trio(g):
            return [add(w, g, es) for _, es in shapes3(g)]
        def pair(g):
            return [add(w, g, [E(*g)])]
        if len(idle) == 8:
            splits = [((idle[0],) + g1, four, four) for g1 in itertools.combinations(idle[1:], 3)]
        elif len(idle) == 7:
            splits = [(g1, trio, four) for g1 in itertools.combinations(idle, 3)]
        elif len(idle) == 6:
            splits = [(g1, pair, four) for g1 in itertools.combinations(idle, 2)]
        else:
            assert len(idle) == 5, idle
            splits = [(g1, pair, trio) for g1 in itertools.combinations(idle, 2)]
        for g1, f1, f2 in splits:
            g2 = tuple(p for p in idle if p not in g1)
            s = M.NewBoolVar(""); opts.append(s)
            M.Add(sum(f1(g1)) == s); M.Add(sum(f2(g2)) == s)
        M.AddExactlyOne(opts)
    for k, vs in deg.items(): M.AddExactlyOne(vs)
    ys = []
    for a, b in itertools.combinations(range(10, 25), 2):
        y = M.NewBoolVar(""); ys.append(y)
        vs = cover.get((a, b), [])
        if vs: M.AddBoolOr(vs).OnlyEnforceIf(y)
        else: M.Add(y == 0)
    M.Maximize(sum(ys))
    S = cp_model.CpSolver(); S.parameters.num_workers = 1; S.parameters.max_time_in_seconds = 20
    st = S.Solve(M)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None, None, S.StatusName(st)
    score = 195 + int(S.ObjectiveValue())
    wk = [[] for _ in range(9)]
    for w, g, es in fixed: wk[w].append({"group": [p + 1 for p in g], "scored": [[a + 1, b + 1] for a, b in es]})
    for v, w, g, es in info:
        if S.Value(v): wk[w].append({"group": [p + 1 for p in g], "scored": [[a + 1, b + 1] for a, b in es]})
    return score, wk, S.StatusName(st)

if __name__ == "__main__":
    pre = sys.argv[1] if len(sys.argv) > 1 else "room"
    best = 0; hist = {}; ncand = 0
    only = int(sys.argv[2]) if len(sys.argv) > 2 else None
    for ri, r in enumerate(reps):
        if only is not None and ri != only: continue
        e0 = rm.index(r); ms = []
        mates(masks[e0], [e0], ms)
        for G in ms:
            fac_of = {e: i for i in G for e in rm[i]}
            for Gp in ms:
                for e1 in Gp:
                    if e1 == e0: continue
                    if len({fac_of[e] for e in rm[e1]}) < 5: continue      # five different A's take the triangles
                    # shared couples between the sides
                    sh = {}
                    for i in Gp:
                        if i in (e0, e1): continue
                        for e in rm[i]:
                            sh[(fac_of[e], i)] = sh.get((fac_of[e], i), 0) + 1
                    dbl = sum(c - 1 for c in sh.values())
                    ncand += 1
                    if dbl > 3: hist["skip"] = hist.get("skip", 0) + 1; continue
                    score, wk, st = solve(e0, G, Gp, e1)
                    hist[score] = hist.get(score, 0) + 1
                    if score and score > best:
                        best = score; json.dump(wk, open(f"{pre}_{score}.json", "w"))
                        print("new best", score, "doubles", dbl, st, flush=True)
        print("E0", r, "mates", len(ms), "candidates so far", ncand, hist, flush=True)
    print("best", best, hist)
