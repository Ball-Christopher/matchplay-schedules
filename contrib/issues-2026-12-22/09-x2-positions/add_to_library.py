"""Put the chosen draws into 3way/ and 4way/ (run from the repository root). Old files go to archive/2026-12-22."""
import json, os, re, shutil
from collections import Counter
from itertools import combinations
D = "contrib/issues-2026-12-22/09-x2-positions/"
MSG = "Bowling order (and round 2 names) redone on 22 December 2026 so running position counts stay within 1: contrib/issues-2026-12-22/09-x2-positions."
def put(name, src, cut=None):
    new = json.load(open(D + src)); W = new["weeks"][:cut]; d = json.load(open(name + ".json")); k = d["group"]; N = d["players"]; n = N // k
    if cut is None and "moves" not in name or not os.path.exists("archive/2026-12-22/" + name + ".json"):
        os.makedirs("archive/2026-12-22/" + os.path.dirname(name), exist_ok=True)
        if name not in ("4way/v12_x2", "4way/v12_moves", "4way/v12_moves_x2"):
            for e in (".json", ".toml"): shutil.copy(name + e, "archive/2026-12-22/" + name + e)
    R = range(1, N + 1); L = {p: [0]*n for p in R}; Q = {p: [0]*k for p in R}; m = Counter(); ps = []; pp = []
    for w in W:
        for i, p in enumerate(w): L[p][i//k] += 1; Q[p][i%k] += 1
        for i in range(0, N, k): m.update(combinations(sorted(w[i:i+k]), 2))
        v = [m[c] for c in combinations(R, 2)]; ps.append(max(v)-min(v)); pp.append(max(max(c)-min(c) for c in Q.values()))
    assert max(pp) == 1 and len(set(m.values())) == 1 and len(m) == N*(N-1)//2
    lo, hi = len(W)//n, -(-len(W)//n); off = {str(p): c for p, c in L.items() if min(c) < lo or max(c) > hi}
    G = lambda ws: {frozenset(w[i:i+k]) for w in ws for i in range(0, N, k)}; h = len(W)//2
    fresh = dict(lane_counts={str(p): c for p, c in L.items()}, position_counts={str(p): c for p, c in Q.items()}, prefix_spread=ps, prefix_position_spread=pp,
                 lane_off=off, lane_balance_exact=not off, lane_off_bowlers=len(off), repeated_groups=len(G(W[:h]) & G(W[h:])))
    d["weeks"] = W
    for key in fresh:
        if key in d: d[key] = fresh[key]
    old_b = d.get("blocks") or d.get("oil_blocks"); b = new.get("blocks") or new.get("oil_blocks")
    if b and old_b and b != old_b: d["blocks" if "blocks" in d else "oil_blocks"] = b
    if MSG not in d.get("method", ""): d["method"] = (d.get("method", "") + " " + MSG).strip()
    json.dump(d, open(name + ".json", "w"))
    t = open(name + ".toml").read(); head, _ = t.split("[schedule]"); lines = [l for l in head.rstrip("\n").split("\n") if MSG not in l]
    if b and old_b and b != old_b:
        lines = [l for l in lines if not re.match(r"#\s+block \d+:", l)]
        lines = [re.sub(r"\d+( \+ \d+)+ = \d+ weeks", " + ".join(map(str, b)) + f" = {sum(b)} weeks", l) for l in lines]
    open(name + ".toml", "w").write("\n".join(lines + ["# " + MSG]) + "\n[schedule]\nweeks = [\n" + "".join(f"  {json.dumps(w)},\n" for w in W) + "]\n")
if __name__ == "__main__":
    put("3way/v12_x2", "draws/3way_v12_x2.json"); put("4way/v12_x2", "draws/4way_v12_x2.json")
    put("4way/v12_moves_x2", "draws/4way_v12_moves_x2_round1order.json"); put("4way/v12_moves", "draws/4way_v12_moves_x2_round1order.json", 11)
    for f in ("v20_x2", "v20_oil_x2"): put("4way/" + f, "draws/4way_v20_x2.json")
    put("4way/v32_x2", "draws/4way_v32_x2.json"); put("4way/v32_oil_x2", "other/4way_v32_oil_x2.json")
    put("4way/v36_x2", "other/4way_v36_x2.json"); put("4way/v36_oil_x2", "other/4way_v36_oil_x2.json"); put("3way/v36_x2", "other/3way_v36_x2.json")
    put("4way/v24_x2", "other/4way_v24_x2.json")
