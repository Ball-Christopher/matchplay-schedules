"""Moves that keep a bowler on the same lane pair, in the 15- and 16-bowler files,
against the bounds in README.md. Run: python3 check_stays.py"""
import json, os
from itertools import combinations
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../..")
for name, path, bound in (("4w16", "4way/v16.json", 16), ("4w16-vacant", "4way/v16_vacant.json", 12),
                          ("4w16-x2", "4way/v16_x2.json", 32), ("hy15-0-1-4", "hybrid/files/v15_0-1-4_mixed.json", 12),
                          ("hy16-0-0-15-x3", "hybrid/seasons/v16_15w_0-0-15.json", 48)):
    d = json.load(open(os.path.join(R, path)))
    W = [[w[i:i + 4] for i in range(0, len(w), 4)] if isinstance(w[0], int) else w for w in d["weeks"]]
    W = [[[x for x in g if x != d.get("vacant")] for g in w] for w in W]
    for i in range(0, len(W), 5):      # each round: every couple exactly once
        met = [e for w in W[i:i + 5] for g in w for e in combinations(sorted(g), 2)]
        n = sum(map(len, W[0])); assert len(met) == len(set(met)) == n * (n - 1) // 2
    at = [{x: p for p, g in enumerate(w) for x in g} for w in W]
    stays = sum(at[t][x] == at[t - 1][x] for t in range(1, len(W)) for x in at[0])
    assert stays >= bound
    print(f"{name}: {stays} of {len(at[0]) * (len(W) - 1)} moves, bound {bound}{' (met)' if stays == bound else ''}")
