"""Test block orders of ten-score ties, including archived layouts."""

import subprocess

from make import Q, evaluate, json, number, save


def candidates(r):
    yield "start", r["draw"]
    for f in sorted((Q / "results").glob("*/" + r["id"] + ".json")):
        d = json.loads(f.read_text()).get("draw")
        if d:
            base = min(x for p in d[0] for x in p)
            yield f.parent.name, [[[x + 1 - base for x in p] for p in t] for t in d]


def improve(r):
    m, k, b = r["M"], r["K"], r["B"]
    w, g = r["walk"], r["succession"]
    best = g["succ_max"], g["succ_sum"]
    seen = set()
    for source, d in candidates(r):
        d = [[[x - 1 for x in p] for p in t] for t in d]
        if evaluate(d)["score"] != tuple(r["score"].values()):
            continue
        paths = tuple(
            next(i for i, p in enumerate(t) if x in p) for x in range(m * k) for t in d
        )
        if paths in seen:
            continue
        seen.add(paths)
        data = [m, k, b, w["stays"], w["quick_returns"], *best, *paths]
        lines = subprocess.check_output(
            ["./reorder"], text=True, input=" ".join(map(str, data))
        ).splitlines()
        if len(lines) < 3:
            continue
        _, peak, total, order = lines[-2].split()
        best = int(peak), int(total)
        better = [d[int(i)] for i in order]
        result = evaluate(better)
        assert tuple(result["succession"].values())[:2] == best
        print(r["id"], source, order, best, flush=True)
        yield better


if __name__ == "__main__":
    for r in json.loads((Q / "schemes.json").read_text())["schemes"]:
        m, k, b = r["M"], r["K"], r["B"]
        if (
            k not in (3, 4)
            or b not in (6, 8, 10)
            or (k == 4 and m in (8, 10) and b == 10)
        ):
            continue
        results = list(improve(r))
        if results:
            save(number(results[-1]))
