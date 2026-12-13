"""Exclude retaining any four scored weeks of either trial, even with new lanes.

Run with OR-Tools. Test only the necessary packing of full foursomes.
"""

import json
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

from ortools.sat.python import cp_model


def status(v, weeks):
    used = Counter(tuple(sorted(e)) for w in weeks for g in w for e in g["scored"])
    if max(used.values()) > 1:
        return "repeat"

    full = 0
    high = Counter()
    for week in weeks:
        for g in week:
            full += len(g["scored"]) == 6
            degrees = Counter(x for e in g["scored"] for x in e)
            high.update(x for x, d in degrees.items() if d == 3)

    model = cp_model.CpModel()
    choices = []
    through = defaultdict(list)
    covering = defaultdict(list)
    for group in combinations(range(1, v + 1), 4):
        pairs = list(combinations(group, 2))
        if any(e in used for e in pairs):
            continue
        take = model.new_bool_var("")
        choices.append(take)
        for e in pairs:
            covering[e].append(take)
        for x in group:
            through[x].append(take)

    for rows in covering.values():
        model.add_at_most_one(rows)
    for x in range(1, v + 1):
        model.add(sum(through[x]) <= (7 if v == 25 else 8) - high[x])
    model.add(sum(choices) == (43 if v == 25 else 52) - full)
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    solver.parameters.linearization_level = 2
    result = solver.solve(model)
    if result != cp_model.INFEASIBLE:
        raise RuntimeError(f"unexcluded case at {v}, {solver.status_name(result)}")
    return "packing impossible"


if __name__ == "__main__":
    for v, repeats in [(25, 81), (26, 52)]:
        data = json.loads(Path(__file__).with_name(f"v{v}_trial.json").read_text())
        findings = Counter(status(v, keep) for keep in combinations(data["weeks"], 4))
        print(v, dict(findings), flush=True)
        assert findings == {"repeat": repeats, "packing impossible": 126 - repeats}
