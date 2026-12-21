"""Independent check: every measure from the weeks alone (standard library only, no code shared with the search).
usage: compare.py [-v]"""
import json, sys, os
from itertools import combinations, accumulate
from collections import Counter
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "../../..")
def measure(d):
    k, v, W = d["group"], d["players"], d["weeks"]; L = v//k; T = len(W); n = T//2; P = range(1, v+1)
    assert all(sorted(w) == list(P) for w in W)
    G = [[frozenset(w[i:i+k]) for i in range(0, v, k)] for w in W]; at = [{p: i//k for i, p in enumerate(w)} for w in W]
    ce = [frozenset(frozenset(c) for g in w for c in combinations(g, 2)) for w in G]
    met = Counter(); lane = {p: [0]*L for p in P}; pos = {p: [0]*k for p in P}; sp, lg, pg = [], 0, []
    for t in range(T):
        met.update(ce[t]); c = [met[frozenset(x)] for x in combinations(P, 2)]; sp.append(max(c)-min(c))
        for i, p in enumerate(W[t]): lane[p][i//k] += 1; pos[p][i % k] += 1
        lg = max(lg, max(max(x)-min(x) for x in lane.values())); pg.append(max(max(x)-min(x) for x in pos.values()))
    ok = lambda c, m: all(m//len(x) <= y <= -(-m//len(x)) for x in c.values() for y in x)
    run, seen, gr = 0, set(), []
    for s in ce:
        if s & seen: gr.append(run); run, seen = 0, set()
        seen |= s; run += 1
    gr.append(run); B = d.get("blocks")
    m = {"couples equal": len(set(c)) == 1, "bowlers off (lanes)": sum(not ok({p: x}, T) for p, x in lane.items()), "season positions even": ok(pos, T),
         "worst prefix spread": max(sp), "sum of prefix spreads": sum(sp), "worst running lane gap": lg,
         "groups repeated, all": sum(c-1 for c in Counter(g for w in G for g in w).values()), "groups of round 1 again": sum(g in {h for w in G[:n] for h in w} for w in G[n:] for g in w),
         "same lane next week": sum(at[t][p] == at[t-1][p] for t in range(1, T) for p in P), "couples, consecutive weeks": sum(len(ce[t] & ce[t-1]) for t in range(1, T)),
         "lane pairs walked": sum(abs(at[t][p]-at[t-1][p]) for t in range(1, T) for p in P), "clash-free patterns (greedy)": len(gr)}
    if B:
        ex = cl = 0
        for a, b in zip(accumulate([0]+B), B):
            cl += sum(x-1 for x in Counter(c for s in ce[a:a+b] for c in s).values())
            for p in P: q = Counter(at[t][p] for t in range(a, a+b)); ex += sum(max(0, q[l]-(-(-b//L)))+max(0, b//L-q[l]) for l in range(L))
        m["patterns"] = "+".join(map(str, B)); m["repeat meetings on a pattern"] = cl; m["lane visits off within patterns"] = ex
    m["worst running position gap"] = max(pg); m["weeks with position gap over 1"] = sum(x > 1 for x in pg); m["spread by week"] = sp
    return m
def show(name, o, d):
    n = len(o["weeks"])//2; a, b = measure(o), measure(d)
    print(f"\n{name}: round 1 identical {o['weeks'][:n] == d['weeks'][:n]}, round 1 groups and lanes identical {all(set(x[i:i+o['group']]) == set(y[i:i+o['group']]) for x, y in zip(o['weeks'][:n], d['weeks'][:n]) for i in range(0, o['players'], o['group']))}")
    for x in a:
        if x == "spread by week": print("  prefix spread by week", "same" if a[x] == b[x] else f"differs\n    {a[x]}\n    {b[x]}"); continue
        if a[x] != b[x] or "-v" in sys.argv: print(f"  {x:34}{a[x]!s:>28}{b[x]!s:>28}", "" if a[x] == b[x] else "  <-- changed")
if __name__ == "__main__":
    # every draw in draws/ and other/ against its library file; -v prints unchanged measures too
    for sub in ("draws", "other"):
        for f in sorted(os.listdir(f"{H}/{sub}")) if os.path.isdir(f"{H}/{sub}") else []:
            i = f[:-5].replace("_round1order", "").replace("_sameorder", ""); show(f"{sub}/{f}", json.load(open(f"{R}/{i[:4]}/{i[5:]}.json")), json.load(open(f"{H}/{sub}/{f}")))
