"""Near-solutions with symmetry, completed without it.

usage: complete.py v a2-a3-a4 cycles weeks total_seconds seconds_per_run seed out.json maxcost free_sizes cp_seconds [moves Tstart Tend]
orbit_anneal.c gives base weeks of low cost. The groups whose size is not in free_sizes (e.g. 2 or 2,3) are kept if they
repeat no couple; CP-SAT then fills every week's other bowlers with groups of the free sizes, with no symmetry, so that
every couple meets once and every bowler has a2/a3/a4."""
import sys, os, json, time, random, itertools, collections, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orbit_anneal import Family, lens, mx
from ortools.sat.python import cp_model
v = int(sys.argv[1]); mix = mx(sys.argv[2]); cyc, wks = lens(sys.argv[3]), lens(sys.argv[4]); tot, per, seed, out = float(sys.argv[5]), sys.argv[6], int(sys.argv[7]), sys.argv[8]
maxc = float(sys.argv[9]); free = [int(x) for x in sys.argv[10].split(",")]; cps = float(sys.argv[11]); extra = sys.argv[12:] or ["1e7", "0.6", "0.2"]
F = Family(v, mix, cyc, wks); assert F.ok, "no template"
rng = random.Random(seed); g = []; s = 0
for c in cyc: g += [s + (i + 1) % c for i in range(c)]; s += c
pw = [list(range(v))]
for _ in range(F.m): pw.append([g[x] for x in pw[-1]])
def develop(tp):
    lines = [f"{v} {F.m} {len(cyc)} " + " ".join(map(str, cyc)), " ".join(map(str, mix)), str(len(F.order))]
    for L, r, _ in tp:
        lines.append(f"{L} {sum(r)}")
        for t, (e, js, k, im) in zip(r, F.BT[L]): lines += [f"{e} {len(js)} " + " ".join(map(str, js))] * t
    o = subprocess.run(["nice", "-n", "10", os.environ.get("ORBIT_EXE", "./orbit_anneal"), per, str(rng.randrange(1 << 30)), *extra, "1", os.environ.get("MU", "2")],
                       input="\n".join(lines), capture_output=True, text=True).stdout.split("\n")
    base = collections.defaultdict(set)
    for l in o[1:]:
        if l:
            w, _, *p = map(int, l.split()); L = F.order[w]
            for t in range(F.m // L): base[w].add(tuple(sorted(pw[L * t][x] for x in p)))
    return float(o[0].split()[1]), [[tuple(sorted(pw[i][x] for x in b)) for b in sorted(base[w])] for w, L in enumerate(F.order) for i in range(L)]
def complete(W):
    keep = [[b for b in w if len(b) not in free] for w in W]
    used = collections.Counter(e for w in keep for b in w for e in itertools.combinations(b, 2))
    if used and max(used.values()) > 1: return "kept groups repeat", None
    n = collections.Counter((p, len(b)) for w in keep for b in w for p in b)
    if any(n[p, k] != mix[k - 2] for p in range(v) for k in (2, 3, 4) if k not in free): return "kept nights uneven", None
    hole = [sorted(set(range(v)) - {p for b in w for p in b}) for w in keep]; M = cp_model.CpModel()
    cov = collections.defaultdict(list); at = collections.defaultdict(list); cnt = collections.defaultdict(list); X = []
    for t, H in enumerate(hole):
        for k in free:
            for B in itertools.combinations(H, k):
                E = list(itertools.combinations(B, 2))
                if any(e in used for e in E): continue
                x = M.NewBoolVar(""); X.append((t, B, x))
                for e in E: cov[e].append(x)
                for p in B: at[t, p].append(x); cnt[p, k].append(x)
    for e in itertools.combinations(range(v), 2):
        if e not in used:
            if not cov[e]: return "couple without a week", None
            M.AddExactlyOne(cov[e])
    for t, H in enumerate(hole):
        for p in H:
            if not at[t, p]: return "bowler without a group", None
            M.AddExactlyOne(at[t, p])
    if len(free) > 1:
        for p in range(v):
            for k in free: M.Add(sum(cnt[p, k]) == mix[k - 2])
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = cps; S.parameters.num_workers = 8; st = S.Solve(M)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return S.StatusName(st), None
    R = [list(w) for w in keep]
    for t, B, x in X:
        if S.Value(x): R[t].append(B)
    return "FOUND", R
if __name__ == "__main__":
    t0 = time.time(); st = collections.Counter(); costs = collections.Counter()
    pool = {}
    while time.time() - t0 < tot:
        if len(pool) < 24 and rng.random() < 0.7 or rng.random() < 0.15: tp = F.sample(rng)
        else: tp = rng.choice(sorted(pool.values(), key=lambda z: z[0])[:4])[1]
        c, W = develop(tp); costs[c] += 1; key = repr(sorted(tp)); pool[key] = min(pool.get(key, (c, tp)), (c, tp), key=lambda z: z[0])
        if c > maxc: st["cost too high"] += 1; continue
        r, R = complete(W); st[r] += 1
        if R:
            c = collections.Counter(tuple(sorted(e)) for w in R for b in w for e in itertools.combinations(b, 2))
            assert len(c) == v * (v - 1) // 2 and set(c.values()) == {1}
            json.dump({"players": v, "mix": mix, "weeks": [[[p + 1 for p in b] for b in w] for w in R], "cycles": cyc, "week_cycles": F.order, "freed": free}, open(out, "w"))
            print("FOUND", out, f"{time.time()-t0:.0f}s"); break
    print(sys.argv[2:5], dict(st), sorted(costs.items())[:6])
