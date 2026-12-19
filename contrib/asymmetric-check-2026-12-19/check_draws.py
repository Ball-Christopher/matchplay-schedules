"""Independent recount of the 25-player nine-week draws in contrib/asymmetric-2026-12-15.

Written without reading Astra's checkers. For each draw it checks the structure
(every player once a week, groups of 2-4 on distinct lanes, scored pairs inside
their group) and recounts distinct pairs, pairs after eight weeks, opponents per
player, the 1/2/3-opponent mix, position counts, lane misses and consecutive
returns to the same lane pair. It then compares the recount with the fields
stored in the file.

Run: python3 check_draws.py
"""
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "asymmetric-2026-12-15"


def recount(path):
    d = json.loads(path.read_text())
    weeks = d["weeks"]
    n, W, L = d.get("players", 25), d.get("weeks_count", 9), d.get("lane_pairs", 7)
    assert len(weeks) == W, path.name
    scored_count = Counter()
    after8 = set()
    mix = defaultdict(Counter)
    pos = defaultdict(Counter)
    lanes = defaultdict(list)
    sizes = Counter()
    for w, week in enumerate(weeks):
        seen = []
        used_lanes = set()
        deg = Counter()
        for g in week:
            grp, lane = g["group"], g["lane"]
            assert 2 <= len(grp) <= 4 and len(set(grp)) == len(grp), (path.name, w, grp)
            assert 1 <= lane <= L and lane not in used_lanes, (path.name, w, lane)
            used_lanes.add(lane)
            sizes[(w, len(grp))] += 1
            seen += grp
            for i, p in enumerate(grp):
                pos[p][(len(grp), i)] += 1
                lanes[p].append(lane)
            for a, b in g["scored"]:
                assert a in grp and b in grp and a != b, (path.name, w, grp, a, b)
                e = (min(a, b), max(a, b))
                scored_count[e] += 1
                if w < 8:
                    after8.add(e)
                deg[a] += 1
                deg[b] += 1
        assert sorted(seen) == list(range(1, n + 1)), (path.name, w, "not everyone once")
        for p in range(1, n + 1):
            mix[p][deg[p]] += 1
    allpairs = set(combinations(range(1, n + 1), 2))
    distinct = set(scored_count)
    opp = Counter()
    for a, b in distinct:
        opp[a] += 1
        opp[b] += 1
    off = [p for p in range(1, n + 1) if len(set(lanes[p])) < L]
    over = [p for p in range(1, n + 1) if max(Counter(lanes[p]).values()) > 2]
    returns = sum(lanes[p][i] == lanes[p][i + 1] for p in lanes for i in range(W - 1))
    mixes = Counter(tuple(mix[p][k] for k in (1, 2, 3)) for p in range(1, n + 1))
    # "balanced within each group size": for each size k, a player's seats in
    # k-groups spread over the k places within floor/ceil of seats/k
    def balanced(p):
        for k in (2, 3, 4):
            c = [pos[p][(k, i)] for i in range(k)]
            if max(c) - min(c) > 1:
                return False
        return True
    posok = all(balanced(p) for p in range(1, n + 1))
    res = dict(
        distinct=len(distinct), after8=len(after8),
        full=sum(opp[p] == n - 1 for p in range(1, n + 1)),
        fewest=min(opp[p] for p in range(1, n + 1)),
        off=len(off), over2=len(over), returns=returns,
        mixes=dict(mixes), positions_2_or_3=posok,
        missing=sorted(allpairs - distinct),
        repeated=sorted(e for e, c in scored_count.items() if c >= 2),
        thrice=sorted(e for e, c in scored_count.items() if c >= 3),
    )
    # compare stored fields
    probs = []
    if d.get("distinct_opponent_pairs") not in (None, res["distinct"]):
        probs.append(f"distinct {d['distinct_opponent_pairs']} vs {res['distinct']}")
    for key, mine in (("missing", res["missing"]), ("repeated", res["repeated"]), ("scored_three_times", res["thrice"])):
        if key in d and sorted(tuple(x) for x in d[key]) != [tuple(x) for x in mine]:
            probs.append(f"{key} differs")
    # stored lane_bowlers_off = players outside one-or-two visits to every lane pair
    outside = len(set(off) | set(over))
    if "lane_bowlers_off" in d and d["lane_bowlers_off"] != outside:
        probs.append(f"lane off {d['lane_bowlers_off']} vs {outside}")
    return res, probs


def main():
    bad = 0
    print(f"{'file':28} pairs after8 full fewest off >2 ret pos  mixes")
    for path in sorted(SRC.glob("v25_*.json")):
        w = json.loads(path.read_text()).get("weeks")
        if not w or not isinstance(w[0], list) or not isinstance(w[0][0], dict):
            print(f"{path.name:28} (different layout, skipped)")
            continue
        r, probs = recount(path)
        bad += bool(probs)
        print(f"{path.name:28} {r['distinct']:5} {r['after8']:6} {r['full']:4} {r['fewest']:6} {r['off']:3} {r['over2']:2} "
              f"{r['returns']:3} {str(r['positions_2_or_3'])[0]:3}  {r['mixes']} thrice={len(r['thrice'])}"
              + (f"  STORED MISMATCH: {probs}" if probs else ""))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
