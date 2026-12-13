#!/usr/bin/env python3
"""Write rebuilt two-round files (13 Dec 2026).

    uv run --with ortools python tools/polish/x2write.py X2RESULTS.json

X2RESULTS maps a schedule id to a polish.cpp result whose weeks start from `base` below: round 1 is the current
one-round file (pinned), round 2 the old round 2 (or, for 4w36-oil-x2, a copy of round 1), searched with bowler
renaming inside round 2.  Round 1 keeps the one-round file's positions; round 2's positions are chosen by CP-SAT so
the season totals are floor/ceil and each bowler stays as close to even as possible after every week.
"""
import itertools, json, sys
from collections import Counter
from pathlib import Path
from ortools.sat.python import cp_model

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from positions import assign  # noqa: E402

ORDER = {3: "left lane 1st, right lane 1st, left lane 2nd", 4: "left lane 1st, right lane 1st, left lane 2nd, right lane 2nd"}


def greedy(weeks):
    out, seen, b = [], set(), 0
    for w in weeks:
        cps = {c for g in w for c in itertools.combinations(sorted(g), 2)}
        if cps & seen:
            out.append(b); b = 0; seen = set()
        seen |= cps; b += 1
    return out + [b]


def positions(weeks, n, k, v, smax=None):
    """weeks[w][l] = group; weeks < n keep their order."""
    T = len(weeks); lo, hi = T // k, -(-T // k)
    m = cp_model.CpModel(); z = {}
    for w in range(n, T):
        for l, g in enumerate(weeks[w]):
            for i in range(k):
                for q in range(k):
                    z[w, l, i, q] = m.NewBoolVar("")
                m.AddExactlyOne(z[w, l, i, q] for q in range(k))
            for q in range(k):
                m.AddExactlyOne(z[w, l, i, q] for i in range(k))
    where = {(w, p): (l, i) for w in range(T) for l, g in enumerate(weeks[w]) for i, p in enumerate(g)}
    cost = []
    for p in range(1, v + 1):
        run = [0] * k
        for w in range(T):
            l, i = where[w, p]
            if w < n:
                run[i] = run[i] + 1 if isinstance(run[i], int) else run[i] + 1
            else:
                run = [run[q] + z[w, l, i, q] for q in range(k)]
                if w < T - 1:
                    a, b = m.NewIntVar(0, T, ""), m.NewIntVar(0, T, "")
                    m.AddMaxEquality(a, run); m.AddMinEquality(b, run)
                    e = m.NewIntVar(0, T, ""); m.Add(e >= a - b - 1); cost.append(e)
                    if smax is not None:
                        m.Add(a - b <= smax)
        for q in range(k):
            m.AddLinearConstraint(run[q], lo, hi)
    m.Minimize(sum(cost))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 120; s.parameters.num_workers = 8
    st = s.Solve(m); assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE), "positions"
    out = [list(map(list, wk)) for wk in weeks]
    for w in range(n, T):
        for l, g in enumerate(weeks[w]):
            row = [None] * k
            for i in range(k):
                for q in range(k):
                    if s.Value(z[w, l, i, q]):
                        row[q] = g[i]
            out[w][l] = row
    return out, s.ObjectiveValue()


def write(i, path, weeks, k, v, n, old, note, head_extra, keep_blocks):
    T = len(weeks); L = len(weeks[0])
    lane, pos, meet, ps = Counter(), Counter(), Counter(), []
    couples = list(itertools.combinations(range(1, v + 1), 2))
    for w in weeks:
        for l, g in enumerate(w):
            for q, p in enumerate(g):
                lane[p, l] += 1; pos[p, q] += 1
            meet.update(itertools.combinations(sorted(g), 2))
        vals = [meet[c] for c in couples]; ps.append(max(vals) - min(vals))
    lam = {meet[c] for c in couples}; assert len(lam) == 1, (i, lam)
    lo, hi = T // L, -(-T // L)
    off = sum(any(not lo <= lane[p, l] <= hi for l in range(L)) for p in range(1, v + 1))
    plo, phi = T // k, -(-T // k)
    assert all(plo <= pos[p, q] <= phi for p in range(1, v + 1) for q in range(k)), i
    blocks = keep_blocks or greedy(weeks)
    a = 0; brep = 0
    for b in blocks:
        m = Counter(c for w in weeks[a:a + b] for g in w for c in itertools.combinations(sorted(g), 2)); brep += sum(x - 1 for x in m.values() if x > 1); a += b
    first = {frozenset(g) for w in weeks[:n] for g in w}
    again = sum(frozenset(g) in first for w in weeks[n:] for g in w)
    flat = [[p for g in w for p in g] for w in weeks]
    d = {}
    for key in old:
        d[key] = old[key]
    d.update({"weeks": flat, "lane_balance_exact": off == 0, "lane_off_bowlers": off,
              "lane_counts": {str(p): [lane[p, l] for l in range(L)] for p in range(1, v + 1)},
              "position_counts": {str(p): [pos[p, q] for q in range(k)] for p in range(1, v + 1)}, "prefix_spread": ps,
              "repeated_groups": again})
    if "blocks" in old or "oil_blocks" in old or keep_blocks:
        d.pop("oil_blocks", None); d["blocks"] = blocks; d["block_repeats"] = brep
    for key in ("cycle_weeks", "second_cycle_rule", "relabel", "lane_map"):
        d.pop(key, None)
    d["method"] = note
    path.write_text(json.dumps(d, indent=1) + "\n")
    starts = list(itertools.accumulate([0] + blocks))
    tot = lam.pop()
    head = [f"# {v} players, {k} per lane pair, {T} weeks (two rounds): every couple meets exactly {tot} times ({tot // 2} per round).",
            *head_extra]
    if "blocks" in d:
        head += [f"# Oil-pattern blocks (consecutive weeks): {' + '.join(map(str, blocks))} = {T} weeks; no couple meets twice on one pattern." if brep == 0 else
                 f"# Oil-pattern blocks (consecutive weeks): {' + '.join(map(str, blocks))} = {T} weeks."]
        head += [f"#   block {j + 1}: weeks {starts[j] + 1}-{starts[j + 1]}" for j in range(len(blocks))]
    head += [f"# Lane pairs: {'exact (floor/ceil for every bowler)' if off == 0 else f'{off} bowler(s) off'}; positions balanced. Worst prefix spread {max(ps[:-1])}.",
             f"# Groups from round 1 that bowl together again in round 2: {again}.",
             "# " + note,
             f"# Groups of {k} in lane-pair order from first_lane up; within a group: {ORDER[k]}."]
    t = path.with_suffix(".toml")
    before = t.read_text().split("[schedule]", 1)[1].split("weeks = [")[0] if t.exists() else "\n"
    t.write_text("\n".join(head) + "\n[schedule]" + before + "weeks = [\n" + "".join(f"  {json.dumps(w)},\n" for w in flat) + "]\n")
    return dict(id=i, blocks=len(blocks), lane_off=off, again=again, brep=brep, worst_prefix=max(ps[:-1]))


SMAX = {"3w12-x2": 1, "4w12-x2": 1, "4w20-x2": 1, "4w32-x2": 1, "4w36-oil-x2": 2, "4w36-x2": 2}   # old files' worst in-season position spread
SINGLE = {"3w12-x2": "3way/v12", "3w18-x2": "3way/v18", "3w24-x2": "3way/v24", "3w30-x2": "3way/v30", "3w36-x2": "3way/v36",
          "3w18-oil-x2": "3way/v18_oil", "3w24-oil-x2": "3way/v24_oil", "3w30-oil-x2": "3way/v30_oil", "3w36-oil-x2": None,
          "4w12-x2": "4way/v12", "4w20-x2": "4way/v20", "4w24-x2": "4way/v24", "4w32-x2": "4way/v32", "4w36-x2": "4way/v36",
          "4w24-oil-x2": "4way/v24_oil", "4w32-oil-x2": "4way/v32_oil", "4w36-oil-x2": "4way/v36_oil"}
FILE = {i: (s.replace("_oil", "") + ("_oil_x2" if "oil" in i else "_x2")) if s else "3way/v36_oil_x2" for i, s in SINGLE.items()}


def base(i):
    """Weeks the search started from: current round 1 + archived round 2 (see module doc)."""
    old = json.loads((ROOT / "archive/2026-12-13" / (FILE[i] + ".json")).read_text())
    if SINGLE[i] is None:
        return old["weeks"], old, 0
    one = json.loads((ROOT / (SINGLE[i] + ".json")).read_text())["weeks"]
    n = len(one)
    return one + (one if i == "4w36-oil-x2" else old["weeks"][n:]), old, n


if __name__ == "__main__":
    res = json.loads(Path(sys.argv[1]).read_text())
    for i, r in res.items():
        W, old, n = base(i)
        k = old["group"]; v = old["players"]; half = len(W) // 2
        cells = [[tuple(w[j:j + k]) for j in range(0, len(w), k)] for w in W]
        weeks = []
        for t, (ow, oc) in enumerate(zip(r["ow"], r["oc"])):
            sg = r["sig"][0 if t < half else 1]
            weeks.append([[sg[x] for x in cells[ow][q]] for q in oc])
        if n:
            assert weeks[:n] == [[list(g) for g in c] for c in cells[:n]], (i, "round 1 moved")
            try:
                weeks2, cost = positions(weeks, n, k, v, SMAX.get(i))
            except AssertionError:
                print(i, "cap", SMAX.get(i), "not met; soft objective only")
                weeks2, cost = positions(weeks, n, k, v)
            weeks = weeks2
        else:
            weeks = assign(weeks, k); cost = None
        oil = "oil" in i
        keep = old.get("blocks") or old.get("oil_blocks") if oil else None
        if SINGLE[i]:
            extra = [f"# Weeks 1-{n} are {Path(SINGLE[i]).name} unchanged."]
            note = (f"Round 1 is {Path(SINGLE[i]).name} as of 13 December 2026. Round 2 is the earlier round 2 "
                    + ("" if i != "4w36-oil-x2" else "replaced by round 1 itself ")
                    + "with its bowlers renamed and its lanes and week order re-laid (tools/polish), so that fewer groups repeat "
                    "and fewer bowlers stay on a lane pair two weeks running; positions in round 2 by CP-SAT. "
                    f"Earlier version: archive/2026-12-13/{FILE[i]}.toml.")
        else:
            extra = ["# Round 1 is the earlier v36_oil (archive/2026-12-13/3way/v36_oil.toml), not the current one: no second round with exact lanes was found for the current v36_oil."]
            note = ("The earlier two-round file with both rounds' lanes and week order re-laid on 13 December 2026 (tools/polish) "
                    "to cut same-lane repeats; groups unchanged. Earlier version: archive/2026-12-13/3way/v36_oil_x2.toml. "
                    "Original construction: " + old.get("method", ""))
        print(write(i, ROOT / (FILE[i] + ".json"), weeks, k, v, n or len(W) // 2, old, note, extra, keep), "position cost", cost)
