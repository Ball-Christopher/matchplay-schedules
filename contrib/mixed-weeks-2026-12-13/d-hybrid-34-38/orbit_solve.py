"""Find a regular hybrid with a prescribed cyclic automorphism, by CP-SAT on orbits.

usage: orbit_solve.py v a2-a3-a4 cycles weeks seconds workers seed out.json
       orbit_solve.py --sweep list.txt seconds workers     (lines: v a2-a3-a4 order cycles weeks)
 cycles: lengths of the bowler cycles of the generator g, e.g. 5x6,1x4
 weeks : lengths of the week cycles, e.g. 5x2,1x3 (a week in a cycle of length L is fixed by g^L)
Every week cycle has one base week; its groups are chosen as orbits under <g^L>.
Couples: every orbit of couples is covered exactly once. Mix: every bowler has a2/a3/a4."""
import sys, itertools, json, collections, time
from math import lcm
from ortools.sat.python import cp_model
def lens(s):
    out = []
    for t in s.split(","):
        a, _, k = t.partition("x"); out += [int(a)] * int(k or 1)
    return out
def solve(v, mix, cyc, wks, tl, nw, seed, log=True):
    assert sum(cyc) == v and sum(wks) == sum(mix)
    g = []; orb = []; s = 0
    for o, c in enumerate(cyc): g += [s + (i + 1) % c for i in range(c)]; orb += [o] * c; s += c
    m = lcm(*cyc, *wks); P = [list(range(v))]
    for _ in range(m - 1): P.append([g[x] for x in P[-1]])
    pid = [[-1] * v for _ in range(v)]; psz = []
    for a, b in itertools.combinations(range(v), 2):
        if pid[a][b] >= 0: continue
        S = {(q[a], q[b]) for q in P} | {(q[b], q[a]) for q in P}
        for x, y in S: pid[x][y] = len(psz)
        psz.append(len(S) // 2)
    sizes = [k for k in (2, 3, 4) if mix[k - 2]]
    def cands(L):
        H = [P[i] for i in range(0, m, L)]; H = [list(t) for t in dict.fromkeys(map(tuple, H))]
        seen = set(); res = []; h = len(H)
        # a couple orbit is usable only if a whole number of images fits: each block orbit must give psz/L couples
        for k in sizes:
            for B in itertools.combinations(range(v), k):
                if h == 1:
                    q = [pid[a][b] for a, b in itertools.combinations(B, 2)]
                    if len(set(q)) == len(q) and all(psz[e] == L for e in q): res.append(([B], q))
                    elif all(psz[e] % L == 0 for e in q):
                        c = collections.Counter(q)
                        if all(n * L == psz[e] for e, n in c.items()): res.append(([B], list(c)))
                    continue
                if B in seen: continue
                O = {tuple(sorted(q[x] for x in B)) for q in H}
                if len(O) > 1:
                    seen |= O
                    if len({x for b in O for x in b}) != k * len(O): continue
                c = collections.Counter(pid[e][f] for e, f in itertools.combinations(B, 2))
                if all(n * L * len(O) == psz[q] for q, n in c.items()): res.append((sorted(O), list(c)))
        return res
    C = {L: cands(L) for L in set(wks)}
    M = cp_model.CpModel(); X = []; cover = collections.defaultdict(list); pt = collections.defaultdict(list); cnt = collections.defaultdict(list)
    for w, L in enumerate(wks):
        for O, q in C[L]:
            x = M.NewBoolVar(""); X.append((w, O, x)); k = len(O[0])
            for e in q: cover[e].append(x)
            for b in O:
                for p in b: pt[w, p].append(x)
            for o, n in collections.Counter(orb[p] for b in O for p in b).items(): cnt[o, k].append(n * L * x)
    info = f"blocks { {L: len(c) for L, c in C.items()} } couple orbits {len(psz)}"
    if any(not cover[e] for e in range(len(psz))) or any(not pt[w, p] for w in range(len(wks)) for p in range(v)): return "INFEASIBLE", None, info
    if log: print(info, flush=True)
    for e in range(len(psz)): M.AddExactlyOne(cover[e])
    reps = {}
    for w in range(len(wks)):
        for p in range(v):
            key = (w, tuple(x.Index() for x in pt[w, p]))
            if key not in reps: reps[key] = 1; M.AddExactlyOne(pt[w, p])
    for o in range(len(cyc)):
        for k in (2, 3, 4): M.Add(sum(cnt[o, k]) == mix[k - 2] * cyc[o])
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = nw; S.parameters.random_seed = seed
    st = S.Solve(M); name = S.StatusName(st)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return name, None, info
    W = []
    for w, L in enumerate(wks):
        base = [b for ww, O, x in X if ww == w and S.Value(x) for b in O]
        for i in range(L): W.append([sorted(P[i][x] + 1 for x in b) for b in base])
    c = collections.Counter(e for w in W for b in w for e in itertools.combinations(b, 2))
    assert len(c) == v * (v - 1) // 2 and set(c.values()) == {1}
    return "FOUND", W, info
def save(v, mix, cyc, wks, W, out): json.dump({"players": v, "mix": mix, "weeks": W, "cycles": cyc, "week_cycles": wks}, open(out, "w"))
if __name__ == "__main__":
    if sys.argv[1] == "--sweep":
        tl, nw = float(sys.argv[3]), int(sys.argv[4]); found = set()
        for line in open(sys.argv[2]):
            v, mx, m, c, w = line.split()[:5]
            if (v, mx) in found: continue
            t0 = time.time(); a = int(v), tuple(map(int, mx.split("-"))), lens(c), lens(w)
            st, W, info = solve(*a, tl, nw, 1, False)
            print(v, mx, m, c, w, st, f"{time.time()-t0:.0f}s", info, flush=True)
            if W: save(*a, W, f"raw{v}_{mx}.json"); found.add((v, mx))
        print("SWEEP DONE", flush=True)
    else:
        v = int(sys.argv[1]); mix = tuple(map(int, sys.argv[2].split("-"))); cyc, wks = lens(sys.argv[3]), lens(sys.argv[4])
        st, W, info = solve(v, mix, cyc, wks, float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])); print(st)
        if W: save(v, mix, cyc, wks, W, sys.argv[8])
