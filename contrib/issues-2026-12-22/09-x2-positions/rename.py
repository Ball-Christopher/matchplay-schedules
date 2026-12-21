"""Rename round 2's bowlers so its first week can be bowled with position gaps within 1. Exact CP-SAT yes/no.
usage: rename.py FILE SECONDS [mode]   mode: norainbow (positive control) | lanes (also try every/random relabelling of lane pairs)
Everything that depends on a single (old name, new name) couple - exact season lanes, running lane gap - is a domain
restriction; the rest (rainbow first week, no repeated group, the junction's same-lane moves / repeat meetings / walking) are constraints."""
import json, sys, random, itertools, time
from pathlib import Path
from collections import Counter
from ortools.sat.python import cp_model
from gap import missing
R = Path(__file__).resolve().parents[3]; H = Path(__file__).parent

def junction(a, b):
    la = {p: l for l, g in enumerate(a) for p in g}; lb = {p: l for l, g in enumerate(b) for p in g}
    st = sum(la[p] == lb[p] for p in la); wk = sum(abs(la[p]-lb[p]) for p in la)
    mt = sum(len(set(x) & set(y))*(len(set(x) & set(y))-1)//2 for x in a for y in b)
    return st, mt, wk
def rungap(c, seq):
    c = list(c); g = max(c)-min(c)
    for l in seq: c[l] += 1; g = max(g, max(c)-min(c))
    return g
def solve(A, B, miss, k, v, lim, secs, rainbow=True, repeats=True, seed=0, log=False):
    """A round 1, B round 2 (cells). lim=(stay,meet,walk,lanegap), None = free."""
    n, L = len(A), len(A[0]); P = range(1, v+1); T = n+len(B); lo, hi = T//L, -(-T//L)
    ca = {p: [sum(p in w[l] for w in A) for l in range(L)] for p in P}
    seq = {s: [next(l for l in range(L) if s in w[l]) for w in B] for s in P}
    m = cp_model.CpModel(); x = {}
    for s in P:
        cs = [seq[s].count(l) for l in range(L)]
        for p in P:
            if all(lo <= cs[l]+ca[p][l] <= hi for l in range(L)) and (lim[3] is None or rungap(ca[p], seq[s]) <= lim[3]): x[s, p] = m.NewBoolVar("")
    for s in P: m.AddExactlyOne([x[s, p] for p in P if (s, p) in x])
    for p in P: m.AddExactlyOne([x[s, p] for s in P if (s, p) in x])
    if rainbow:
        for g in B[0]:
            for q in range(k): m.AddExactlyOne([x[s, p] for s in g for p in P if miss[p][0] == q and (s, p) in x])
    if repeats is not False:
        rep = []
        for G in {tuple(sorted(g)) for w in A for g in w}:
            for K in {tuple(sorted(g)) for w in B for g in w}:
                t = [x[s, p] for s in K for p in G if (s, p) in x]
                if len(t) >= k and repeats is True: m.Add(sum(t) <= k-1)
                elif len(t) >= k: b = m.NewBoolVar(""); m.Add(sum(t) <= k-1+b); rep.append(b)
        if rep: m.Add(sum(rep) <= repeats)      # repeats = a number: at most that many repeated groups
    la = {p: l for l, g in enumerate(A[-1]) for p in g}
    t = [(x[s, p], abs(la[p]-seq[s][0])) for s, p in x]
    if lim[0] is not None: m.Add(sum(z for z, d in t if d == 0) <= lim[0])
    if lim[2] is not None: m.Add(sum(z*d for z, d in t) <= lim[2])
    if lim[1] is not None:
        c2 = []
        for G in A[-1]:
            for K in B[0]:
                o = m.NewIntVar(0, k, ""); y = m.NewIntVar(0, k*k, ""); m.Add(o == sum(x[s, p] for s in K for p in G if (s, p) in x))
                m.AddAllowedAssignments([o, y], [(i, i*(i-1)//2) for i in range(k+1)]); c2.append(y)
        m.Add(sum(c2) <= lim[1])
    sv = cp_model.CpSolver(); sv.parameters.num_workers = 2; sv.parameters.max_time_in_seconds = secs; sv.parameters.random_seed = seed; sv.parameters.log_search_progress = log
    st = sv.Solve(m)
    return sv.StatusName(st), ({s: p for (s, p), z in x.items() if sv.Value(z)} if st in (2, 4) else None), sv.WallTime()
def load(f):
    d = json.loads((R/(f+".json")).read_text()); k, v = d["group"], d["players"]; n = len(d["weeks"])//2
    C = [[tuple(w[j:j+k]) for j in range(0, v, k)] for w in d["weeks"]]
    return d, C[:n], C[n:], k, v, missing(d["weeks"][:n], k, v)
def limits(A, B, v):
    s, m, w = junction(A[-1], B[0]); L = len(A[0]); W = A+B
    return s, m, w, max(rungap([0]*L, [next(l for l in range(L) if p in c[l]) for c in W]) for p in range(1, v+1))
if __name__ == "__main__":
    f, secs = sys.argv[1], float(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else ""
    d, A, B, k, v, miss = load(f); lim = limits(A, B, v); print(f, "junction stay/meet/walk, lane gap now", lim, flush=True)
    rep = len({frozenset(g) for w in A for g in w} & {frozenset(g) for w in B for g in w}); rep = rep or True
    st, s, t = solve(A, B, miss, k, v, lim, secs, rainbow=mode != "norainbow", repeats=rep)
    print(" all limits:", st, round(t, 1), s, flush=True)
    if s and not mode: json.dump({"weeks": A+[[tuple(s[p] for p in g) for g in w] for w in B]}, open(H/"groups"/(f.replace("/", "_")+"_groups.json"), "w"))
    if st == "INFEASIBLE":
        for name, l in (("walk free", (lim[0], lim[1], None, lim[3])), ("lane gap free too", (lim[0], lim[1], None, None)), ("junction free", (None,)*4)):
            st, s, t = solve(A, B, miss, k, v, l, secs); print(" ", name, st, round(t, 1), s, junction(A[-1], [tuple(s[q] for q in g) for g in B[0]]) if s else "", flush=True)
            if s: break
