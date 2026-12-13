#!/usr/bin/env python3
"""Write polished lanes and week orders back to the schedule files.

Usage: python3 tools/polish/apply.py RESULT.json ...     (one JSON object per line, from polish.cpp)

Each result gives, for every new week, the old week it came from (`ow`), the old lane pair of each cell (`oc`)
and, per round, the renaming of the bowlers (`sig`, identity unless relabelling was switched on).  Groups and
scored couples are carried over from the source file.  For the plain trios and fours files the bowling positions
are assigned afresh, because their balance is promised after every week.
"""
import itertools, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from positions import assign  # noqa: E402

NOTE = "Lanes and week order re-laid on 13 December 2026 (tools/polish) to avoid the same lane pair two weeks running."
ORDER = {3: "left lane 1st, right lane 1st, left lane 2nd",
         4: "left lane 1st, right lane 1st, left lane 2nd, right lane 2nd"}
STALE = ("cycle_weeks", "second_cycle_rule", "relabel", "lane_map")   # describe the old week order


def dump(d, like):
    """JSON in the layout of the file it replaces: indent=1, or one week per line."""
    old = like.read_text()
    if old.count("\n") > len(d["weeks"]) + 40:
        return json.dumps(d, indent=1) + "\n"
    sep = (", ", ": ") if ", " in old.split('"weeks"', 1)[1][:300] else (",", ":")
    head = [json.dumps(k) + sep[1] + json.dumps(v, separators=sep) for k, v in d.items() if k != "weeks"]
    weeks = ",\n".join("  " + json.dumps(w, separators=sep) for w in d["weeks"])
    return "{\n " + ",\n ".join(head + ['"weeks"' + sep[1] + "[\n" + weeks + "\n ]"]) + "\n}\n"


def rename(entry, s):
    if entry is None:
        return None
    if isinstance(entry, int):
        return s[entry]
    if isinstance(entry, list):
        return [rename(x, s) for x in entry]
    return {k: (v if k == "lane" else rename(v, s)) for k, v in entry.items()}


def rearrange(cells, r, rounds):
    """cells[w][l] -> new cells, following ow, oc and sig."""
    out = []
    for w, (ow, oc) in enumerate(zip(r["ow"], r["oc"])):
        row = [rename(cells[ow][l], r["sig"][rounds[w]]) for l in oc]
        for l, e in enumerate(row):
            if isinstance(e, dict) and "lane" in e:
                e["lane"] = l + 1
        out.append(row)
    return out


def plain(path, d, weeks):
    """Rewrite a 3way/ or 4way/ pair from weeks[w][l] = group; positions assigned afresh, old header kept."""
    k, v, vacant = d["group"], d["players"], d.get("vacant")
    weeks = assign(weeks, k)
    real = [p for p in range(1, v + 1) if p != vacant]
    n, r = v // k, len(weeks)
    lane, pos, meet, spread, pspread = Counter(), Counter(), Counter(), [], []
    couples = list(itertools.combinations(real, 2))
    for wk in weeks:
        for l, g in enumerate(wk):
            for q, p in enumerate(g):
                lane[p, l] += 1
                pos[p, q] += 1
            meet.update(itertools.combinations(sorted(g), 2))
        vals = [meet[c] for c in couples]
        spread.append(max(vals) - min(vals))
        pspread.append(max(max(pos[p, q] for q in range(k)) - min(pos[p, q] for q in range(k)) for p in real))
    assert len({meet[c] for c in couples}) == 1, path
    lo, hi = r // n, -(-r // n)
    off = sum(any(not lo <= lane[p, l] <= hi for l in range(n)) for p in real)
    new = {"weeks": [[p for g in wk for p in g] for wk in weeks],
           "lane_counts": {str(p): [lane[p, l] for l in range(n)] for p in real},
           "position_counts": {str(p): [pos[p, q] for q in range(k)] for p in real},
           "prefix_spread": spread, "worst_prefix_spread": max(spread[:-1] or [0]),
           "prefix_weeks_with_spread_2": [i + 1 for i, x in enumerate(spread) if x >= 2],
           "position_prefix_spread": pspread, "prefix_position_spread": pspread,
           "lane_balance_exact": off == 0, "lane_off_bowlers": off}
    out = {}
    for key, val in d.items():
        if key in STALE:
            continue
        out[key] = new[key] if key in new else val
    out["method"] = (d.get("method", "") + " " + NOTE).strip()
    path.write_text(dump(out, path))
    toml = path.with_suffix(".toml")
    if toml.exists():
        text = toml.read_text()
        head = [x for x in text.split("[schedule]")[0].splitlines() if x.startswith("#")]
        head = [x for x in head if "re-laid" not in x] + ["# " + NOTE]
        rest = text.split("[schedule]", 1)[1]
        tail = rest.split("]\n", 1)[1] if "weeks = [" in rest else ""
        before = rest.split("weeks = [")[0]
        toml.write_text("\n".join(head) + "\n[schedule]" + before + "weeks = [\n" + "".join(f"  {json.dumps(w)},\n" for w in out["weeks"]) + "]\n" + tail)


def apply(r, files):
    path = ROOT / (files[r["id"]] + ".json")
    d = json.loads(path.read_text())
    if "group" in d:
        k = d["group"]
        cells = [[w[i:i + k] for i in range(0, len(w), k)] for w in d["weeks"]]
        weeks = rearrange(cells, r, r.get("rounds") or [0] * len(cells))
        plain(path, d, weeks)
        return
    blocks = d.get("blocks")
    rounds = [i for i, b in enumerate(blocks) for _ in range(b)] if blocks else [0] * len(d["weeks"])
    by_lane = any(isinstance(e, dict) and "lane" in e for wk in d["weeks"] for e in wk)
    if by_lane:   # asymmetric draws list only the used lane pairs, each entry naming its own
        n = d["lane_pairs"]
        cells = [[next((e for e in wk if e["lane"] == l + 1), None) for l in range(n)] for wk in d["weeks"]]
        d["weeks"] = [sorted((e for e in wk if e is not None), key=lambda e: e["lane"]) for wk in rearrange(cells, r, rounds)]
    else:
        d["weeks"] = rearrange(d["weeks"], r, rounds)
    d["method"] = (d.get("method", "") + " " + NOTE).strip()
    for key in ("lane_bowlers_off",):
        if key in d:
            n, R = d["lane_pairs"], len(d["weeks"])
            c = Counter()
            for wk in d["weeks"]:
                for l, e in enumerate(wk):
                    gs = [] if e is None else [e["group"]] if isinstance(e, dict) and "group" in e else e["wrapped"] if isinstance(e, dict) else [e]
                    c.update((p, l) for g in gs for p in g)
            d[key] = sum(any(not R // n <= c[p, l] <= -(-R // n) for l in range(n)) for p in range(1, d["players"] + 1))
    path.write_text(dump(d, path))


if __name__ == "__main__":
    files = {s["id"]: s["file"] for s in json.loads((ROOT / "docs" / "schedules.json").read_text())}
    n = 0
    for name in sys.argv[1:]:
        for line in open(name):
            apply(json.loads(line), files)
            n += 1
    print(n, "files written")
