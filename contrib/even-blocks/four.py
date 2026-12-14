"""Check four-bowler seating when every couple must be adjacent."""

from itertools import combinations

import z3

from seats import Q, evaluate, json, number, save


def seat(words):
    n = len(words)
    b = len(words[0])
    m = n // 4
    key = f"M{m}_K4_B{b}"
    baseline = json.loads((Q / "results" / "succession" / (key + ".json")).read_text())[
        "draw"
    ]
    score = evaluate([[[x - 1 for x in p] for p in t] for t in baseline])["score"]
    assert score[6] == n * b - n * (n - 1) // 2 and score[2] == 1
    groups = [
        [[i for i, w in enumerate(words) if int(w[t]) == p] for p in range(m)]
        for t in range(b)
    ]
    s = z3.Solver()
    x = [[z3.BitVec(f"x{i}_{t}", 2) for t in range(b)] for i in range(n)]
    meetings = {}
    for t, block in enumerate(groups):
        for g in block:
            s.add(z3.Distinct([x[i][t] for i in g]))
            for i, j in combinations(g, 2):
                meetings.setdefault((i, j), []).append(x[i][t] - x[j][t])
    for ds in meetings.values():
        s.add(z3.Or([d != 2 for d in ds]))
        for i, j in combinations(ds, 2):
            s.add(z3.Or(i != j, i == 2))
    low = z3.Int("low")
    for row in x:
        counts = [z3.Sum([z3.If(v == j, 1, 0) for v in row]) for j in range(4)]
        s.add(low <= counts[0] + counts[1], counts[0] + counts[1] <= low + score[-2])
        for a, c in combinations(counts, 2):
            s.add(a - c <= score[-1], c - a <= score[-1])
    if s.check() != z3.sat:
        return None
    model = s.model()
    return [
        [
            sorted(g, key=lambda i: [0, 2, 1, 3][model.eval(x[i][t]).as_long()])
            for g in block
        ]
        for t, block in enumerate(groups)
    ]


if __name__ == "__main__":
    words = "00110212 12000221 21020210 21201201 10210120 01021021 01202012 22112010 10222001 20101122 02121100 12012102"
    save(number(seat(words.split())))
