"""Find seats on a three-bowler draw for given histories."""

from itertools import combinations

import z3

from make import Q, evaluate, json, number, save


def seat(words):
    n = len(words)
    b = len(words[0])
    m = n // 3
    key = f"M{m}_K3_B{b}"
    baseline = json.loads((Q / "results" / "succession" / (key + ".json")).read_text())[
        "draw"
    ]
    score = evaluate([[[x - 1 for x in p] for p in t] for t in baseline])["score"]
    groups = [
        [[i for i, w in enumerate(words) if int(w[t]) == p] for p in range(m)]
        for t in range(b)
    ]
    s = z3.Solver()
    seats = [
        [[z3.Bool(f"p{i}_{t}_{j}") for j in range(3)] for t in range(b)]
        for i in range(n)
    ]

    def one(v):
        s.add(z3.PbEq([(x, 1) for x in v], 1))

    for i in range(n):
        for v in seats[i]:
            one(v)
    prev = {}
    for t, block in enumerate(groups):
        for g in block:
            for j in range(3):
                one([seats[i][t][j] for i in g])
            for a, c in combinations(g, 2):
                forward = z3.Or(
                    [z3.And(seats[a][t][j], seats[c][t][(j + 1) % 3]) for j in range(3)]
                )
                prev.setdefault((a, c), []).append(forward)
    for directions in prev.values():
        if len(directions) > 1:
            s.add(z3.Or(directions), z3.Not(z3.And(directions)))
    if score[-1] == 0:
        for i in range(n):
            for j in range(3):
                s.add(z3.PbEq([(seats[i][t][j], 1) for t in range(b)], b // 3))
    else:
        low = z3.Int("low")
        for i in range(n):
            counts = [
                z3.Sum([z3.If(seats[i][t][j], 1, 0) for t in range(b)])
                for j in range(3)
            ]
            s.add(low <= counts[1], counts[1] <= low + score[-2])
            for j, k in combinations(counts, 2):
                s.add(j - k <= score[-1], k - j <= score[-1])
    if s.check() != z3.sat:
        return None
    model = s.model()
    return [
        [
            sorted(
                g, key=lambda i: next(j for j in range(3) if model.eval(seats[i][t][j]))
            )
            for g in block
        ]
        for t, block in enumerate(groups)
    ]


if __name__ == "__main__":
    for words in [
        "0001122012 1201201021 2102210010 1220020112 1022111200 2010120221 2121002120 0110201202 0212012101",
        "00121323 21320031 31023120 13210023 31201302 12302103 12031230 23012310 23103201 32130012 00313212 00232131",
        "012345 021453 034521 102534 240513 452103 213054 235140 531204 510432 524310 425031 403215 304152 350241 341025 145302 153420",
        "00112210 12012102 21002011 11021220 02201201 10210021 01220112 20121002 22100120",
    ]:
        d = seat(words.split())
        if d:
            save(number(d))
        else:
            print("unseatable", words)
