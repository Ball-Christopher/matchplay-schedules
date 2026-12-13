"""Independent checker for the pattern-balanced trios schedules.

Reads only the JSON (players, blocks, weeks) and prints the figures for
requirements 1-9.  No code shared with the search scripts.

usage: python check.py v12.json [v18.json ...]      (no args: every v*.json here)
"""
import glob, json, os, sys
from collections import Counter, defaultdict
from itertools import combinations


def check(path):
    d = json.load(open(path))
    v, blocks, weeks = d["players"], d["blocks"], d["weeks"]
    L, W = v // 3, len(weeks)
    ok = True
    assert d["group"] == 3 and d["lambda"] == 2
    assert W == v - 1, "one round is v-1 weeks"
    assert sum(blocks) == W, "blocks must cover the weeks"
    # every week is a partition of 1..v into L trios
    trios = []
    for w in weeks:
        assert sorted(w) == list(range(1, v + 1)), "week is not a partition"
        trios.append([tuple(sorted(w[3 * l:3 * l + 3])) for l in range(L)])
    block_of = [b for b, n in enumerate(blocks) for _ in range(n)]

    # 1 every couple exactly twice ; 2 never twice in a block
    met = Counter(); inblock = Counter(); last = {}; consec = 0
    worst_spread = 0; spreads = []
    for w, tw in enumerate(trios):
        for t in tw:
            for p in combinations(t, 2):
                met[p] += 1
                inblock[p, block_of[w]] += 1
                if last.get(p) == w - 1:
                    consec += 1
                last[p] = w
        vals = [met[p] for p in combinations(range(1, v + 1), 2)]
        spreads.append(max(vals) - min(vals))
    r1 = sum(1 for p in combinations(range(1, v + 1), 2) if met[p] != 2)
    r2 = sum(c - 1 for c in inblock.values() if c > 1)

    # lanes
    lane = [{x: l for l, t in enumerate(tw) for x in t} for tw in trios]
    lo, hi = (W // L), -(-W // L)
    r3 = 0
    for x in range(1, v + 1):
        c = Counter(lane[w][x] for w in range(W))
        r3 += sum(max(0, c[l] - hi) + max(0, lo - c[l]) for l in range(L))
    r4 = []; off = []
    start = 0
    for b in blocks:
        lo_b, hi_b = b // L, -(-b // L)
        e = 0; o = 0
        for x in range(1, v + 1):
            c = Counter(lane[w][x] for w in range(start, start + b))
            ex = sum(max(0, c[l] - hi_b) + max(0, lo_b - c[l]) for l in range(L))
            e += ex; o += ex > 0
        r4.append(e); off.append(o)
        start += b
    r5 = sum(lane[w][x] == lane[w - 1][x] for w in range(1, W) for x in range(1, v + 1))
    r5_boundary = sum(lane[w][x] == lane[w - 1][x] for w in range(1, W)
                      if block_of[w] != block_of[w - 1] for x in range(1, v + 1))
    allt = Counter(t for tw in trios for t in tw)
    r6 = sum(c - 1 for c in allt.values())
    r7 = max(spreads)
    r8 = consec
    walk = sum(abs(lane[w][x] - lane[w - 1][x]) for w in range(1, W) for x in range(1, v + 1))
    r9 = walk / (v * (W - 1))

    good = r1 == 0 and r2 == 0 and r3 == 0
    print(f"{os.path.basename(path)}: {v} bowlers, {L} lane pairs, {W} weeks, blocks {'+'.join(map(str, blocks))}")
    print(f"  1 couples not meeting exactly twice ........ {r1}   {'ok' if r1 == 0 else 'FAIL'}")
    print(f"  2 same-block repeat meetings ............... {r2}   {'ok' if r2 == 0 else 'FAIL'}")
    print(f"  3 season lane-pair excess .................. {r3}   {'ok' if r3 == 0 else 'FAIL'}")
    print(f"  4 excess visits per block .................. {'/'.join(map(str, r4))}  (total {sum(r4)}; bowlers off per block {'/'.join(map(str, off))})")
    print(f"  5 same lane pair in consecutive weeks ...... {r5}  (of which across a block boundary {r5_boundary})")
    print(f"  6 repeated trios ........................... {r6}")
    print(f"  7 worst spread of couple meetings .......... {r7}  (weeks at spread 2: {sum(s == 2 for s in spreads)}, above 2: {sum(s > 2 for s in spreads)})")
    print(f"  8 couples meeting in consecutive weeks ..... {r8}")
    print(f"  9 mean |lane change| between weeks ......... {r9:.2f}  (random would be about {(L * L - 1) / (3 * L):.2f})")
    return good


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(here, "v*.json")), key=lambda p: int(''.join(ch for ch in os.path.basename(p) if ch.isdigit())))
    res = [check(f) for f in files]
    sys.exit(0 if all(res) else 1)
