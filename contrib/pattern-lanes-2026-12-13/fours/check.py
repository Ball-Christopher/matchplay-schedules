#!/usr/bin/env python3
"""Independent check of the pattern-lane schedules.  Reads only the JSON files.

usage: python3 check.py [v20.json v32.json ...]      (default: every vNN.json beside this file)

For each file it recounts, from the flat week lists alone:
 1. meetings of every couple over the season (must all equal "lambda");
 2. couples meeting twice inside one oil pattern (must be 0);
 3. season visits of every bowler to every lane pair (must be floor or ceil of weeks/L);
 4. excess visits per pattern: over bowlers and lane pairs, visits above ceil(b/L) plus
    visits below floor(b/L), b = weeks in the pattern (0 = every lane pair at most once,
    and exactly once when b = L);
 5. bowlers on the same lane pair in two consecutive weeks (whole season);
 6. repeated foursomes (appearances after the first);
 7. worst prefix spread (max - min couple meetings after each week);
 8. couples that meet in two consecutive weeks;
 9. lane-pair movement between consecutive weeks (mean and largest |change|).
Exit status 1 if any of the hard requirements 1-3 fails.
"""
import sys, json, glob, os
from itertools import combinations
from collections import Counter


def check(path):
    d = json.load(open(path))
    v, k, lam, weeks = d["players"], d["group"], d["lambda"], d["weeks"]
    blocks = d.get("blocks") or d.get("oil_blocks") or [len(weeks)]
    L = v // k
    ok = True
    assert sum(blocks) == len(weeks), "blocks do not add up to the number of weeks"
    print(f"== {os.path.basename(path)}: {v} bowlers, {len(weeks)} weeks, {L} lane pairs, patterns {blocks}")
    lane = []                                    # lane[w][bowler] -> lane pair index
    groups = []                                  # groups[w][l] -> frozenset
    for w, row in enumerate(weeks):
        assert sorted(row) == list(range(1, v + 1)), f"week {w + 1} is not a partition of 1..{v}"
        gs = [frozenset(row[k * l:k * l + k]) for l in range(L)]
        groups.append(gs)
        lane.append({p: l for l, g in enumerate(gs) for p in g})
    starts = [sum(blocks[:i]) for i in range(len(blocks))]
    block_of = [max(i for i, s in enumerate(starts) if s <= w) for w in range(len(weeks))]

    # 1, 7
    meet = Counter({c: 0 for c in combinations(range(1, v + 1), 2)})
    worst_spread = 0; spread_weeks = 0
    for gs in groups:
        for g in gs:
            for c in combinations(sorted(g), 2): meet[c] += 1
        sp = max(meet.values()) - min(meet.values())
        worst_spread = max(worst_spread, sp); spread_weeks += sp >= 3
    hist = Counter(meet.values())
    good1 = set(hist) == {lam}
    ok &= good1
    print(f" 1 couple meetings over the season: {dict(sorted(hist.items()))}  -> {'OK' if good1 else 'FAIL'}")

    # 2
    rep_in_block = 0
    for b in range(len(blocks)):
        c = Counter()
        for w in range(starts[b], starts[b] + blocks[b]):
            for g in groups[w]:
                for cpl in combinations(sorted(g), 2): c[cpl] += 1
        rep_in_block += sum(x - 1 for x in c.values() if x > 1)
    ok &= rep_in_block == 0
    print(f" 2 couples meeting twice inside a pattern: {rep_in_block}  -> {'OK' if rep_in_block == 0 else 'FAIL'}")

    # 3
    lo, hi = len(weeks) // L, -(-len(weeks) // L)
    season = Counter((p, lane[w][p]) for w in range(len(weeks)) for p in range(1, v + 1))
    vals = Counter(season.get((p, l), 0) for p in range(1, v + 1) for l in range(L))
    good3 = all(lo <= x <= hi for x in vals)
    ok &= good3
    print(f" 3 season visits per (bowler, lane pair): {dict(sorted(vals.items()))}, allowed {lo}..{hi}  -> {'OK' if good3 else 'FAIL'}")

    # 4
    exc = []; perfect = []
    for b in range(len(blocks)):
        n = blocks[b]; flo, cei = n // L, -(-n // L)
        e = 0; perf = 0
        for p in range(1, v + 1):
            c = Counter(lane[w][p] for w in range(starts[b], starts[b] + n))
            ep = sum(max(0, c.get(l, 0) - cei) + max(0, flo - c.get(l, 0)) for l in range(L))
            e += ep; perf += ep == 0
        exc.append(e); perfect.append(perf)
    print(f" 4 excess visits per pattern: {exc}  total {sum(exc)}   (bowlers with no excess per pattern: {perfect})")

    # 5, 9
    b2b = 0; b2b_in = 0; moves = []
    for w in range(1, len(weeks)):
        for p in range(1, v + 1):
            dl = abs(lane[w][p] - lane[w - 1][p]); moves.append(dl)
            if dl == 0:
                b2b += 1; b2b_in += block_of[w] == block_of[w - 1]
    print(f" 5 same lane pair in consecutive weeks: {b2b}  (inside a pattern {b2b_in}, across a pattern change {b2b - b2b_in})")

    # 6
    fc = Counter(g for gs in groups for g in gs)
    reps = sum(x - 1 for x in fc.values())
    print(f" 6 repeated foursomes: {reps}" + (f"  (multiplicities {dict(Counter(fc.values()))})" if reps else ""))
    print(f" 7 worst prefix spread: {worst_spread}" + (f"  ({spread_weeks} weeks at 3 or more)" if worst_spread > 2 else ""))

    # 8
    cons = 0
    for w in range(1, len(weeks)):
        a = {c for g in groups[w - 1] for c in combinations(sorted(g), 2)}
        b = {c for g in groups[w] for c in combinations(sorted(g), 2)}
        cons += len(a & b)
    print(f" 8 couples meeting in consecutive weeks: {cons}")
    print(f" 9 lane-pair movement between weeks: mean {sum(moves) / len(moves):.2f}, largest {max(moves)}")
    return ok


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(here, "v[0-9][0-9].json")))
    res = [check(f) for f in files]
    sys.exit(0 if all(res) else 1)
