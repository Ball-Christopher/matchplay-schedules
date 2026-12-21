"""Write the chosen 12-bowler draws into 4way/ (run from the repository root)."""
import json, itertools
from collections import Counter
D = "contrib/issues-2026-12-22/10-same-lane-12/draws/"
SRC = "Same-lane moves plus consecutive-week meetings is the fewest possible (proof: contrib/issues-2026-12-22/10-same-lane-12)."
NOTE = json.load(open("4way/v12.json"))["notes"]
def write(name, draw, head, method, blocks=None, lam=3):
    W = json.load(open(D + draw))["weeks"]
    R = range(1, 13); lane = {p: [0]*3 for p in R}; pos = {p: [0]*4 for p in R}; m = Counter(); ps = []; pp = []
    for w in W:
        for i, p in enumerate(w): lane[p][i//4] += 1; pos[p][i%4] += 1
        for i in (0, 4, 8): m.update(itertools.combinations(sorted(w[i:i+4]), 2))
        v = [m[c] for c in itertools.combinations(R, 2)]; ps.append(max(v)-min(v)); pp.append(max(max(c)-min(c) for c in pos.values()))
    lo, hi = len(W)//3, -(-len(W)//3)
    off = {str(p): c for p, c in lane.items() if min(c) < lo or max(c) > hi}
    d = {"players": 12, "group": 4, "lambda": lam}
    if blocks: d.update(blocks=blocks, block_repeats=27)
    d.update(weeks=W, lane_counts={str(p): c for p, c in lane.items()}, position_counts={str(p): c for p, c in pos.items()},
             prefix_spread=ps, prefix_position_spread=pp, lane_balance_exact=not off, lane_off=off, method=method + " " + SRC, notes=NOTE)
    json.dump(d, open(f"4way/{name}.json", "w"))
    body = "".join(f"  {json.dumps(w)},\n" for w in W)
    open(f"4way/{name}.toml", "w").write("".join(f"# {l}\n" for l in head + [method, SRC,
        "Groups of 4 in lane-pair order from first_lane up; within a group: left lane 1st, right lane 1st, left lane 2nd, right lane 2nd."])
        + "[schedule]\nweeks = [\n" + body + "]\n")
one = "12 bowlers, 4 per lane pair, 11 weeks: every couple meets exactly 3 times. 1 bowler one visit off on lane pairs."
two = "12 bowlers, 4 per lane pair, 22 weeks (two rounds): every couple meets exactly 6 times (3 per round). Lane pairs exact."
if __name__ == "__main__":
    write("v12_oil", "v12_oil_27same_33meet.json", [one, "Oil-pattern blocks: 2 + 3 + 3 + 3 weeks (1-2, 3-5, 6-8, 9-11). Same-block repeat meetings: 27."],
          "The four patterns of the earlier v12_oil with lanes and week order re-laid on 22 December 2026: 27 same-lane moves, was 37. Earlier version: archive/2026-12-22/4way/v12_oil.toml.", [2, 3, 3, 3])
    write("v12_x2", "v12_x2_54same_72meet.json", [two, "Weeks 1-11 are v12 unchanged."],
          "Round 1 is v12. Round 2 re-laid on 22 December 2026: 54 same-lane moves, was 57. Earlier version: archive/2026-12-22/4way/v12_x2.toml.", lam=6)
    write("v12_moves", "v12_24same_36meet.json", [one],
          "Alternative to v12: 24 same-lane moves instead of 27, for 36 consecutive-week meetings instead of 33.")
    write("v12_moves_x2", "v12_x2_newround1_48same_78meet.json", [two, "Weeks 1-11 are v12_moves unchanged."],
          "Alternative to v12_x2: 48 same-lane moves instead of 54, for 78 consecutive-week meetings instead of 72.", lam=6)
