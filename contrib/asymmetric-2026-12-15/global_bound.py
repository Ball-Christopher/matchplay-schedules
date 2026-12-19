"""Test a coverage threshold with no trial, membership, or symmetry assumptions."""

import json
from argparse import ArgumentParser
from collections import Counter
from itertools import chain, combinations, pairwise, product

from ortools.sat.python import cp_model

from trial_quads import scores

players = range(25)


def templates():
    for other in ("1113", "1223"):
        paths = 2 + (other == "1223")
        for marked in ([["2233", other]], [["2233"], [other]]):
            for flags in product((0, 1), repeat=len(marked)):
                layout = []
                for qs, path in zip(
                    marked + [[]] * (9 - len(marked)),
                    list(flags) + [1] * (paths - sum(flags)) + [0] * 9,
                ):
                    layout.append(
                        [
                            "11",
                            "112" if path else "222",
                            *qs,
                            *(["3333"] * (5 - len(qs))),
                        ]
                    )
                yield layout


def planted(trial):
    # Reorder weeks by their shapes. Relabel players by the opponent
    # sets of a perfect player who has a two-player night.
    rows = scores(trial)
    freq = Counter(chain.from_iterable(g for w in rows for g in w))
    anchor = next(
        x
        for w in rows
        for g in w
        if len(g) == 1
        for x in g[0]
        if all(n == 1 for e, n in freq.items() if x in e)
    )

    def shape(g):
        return "".join(str(n) for n in sorted(Counter(chain.from_iterable(g)).values()))

    for index, t in enumerate(templates()):
        pool = rows.copy()
        out = []
        for sh in t:
            w = next((v for v in pool if Counter(map(shape, v)) == Counter(sh)), None)
            if w is None:
                break
            pool.remove(w)
            out.append(w)
        if not pool:
            break
    assert len(out) == 9
    names = [anchor] + [
        x + y - anchor for w in out for g in w for x, y in g if anchor in (x, y)
    ]
    assert sorted(names) == list(range(1, 26))
    values = []
    for w, sh in zip(out, t):
        fixed = {}
        for k in set(sh):
            groups = sorted(
                (g for g in w if shape(g) == k),
                key=lambda g: min(names.index(x) for e in g for x in e),
            )
            for i, g in zip([j for j, s in enumerate(sh) if s == k], groups):
                for x, d in Counter(chain.from_iterable(g)).items():
                    fixed[names.index(x)] = i, d
        values.append(fixed)
    return index, values, len(freq)


def solve(case, target, seconds, fix=None):
    model = cp_model.CpModel()
    layout = list(templates())[case]
    losses = {e: model.new_bool_var("") for e in combinations(players, 2)}
    model.add(sum(losses.values()) <= 300 - target)
    counts = {e: [] for e in losses}
    low = [[[] for _ in range(2)] for x in players]
    pair = []
    groups = []
    assignments = []
    for h, shapes in enumerate(layout):
        group = [model.new_int_var(0, 6, "") for _ in players]
        groups.append(group)
        seats = {}
        assignments.append(seats)
        bygroup = {}
        omissions = []
        for i, sh in enumerate(shapes):
            for d, n in Counter(map(int, sh)).items():
                v = [model.new_bool_var("") for _ in players]
                seats[i, d] = v
                model.add(sum(v) == n)
                for x in players:
                    model.add(group[x] == i).only_enforce_if(v[x])
                    if d < 3:
                        low[x][d - 1].append(v[x])
                    if fix is not None:
                        model.add(v[x] == int(fix[h][x] == (i, d)))
            if sh == "112" or sh == "1113":
                omissions.append((seats[i, 1], seats[i, 1]))
            if sh == "2233":
                omissions.append((seats[i, 2], seats[i, 2]))
            if sh == "1223":
                omissions.append((seats[i, 1], seats[i, 2]))
            if sh == "3333":
                bygroup[i] = seats[i, 3]
        for x in players:
            model.add_exactly_one([v[x] for v in seats.values()])
        pair.append(seats[0, 1][0])
        # Label full foursomes in order of their first player.
        for i, v in bygroup.items():
            if i - 1 in bygroup:
                for x in players:
                    model.add_bool_or([v[x].Not(), *bygroup[i - 1][:x]])
        for (x, y), row in counts.items():
            z = model.new_bool_var("")
            row.append(z)
            # A witness only needs the forward implication. One witness
            # suffices for a pair however many times it scores.
            model.add(group[x] == group[y]).only_enforce_if(z)
            for a, b in omissions:
                model.add_bool_or([z.Not(), a[x].Not(), b[y].Not()])
                if a is not b:
                    model.add_bool_or([z.Not(), a[y].Not(), b[x].Not()])
    for x in players:
        for row in low[x]:
            model.add_exactly_one(row)
    model.add_exactly_one(pair)
    dates = []
    for e, row in counts.items():
        model.add_exactly_one([losses[e], *row])
        if e[0] == 0:
            model.add(losses[e] == 0)
            dates.append(sum(h * z for h, z in enumerate(row)))
    for a, b in pairwise(dates):
        model.add(a <= b)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = seconds
    solver.parameters.num_workers = 1
    solver.parameters.cp_model_probing_level = 0
    status = solver.solve(model)
    print(
        case,
        target,
        solver.status_name(status),
        round(solver.wall_time, 2),
        solver.num_branches,
        flush=True,
    )
    if status in [cp_model.FEASIBLE, cp_model.OPTIMAL]:
        result = []
        seen = set()
        for h, sh in enumerate(layout):
            row = [
                [x + 1 for x in players if solver.value(groups[h][x]) == i]
                for i in range(7)
            ]
            omitted = []
            for i, g in enumerate(row):

                def role(x, i=i, h=h):
                    return next(
                        d
                        for (k, d), v in assignments[h].items()
                        if i == k and solver.value(v[x - 1])
                    )

                degrees = {x: role(x) for x in g}
                assert sorted(degrees.values()) == list(map(int, sh[i]))
                actual = Counter()
                for a, b in combinations(g, 2):
                    u, v = sorted((degrees[a], degrees[b]))
                    if (
                        (u, v) == (1, 1)
                        and len(g) > 2
                        or (u, v) == (2, 2)
                        and sh[i] == "2233"
                        or (u, v) == (1, 2)
                        and sh[i] == "1223"
                    ):
                        omitted.append([a, b])
                    else:
                        actual.update([a, b])
                        seen.add((a, b))
                assert actual == degrees
            result.append({"groups": row, "unscored": omitted})
        assert len(seen) >= target
        if fix is None:
            print(
                json.dumps({"distinct_opponent_pairs": len(seen), "weeks": result}),
                flush=True,
            )
        else:
            assert len(seen) >= target
    return status


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--target", type=int, default=293, choices=range(292, 301))
    p.add_argument("--seconds", type=float, default=15)
    p.add_argument("--case", type=int, choices=range(12))
    p.add_argument("--check", action="store_true")
    a = p.parse_args()
    if a.check:
        for trial in ("original", "rotated", "star", "292"):
            j, values, n = planted(trial)
            assert solve(j, n, 10, values) in (cp_model.FEASIBLE, cp_model.OPTIMAL)
            assert solve(j, n + 1, 10, values) == cp_model.INFEASIBLE
    else:
        for j in range(12) if a.case is None else [a.case]:
            solve(j, a.target, a.seconds)
