"""One slot of a one-round 32 left empty: every choice scored, the best written. usage: vacant.py ROUND.json OUT NOTE-NAME"""
import json, sys; from pathlib import Path; from measure import m, table
R = Path(__file__).resolve().parents[4]; src, out, nm = sys.argv[1:4]; d = json.loads(Path(src).read_text()); W, B = d["weeks"], d["blocks"]
o = m(json.loads((R/"4way/v32_vacant.json").read_text())["weeks"], 4, 32); S = {p: m(W, 4, p, B) for p in range(1, 33)}
K = ["worst prefix spread", "same lane pair next week", "couples in consecutive weeks", "lane visits off within patterns", "foursomes repeated, all", "threesomes repeated", "worst running lane gap", "sum of prefix spreads", "threesomes inside a foursome", "lane pairs walked"]
for p in S: print(p, [S[p][k] for k in K], S[p]["empty slot's weeks on each lane pair"], S[p]["empty slot, same lane next week"])
p = min(S, key=lambda p: [S[p][k] for k in K]); print("chosen", p); s = lambda x: 32 if x == p else p if x == 32 else x; V = [[s(x) for x in w] for w in W]; n = m(V, 4, 32, B); table({"current": o, "new": n})
ps = []; from itertools import combinations; from collections import Counter; c = Counter()
for w in V:
    for j in range(0, 32, 4): c.update(combinations(sorted(w[j:j+4]), 2))
    a = [c[x] for x in combinations(range(1, 32), 2)]; ps.append(max(a)-min(a))
note = f"{nm} with bowler {p} made the empty slot, renumbered to 32. The slot visits each lane pair 3 or 4 times; real bowlers keep the round's exact lanes, positions and pair counts."
e = {"players": 32, "group": 4, "rounds": 1, "lambda": 3, "weeks": V, "blocks": B, "lane_balance_exact": True, "lane_off_bowlers": 0, "lane_counts": {str(q): [sum(w.index(q)//4 == l for w in V) for l in range(8)] for q in range(1, 33)},
     "position_counts": {str(q): [sum(w.index(q) % 4 == l for w in V) for l in range(4)] for q in range(1, 33)}, "prefix_spread": ps, "method": note, "vacant": 32}
Path(out+".json").write_text(json.dumps(e, indent=1)+"\n")
Path(out+".toml").write_text("# 31 players, 4 per lane pair (one slot empty each week: player 32), every couple meets 3 time(s);\n# lane pairs exact; empty slot rotates over the lane pairs; positions balanced.\n# Oil-pattern blocks (consecutive weeks): "+" + ".join(map(str, B))+" = 31 weeks; no couple meets twice on one pattern.\n# "+note+"\n# Groups of 4 in lane-pair order from first_lane up; within a group: left lane 1st, right lane 1st, left lane 2nd, right lane 2nd.\n[schedule]\nweeks = [\n"+"".join(f"  {json.dumps(w)},\n" for w in V)+"]\n")
