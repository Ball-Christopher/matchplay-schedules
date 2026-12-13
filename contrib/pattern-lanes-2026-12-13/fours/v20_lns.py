"""20 bowlers: improve a valid schedule (v20_exact.py output) by a hand-made large-
neighbourhood search: repeatedly free a few whole weeks (groups and lanes) and let
CP-SAT re-solve them; in the other weeks the groups stay but may change lane pairs.  Hard: every couple 3 meetings, at most
one per pattern, season visits 3 or 4.  Objective = total excess: in the 5-week patterns
2 x (bowler, lane pair) misses, in the 4-week pattern visits beyond the first.
(CP-SAT's own LNS from a hint did not start on this model.)
usage: v20_lns.py start.json out.json seconds workers [seed] [weeks freed]"""
import sys, json, itertools, random, time
from ortools.sat.python import cp_model
d = json.load(open(sys.argv[1])); out = sys.argv[2]; tlim = float(sys.argv[3]); workers = int(sys.argv[4])
rnd = random.Random(int(sys.argv[5]) if len(sys.argv) > 5 else 1); NF = int(sys.argv[6]) if len(sys.argv) > 6 else 4
V, L = 20, 5
cur = d["blocks"]; blocks = [len(b) for b in cur]
wk = [(k, w) for k, b in enumerate(blocks) for w in range(b)]


def solve(cur, free, tl):
    m = cp_model.CpModel()
    y = {(k, w, l, p): m.NewBoolVar("") for (k, w) in wk for l in range(L) for p in range(V)}
    for (k, w) in wk:
        for l in range(L): m.Add(sum(y[k, w, l, p] for p in range(V)) == 4)
        for p in range(V): m.AddExactlyOne(y[k, w, l, p] for l in range(L))
        if (k, w) not in free:              # groups stay, their lane pairs may change
            for g in cur[k][w]:
                for l in range(L):
                    for p in g[1:]: m.Add(y[k, w, l, p] == y[k, w, l, g[0]])
        for l in range(L):
            for p in range(V): m.AddHint(y[k, w, l, p], int(p in cur[k][w][l]))
    for p, q in itertools.combinations(range(V), 2):
        us = []
        for k, b in enumerate(blocks):
            ts = []; const = 0
            for w in range(b):
                if (k, w) not in free:
                    const += any(p in g and q in g for g in cur[k][w]); continue
                for l in range(L):
                    t = m.NewBoolVar("")
                    m.AddBoolAnd([y[k, w, l, p], y[k, w, l, q]]).OnlyEnforceIf(t)
                    m.AddBoolOr([y[k, w, l, p].Not(), y[k, w, l, q].Not(), t]); ts.append(t)
            m.Add(sum(ts) + const <= 1); us.append(sum(ts) + const)
        m.Add(sum(us) == 3)
    obj = []
    for p in range(V):
        for l in range(L):
            tot = []
            for k, b in enumerate(blocks):
                c = sum(y[k, w, l, p] for w in range(b)); tot.append(c)
                if b < L:
                    e = m.NewIntVar(0, b, ""); m.Add(e >= c - 1); obj.append(e)
                else:
                    z = m.NewBoolVar(""); m.Add(c >= 1).OnlyEnforceIf(z.Not()); m.Add(c == 0).OnlyEnforceIf(z); obj.append(2 * z)
            m.Add(sum(tot) >= 3); m.Add(sum(tot) <= 4)
    m.Minimize(sum(obj))
    s = cp_model.CpSolver(); s.parameters.num_workers = workers; s.parameters.max_time_in_seconds = tl
    st = s.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None, None
    res = [[[[p for p in range(V) if s.Value(y[k, w, l, p])] for l in range(L)] for w in range(b)] for k, b in enumerate(blocks)]
    return int(s.ObjectiveValue()), res


def excess(blk):
    e = 0
    for b in blk:
        for p in range(V):
            c = [sum(p in wk[l] for wk in b) for l in range(L)]
            e += sum(max(0, x - 1) + (max(0, 1 - x) if len(b) == L else 0) for x in c)
    return e


t0 = time.time(); best = excess(cur); print("start", best, flush=True)
it = 0
while time.time() - t0 < tlim:
    it += 1
    free = set(rnd.sample(wk, NF))
    val, res = solve(cur, free, 25)
    if val is not None and val <= best:
        if val < best: print(it, round(time.time() - t0), "excess", val, sorted(free), flush=True)
        best, cur = val, res
        json.dump({"excess_total": best, "start": d.get("base") or d.get("start"), "blocks": cur}, open(out, "w"))
print("final", best)
