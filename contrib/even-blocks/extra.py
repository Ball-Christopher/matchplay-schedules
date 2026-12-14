"""Reassign the extra block of nine-pair ten-block draws."""

from make import Path, Q, evaluate, json, number, save, subprocess

for k in (3, 4):
    key = f"M9_K{k}_B10"
    caps = json.loads(Path("before.json").read_text())[key][-2:]
    draw = json.loads((Q / "results" / "succession" / (key + ".json")).read_text())[
        "draw"
    ]
    d = [[[x - 1 for x in g] for g in t] for t in draw]
    score = evaluate(d)["succession"]
    extra = next(
        t
        for t in range(10)
        if all(
            len({x for j, block in enumerate(d) if j != t for x in block[l]}) == 9 * k
            for l in range(9)
        )
    )
    groups = d.pop(extra)
    data = [
        k,
        *caps,
        score["succ_max"],
        score["succ_sum"],
        *(
            next(i for i, g in enumerate(t) if x in g)
            for group in groups
            for x in group
            for t in d
        ),
    ]
    print(key, flush=True)
    with subprocess.Popen(
        ["./extra"], text=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE
    ) as p:
        p.stdin.write(" ".join(map(str, data)) + "\n")
        p.stdin.close()
        for line in p.stdout:
            print(line.strip(), flush=True)
            peak, total, at, order, lanes = line.split()
            candidate = [d[int(i)] for i in order]
            candidate.insert(int(at), [groups[lanes.index(str(i))] for i in range(9)])
            g = evaluate(candidate)["succession"]
            assert (int(peak), int(total)) == (g["succ_max"], g["succ_sum"])
            save(number(candidate))
        if p.wait():
            raise RuntimeError("search failed")
