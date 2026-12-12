"""Repair near-solutions under a smaller symmetry group.

usage: lns.py v a2-a3-a4 cycles weeks s total_seconds seed out.json template_seconds free cp_seconds
orbit_anneal.c gives a low-cost solution under <g>. It is then repaired under the subgroup <g^s>: repeatedly free a few
week cycles, keep the rest, and let CP-SAT refill them to miss as few couples as possible (no couple repeated, weeks
full, every bowler a2/a3/a4)."""
import sys, os, json, time, random, itertools, collections, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orbit_anneal import Family, lens, mx
from ortools.sat.python import cp_model
v = int(sys.argv[1]); mix = mx(sys.argv[2]); cyc, wks = lens(sys.argv[3]), lens(sys.argv[4]); s = int(sys.argv[5]); tot = float(sys.argv[6]); seed = int(sys.argv[7]); out = sys.argv[8]
tsec, nfree, cps = float(sys.argv[9]), int(sys.argv[10]), float(sys.argv[11])
F = Family(v, mix, cyc, wks); rng = random.Random(seed); m = F.m; P = list(itertools.combinations(range(v), 2))
g = []; b0 = 0
for c in cyc: g += [b0 + (i + 1) % c for i in range(c)]; b0 += c
pw = [list(range(v))]
for _ in range(m): pw.append([g[x] for x in pw[-1]])
def develop(tp, per, mv):
    lines = [f"{v} {m} {len(cyc)} " + " ".join(map(str, cyc)), " ".join(map(str, mix)), str(len(F.order))]
    for L, r, _ in tp:
        lines.append(f"{L} {sum(r)}")
        for t, (e, js, k, im) in zip(r, F.BT[L]): lines += [f"{e} {len(js)} " + " ".join(map(str, js))] * t
    o = subprocess.run(["nice", "-n", "10", "./orbit_anneal", str(per), str(rng.randrange(1 << 30)), str(mv), "0.55", "0.25", "1"],
                       input="\n".join(lines), capture_output=True, text=True).stdout.split("\n")
    base = collections.defaultdict(set)
    for l in o[1:]:
        if l:
            w, _, *p = map(int, l.split()); L = F.order[w]
            for t in range(m // L): base[w].add(tuple(sorted(pw[L * t][x] for x in p)))
    return float(o[0].split()[1]), base
# subgroup K = <g^s>: couple orbits, bowler orbits, week orbits
K = [pw[i] for i in range(0, m, s)]; pid = {}; psz = []
for e in P:
    if e in pid: continue
    S = {tuple(sorted((q[e[0]], q[e[1]]))) for q in K}
    for f in S: pid[f] = len(psz)
    psz.append(len(S))
porb = {}; 
for x in range(v):
    if x not in porb:
        for q in K: porb[q[x]] = x
orbs = sorted(set(porb.values())); osz = collections.Counter(porb.values())
def split(base):
    """weeks as K-cycles: list of (length l, base week)"""
    R = []
    for w, L in enumerate(F.order):
        seen = set()
        for i in range(L):
            if i in seen: continue
            c = []; j = i
            while j not in seen: seen.add(j); c.append(j); j = (j + s) % L
            R.append((len(c), [tuple(sorted(pw[i][x] for x in b)) for b in base[w]]))
    return R
def stab(l): return [list(t) for t in dict.fromkeys(tuple(pw[(s * l * t) % m]) for t in range(m // s))]
CA = {}
def cands(l):
    if l in CA: return CA[l]
    H = stab(l); seen = set(); res = []
    for k in (2, 3, 4):
        if not mix[k - 2]: continue
        for B in itertools.combinations(range(v), k):
            if B in seen: continue
            O = {tuple(sorted(h[x] for x in B)) for h in H}; seen |= O
            if len({x for b in O for x in b}) != k * len(O): continue
            c = collections.Counter(pid[e] for e in itertools.combinations(B, 2))
            if all(n * l * len(O) == psz[q] for q, n in c.items()): res.append((sorted(O), list(c)))
    CA[l] = res; return res
def stats(W):
    c = collections.Counter()
    for l, bl in W:
        for b in bl:
            for e in itertools.combinations(b, 2): c[pid[e]] += l
    return c
def repair(W, fr, secs):
    fix = [w for i, w in enumerate(W) if i not in fr]; c = stats(fix)
    if any(c[q] > psz[q] for q in c): return None
    used = {q for q in c if c[q]}; n = collections.Counter()
    for l, bl in fix:
        for b in bl:
            for p in b: n[porb[p], len(b)] += l
    M = cp_model.CpModel(); X = []; cov = collections.defaultdict(list); at = collections.defaultdict(list); cnt = collections.defaultdict(list)
    for i in fr:
        l = W[i][0]
        cur = set(W[i][1])
        for O, q in cands(l):
            if any(z in used for z in q): continue
            x = M.NewBoolVar(""); X.append((i, O, x)); k = len(O[0]); M.AddHint(x, int(O[0] in cur))
            for z in q: cov[z].append(x)
            for b in O:
                for p in b: at[i, p].append(x)
            for o, c1 in collections.Counter(porb[p] for b in O for p in b).items(): cnt[o, k].append(c1 * l * x)
    for z in cov: M.AddAtMostOne(cov[z])
    for i in fr:
        for p in range(v):
            if not at[i, p]: return None
            M.AddExactlyOne(at[i, p])
    for o in orbs:
        for k in (2, 3, 4): M.Add(sum(cnt[o, k]) + n[o, k] == mix[k - 2] * osz[o])
    # couples missed, per orbit (weight = its size); with the mix fixed, misses = repeats, so repeats are impossible
    # exactly when nothing is missed: allow misses through slack on weeks being impossible -> feasibility problem
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = secs; S.parameters.num_workers = 8; S.parameters.random_seed = rng.randrange(1 << 30)
    st = S.Solve(M); nm = S.StatusName(st)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return nm, len(X), None
    W2 = list(W)
    for i in fr: W2[i] = (W[i][0], [b for ii, O, x in X if ii == i and S.Value(x) for b in O])
    return "FOUND", len(X), W2
t0 = time.time(); T = {}; log = collections.Counter()
while time.time() - t0 < tsec:
    tp = F.sample(rng); k = repr(sorted(tp)); c, b = develop(tp, 0.4, 1e6); T[k] = min(T.get(k, (999, tp)), (c, tp), key=lambda z: z[0])
top = sorted(T.values(), key=lambda z: z[0])[:10]; print("templates", len(T), [c for c, _ in top], flush=True)
while time.time() - t0 < tot:
    c, b = develop(rng.choice(top)[1], 2, 4e6); log[f"cost {c}"] += 1
    if c > 8: continue
    W = split(b); cs = stats(W); bad = {q for q in cs if cs[q] > psz[q]}
    which = {q: [i for i, (l, bl) in enumerate(W) if any(pid[e] == q for x in bl for e in itertools.combinations(x, 2))] for q in bad}
    subs = [fr for fr in itertools.combinations(range(len(W)), min(nfree, len(W))) if all(any(i in fr for i in which[q]) or not which[q] for q in bad)]
    rng.shuffle(subs)
    for fr in subs[:6]:
        r = repair(W, fr, cps)
        if r is None: log["fixed part repeats"] += 1; continue
        log[r[0]] += 1
        if r[2]:
            full = [[sorted(pw[s * t % m][x] + 1 for x in b) for b in bl] for l, bl in r[2] for t in range(l)]
            cc = collections.Counter(tuple(sorted(e)) for w in full for b in w for e in itertools.combinations(b, 2))
            assert len(cc) == len(P) and set(cc.values()) == {1} and all(sorted(x for b in w for x in b) == list(range(1, v + 1)) for w in full)
            json.dump({"players": v, "mix": mix, "weeks": full, "cycles": cyc, "week_cycles": F.order, "subgroup": s}, open(out, "w"))
            print("FOUND", out, f"{time.time()-t0:.0f}s", dict(log), flush=True); sys.exit()
    print(f"{time.time()-t0:.0f}s cost {c} vars {r[1] if r else '-'}", dict(log), flush=True)
print(dict(log))
