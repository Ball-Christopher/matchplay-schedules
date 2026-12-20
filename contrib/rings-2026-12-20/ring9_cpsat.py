"""Ring of nine, clean, decided case by case with CP-SAT (physical draw only).

R = 0..8, week w has ring parts {w+i, w-i} (i = 1..4) and the single {w}
(Fable, contrib/fable-asym25-2026-12-19 section 6). All nine are clean, so a
ring player's groups have sizes 2, 3 and seven 4s, and each free player meets
each ring player once: its ring parts over the season (a "route") split R into
pairs and singles in different weeks. There are 325 routes.

A ring player's size-2 night is either its pair part with no free player, or
its single with one free player. These nights cover R once, at most one per
week (one pair group a week), so they form a route E0. Likewise the size-3
nights form a route E1, using different parts. That fixes every part's host
count h: pair 0/1/2 and single 1/2/3 for E0 / E1 / otherwise. Each case fixes
E0 up to the 54 symmetries and E1 up to the stabiliser of E0, then asks CP-SAT
for 16 routes using each part exactly h times, and idle groups so that every
free couple shares a group.

Run: uv run --with ortools python ring9_cpsat.py [seconds_per_case]
"""
import json, os, sys
from itertools import combinations
from collections import Counter
from ortools.sat.python import cp_model

LIMIT = float(sys.argv[1]) if len(sys.argv) > 1 else 600
SHARD, NSHARD = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
N, F, W = 9, 16, range(9)
PARTS = []
for w in W:
    for i in range(1, 5):
        PARTS.append(tuple(sorted(((w + i) % 9, (w - i) % 9))))
    PARTS.append((w,))
def week(p):
    return p[0] if len(p) == 1 else (p[0] + p[1]) * 5 % 9
assert all(sum(week(p) == w for p in PARTS) == 5 for w in W)
PW = {w: [p for p in PARTS if week(p) == w] for w in W}

def routes():
    out = []
    def rec(left, used_w, cur):
        if not left:
            out.append(tuple(sorted(cur))); return
        a = min(left)
        for p in PARTS:
            if a in p and set(p) <= left and week(p) not in used_w:
                rec(left - set(p), used_w | {week(p)}, cur + [p])
    rec(set(range(N)), set(), [])
    return sorted(set(out))
ROUTES = routes()
print("routes:", len(ROUTES), flush=True)

SYMS = [(lambda a, b: (lambda x: (a * x + b) % 9))(a, b) for a in (1, 2, 4, 5, 7, 8) for b in range(9)]
def img(r, s):
    return tuple(sorted(tuple(sorted(s(x) for x in p)) for p in r))
for s in SYMS:
    for p in PARTS:
        q = tuple(sorted(s(x) for x in p))
        assert q in PARTS
E0_REPS, seen = [], set()
for r in ROUTES:
    if r not in seen:
        seen |= {img(r, s) for s in SYMS}; E0_REPS.append(r)

def e1_reps(E0):
    stab = [s for s in SYMS if img(E0, s) == E0]
    reps, seen = [], set()
    for r in ROUTES:
        if set(r) & set(E0) or r in seen: continue
        seen |= {img(r, s) for s in stab}; reps.append(r)
    return reps

def hosts(E0, E1):
    h = {}
    for p in PARTS:
        base = 0 if len(p) == 2 else 1
        h[p] = base + (0 if p in E0 else 1 if p in E1 else 2)
    return h

def solve(E0, E1, maximise=False, strict=False):
    h = hosts(set(E0), set(E1))
    if sum(h.values()) != sum(len(r) for r in []) and False: pass
    # week shapes: the two idle groups complete {4,4,4,4,4,3,2}
    idle_sizes = {}
    for w in W:
        sizes = Counter(len(p) + h[p] for p in PW[w])
        rest = Counter({4: 5, 3: 1, 2: 1}); rest.subtract(sizes)
        if any(v < 0 for v in rest.values()) or sum(rest.values()) != 2:
            return "SHAPE", 0, None
        idle_sizes[w] = sorted(rest.elements(), reverse=True)
        if 16 - sum(h[p] for p in PW[w]) != sum(idle_sizes[w]):
            return "SHAPE", 0, None
    rts = [r for r in ROUTES if all(h[p] > 0 for p in r)]
    m = cp_model.CpModel()
    x = [[m.NewBoolVar("") for _ in rts] for _ in range(F)]
    rid = []
    for f in range(F):
        m.AddExactlyOne(x[f])
        v = m.NewIntVar(0, len(rts) - 1, ""); m.Add(v == sum(i * b for i, b in enumerate(x[f]))); rid.append(v)
    for f in range(F - 1):
        m.Add(rid[f] <= rid[f + 1])
    y = [{p: sum(x[f][i] for i, r in enumerate(rts) if p in r) for p in PARTS} for f in range(F)]
    for p in PARTS:
        m.Add(sum(y[f][p] for f in range(F)) == h[p])
    idle, z = {}, {}
    for w in W:
        for f in range(F):
            iv = m.NewBoolVar(""); m.Add(iv == 1 - sum(y[f][p] for p in PW[w])); idle[f, w] = iv
            z[f, w] = m.NewBoolVar(""); m.AddImplication(z[f, w], iv)
        m.Add(sum(z[f, w] for f in range(F)) == idle_sizes[w][0])
    yb = {}
    for f in range(F):
        for p in PARTS:
            if h[p] >= 2:
                b = m.NewBoolVar(""); m.Add(y[f][p] == 1).OnlyEnforceIf(b); m.Add(y[f][p] == 0).OnlyEnforceIf(b.Not()); yb[f, p] = b
    covered = []
    meet = {}
    for f, g in combinations(range(F), 2):
        lits = []
        for p in PARTS:
            if h[p] >= 2:
                s = m.NewBoolVar(""); m.AddBoolAnd([yb[f, p], yb[g, p]]).OnlyEnforceIf(s)
                m.AddBoolOr([yb[f, p].Not(), yb[g, p].Not(), s]); lits.append(s)
        for w in W:
            for side in (1, 0):
                s = m.NewBoolVar("")
                m.AddImplication(s, idle[f, w]); m.AddImplication(s, idle[g, w])
                lit_f = z[f, w] if side else z[f, w].Not(); lit_g = z[g, w] if side else z[g, w].Not()
                m.AddImplication(s, lit_f); m.AddImplication(s, lit_g)
                m.AddBoolOr([idle[f, w].Not(), idle[g, w].Not(), lit_f.Not(), lit_g.Not(), s]); lits.append(s)
        meet[f, g] = sum(lits)
        if maximise:
            c = m.NewBoolVar(""); m.AddBoolOr(lits).OnlyEnforceIf(c); covered.append(c)
        else:
            m.AddBoolOr(lits)
    # 1/1/7 limits on a player's group sizes: at most one pair group, and at
    # most two pair-or-trio groups in all (profiles 117, 108, 027, 018, 009)
    for f in range(F):
        n2, n3 = [], []
        for w in W:
            for p in PW[w]:
                if len(p) + h[p] == 2: n2.append(y[f][p])
                if len(p) + h[p] == 3: n3.append(y[f][p])
            a, b = idle_sizes[w]
            for size, lit in ((a, z[f, w]), (b, None)):
                if lit is None:
                    lit = m.NewBoolVar(""); m.Add(lit == idle[f, w] - z[f, w])
                if size == 2: n2.append(lit)
                if size == 3: n3.append(lit)
        m.Add(sum(n2) <= 1)
        m.Add(sum(n2) + sum(n3) <= 2)
    if not maximise or strict:
        for (f, g), v in meet.items():
            m.Add(v <= 2)   # each couple has at most one unscored meeting
    if maximise:
        m.Maximize(sum(covered))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = LIMIT; s.parameters.num_workers = int(os.environ.get("RING9_WORKERS", 6))
    st = s.Solve(m)
    if maximise:
        return s.StatusName(st), s.WallTime(), (s.ObjectiveValue(), s.BestObjectiveBound())
    out = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        out = {"routes": [rts[next(i for i, b in enumerate(x[f]) if s.Value(b))] for f in range(F)],
               "idle_groups": {w: [[f for f in range(F) if s.Value(idle[f, w]) and s.Value(z[f, w]) == side] for side in (1, 0)] for w in W}}
    return s.StatusName(st), s.WallTime(), out

if __name__ == "__main__":
    print("E0 classes:", len(E0_REPS), flush=True)
    results = []
    idx = -1
    for k, E0 in enumerate(E0_REPS):
        reps = e1_reps(E0)
        print(f"E0 class {k} {E0}: {len(reps)} E1 cases", flush=True)
        for j, E1 in enumerate(reps):
            idx += 1
            if idx % NSHARD != SHARD:
                continue
            st, t, out = solve(E0, E1)
            if st != "SHAPE":
                print(f"  E0 {k} E1 {j}: {st} {t:.1f}s", flush=True)
            results.append({"E0": k, "E1": j, "status": st, "seconds": round(t, 1), "E0m": E0, "E1m": E1, "draw": out})
            json.dump(results, open(f"ring9_results_{SHARD}.json", "w"))
    print(Counter(r["status"] for r in results))
