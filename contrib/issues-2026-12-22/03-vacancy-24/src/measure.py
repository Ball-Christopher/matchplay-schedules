"""Every measure the library scores for a plain 4-way file, from the weeks alone. python3 measure.py FILE..."""
import json, sys
from collections import Counter
from itertools import combinations

def load(f):
    d = json.load(open(f)); k = d["group"]
    return [[w[i:i+k] for i in range(0, len(w), k)] for w in d["weeks"]], d

def cuts(W, vac=None):
    """Fewest clash-free runs, in this order (greedy is optimal)."""
    out, seen, n = [], set(), 0
    for w in W:
        c = {x for g in w for x in combinations(sorted(set(g) - {vac}), 2)}
        if c & seen: out.append(n); n = 0; seen = set()
        seen |= c; n += 1
    return out + [n]

def measure(W, vac=None, blocks=None):
    n = max(max(g) for g in W[0]); L = len(W[0]); T = len(W)
    P = [p for p in range(1, n + 1) if p != vac]; k = len(W[0][0])
    at = [{p: (l, q) for l, g in enumerate(w) for q, p in enumerate(g)} for w in W]
    m = Counter({c: 0 for c in combinations(P, 2)}); lane = {p: [0]*L for p in P}; pos = {p: [0]*k for p in P}
    sp, lg, bw3, pg = [], [], 0, []; opp = 0; last = {}
    for t, w in enumerate(W):
        for g in w:
            for c in combinations(sorted(set(g) - {vac}), 2):
                m[c] += 1; opp += last.get(c) == t - 1; last[c] = t
        for p in P: lane[p][at[t][p][0]] += 1; pos[p][at[t][p][1]] += 1
        sp.append(max(m.values()) - min(m.values()))
        gaps = [max(x) - min(x) for x in lane.values()]; lg.append(max(gaps)); bw3 += sum(x > 2 for x in gaps)
        pg.append(max(max(x) - min(x) for x in pos.values()))
    foe = Counter(frozenset(g) - {vac} for w in W for g in w)
    r = {"meet": sorted(set(m.values())), "lane_off": sum(any(not T//L <= x <= -(-T//L) for x in lane[p]) for p in P),
         "pos_off": sum(any(not T//k <= x <= -(-T//k) for x in pos[p]) for p in P),
         "spread": max(sp[:-1]), "weeks_spread3+": sum(x > 2 for x in sp), "spread_sum": sum(sp),
         "lane_gap": max(lg), "weeks_gap3+": sum(x > 2 for x in lg), "bowler_weeks_gap3+": bw3,
         "stay": sum(at[t][p][0] == at[t-1][p][0] for t in range(1, T) for p in P), "same_opp_next": opp,
         "repeat_groups": sum(c - 1 for c in foe.values()), "walk_total": sum(abs(at[t][p][0] - at[t-1][p][0]) for t in range(1, T) for p in P),
         "pos_gap": max(pg), "weeks_posgap2+": sum(x > 1 for x in pg), "patterns": len(cuts(W, vac))}
    r["walk"] = round(r["walk_total"] / (len(P)*(T-1)), 3)
    if vac: s = [sum(vac in w[l] for w in W) for l in range(L)]; r["slot_visits"] = s; r["slot_stay"] = sum(at[t][vac][0] == at[t-1][vac][0] for t in range(1, T))
    b = blocks or cuts(W, vac); a = exc = 0
    for x in b:
        for p in P:
            c = Counter(at[t][p][0] for t in range(a, a + x)); exc += sum(max(0, c[l] + 0 - -(-x//L)) + max(0, x//L - c[l]) for l in range(L))
        a += x
    r["pattern_lane_excess"] = exc; r["blocks"] = b
    return r

if __name__ == "__main__":
    R = []
    for f in sys.argv[1:]:
        W, d = load(f); R.append(measure(W, d.get("vacant"), d.get("blocks")))
    print("| Measure | " + " | ".join(f.split("/")[-1][:-5] for f in sys.argv[1:]) + " |\n|" + "---|" * (len(R) + 1))
    for key in dict.fromkeys(k for r in R for k in r): print("| " + key + " | " + " | ".join(str(r.get(key, "")) for r in R) + " |")
