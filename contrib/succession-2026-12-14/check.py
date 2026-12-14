"""Independent check of the takeover figures in qualifying/schemes.json (no model.py).

For every bowler a in every block u, everyone who bowled on a's pair in any
earlier block is someone a takes over from.  Recomputes succ_max, succ_sum and
succ_odd and compares with the stored values; also checks each block seats
every bowler once and lane-pair visits stay within floor/ceil(B/M).

    python3 check.py [schemes.json]
"""
import json, sys
from collections import Counter
from pathlib import Path
path = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "qualifying" / "schemes.json"
bad = 0
for s in json.load(open(path))["schemes"]:
    M, K, B, D = s["M"], s["K"], s["B"], s["draw"]
    N = M * K
    ok = all(sorted(x for pr in blk for x in pr) == list(range(1, N + 1)) for blk in D)
    lo, hi = B // M, -(-B // M)
    for x in range(1, N + 1):
        c = Counter(p for blk in D for p, pr in enumerate(blk) if x in pr)
        ok &= all(lo <= c[p] <= hi for p in range(M))
    over = Counter()
    history = [[] for _ in range(M)]         # bowlers seen on each pair so far
    for blk in D:
        for p, pr in enumerate(blk):
            for a in pr:
                for b in history[p]:
                    if b != a: over[a, b] += 1
        for p, pr in enumerate(blk):
            history[p].extend(pr)
    gaps = [abs(over[a, b] - over[b, a]) for a in range(1, N + 1) for b in range(a + 1, N + 1)]
    odd = sum((over[a, b] + over[b, a]) % 2 for a in range(1, N + 1) for b in range(a + 1, N + 1))
    got = dict(succ_max=max(gaps), succ_sum=sum(gaps), succ_odd=odd)
    if not ok or got != s.get("succession"):
        bad += 1; print("MISMATCH", s["id"], got, s.get("succession"))
print(f"checked, {bad} mismatches")
sys.exit(1 if bad else 0)
