"""Can a complete draw keep any four scored weeks of a trial, wherever they are placed? Needs ortools."""
import json
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
from pathlib import Path

from ortools.sat.python import cp_model

TRIALS = Path(__file__).resolve().parent.parent / "asymmetric-2026-12-13"


def job(args):
    n, quota, need, keep = args
    weeks = json.loads((TRIALS / f"v{n}_trial.json").read_text())["weeks"]
    used, high, full = set(), Counter(), 0
    for w in keep:
        for g in weeks[w]:
            e = {tuple(sorted(x)) for x in g["scored"]}
            if e & used:
                return "repeat"
            used |= e
            if len(e) == 6:
                full += 1
            high.update(p for p in g["group"] if sum(p in x for x in e) == 3)
    m = cp_model.CpModel()
    by_edge, by_player, every = {}, {}, []
    for g in combinations(range(1, n + 1), 4):
        e = list(combinations(g, 2))
        if used.isdisjoint(e):
            v = m.NewBoolVar("")
            every.append(v)
            for x in e:
                by_edge.setdefault(x, []).append(v)
            for p in g:
                by_player.setdefault(p, []).append(v)
    for vs in by_edge.values():
        m.AddAtMostOne(vs)
    for p, vs in by_player.items():
        m.Add(sum(vs) <= quota - high[p])
    m.Add(sum(every) >= need - full)
    s = cp_model.CpSolver()
    s.parameters.num_workers = 1
    s.parameters.max_time_in_seconds = 300
    return s.StatusName(s.Solve(m))


if __name__ == "__main__":
    with ProcessPoolExecutor(14) as pool:
        for n, quota, need in ((25, 7, 43), (26, 8, 52)):
            jobs = [(n, quota, need, k) for k in combinations(range(9), 4)]
            print(n, dict(Counter(pool.map(job, jobs))), flush=True)
