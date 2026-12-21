"""Can round 1's last week share an oil pattern with round 2's first one? Under any renaming this needs a run of
round 2's weeks whose unmet couples contain six disjoint foursomes (a further clash-free week). Exhaustive."""
from itertools import combinations
from measure import load, cuts
def classes(run):
    met = {c for w in run for g in w for c in combinations(sorted(g), 2)}
    K = [q for q in combinations(range(1, 25), 4) if not any(c in met for c in combinations(q, 2))]
    by = {p: [q for q in K if p in q] for p in range(1, 25)}; n = 0
    def go(used):
        nonlocal n
        p = next((p for p in range(1, 25) if p not in used), None)
        if p is None: n += 1; return
        for q in by[p]:
            if not used & set(q): go(used | set(q))
    go(frozenset()); return len(K), n
Q = "../../../../4way/"
O, d = load(Q + "v24_oil.json"); a = 0
for b in d["blocks"]: print("oil pattern weeks", a + 1, "-", a + b, "unmet foursomes, extra weeks:", classes(O[a:a+b])); a += b
b0 = O[:6]; print("control: pattern 1 without its last week must be extendable:", classes(b0[:5]))
W, _ = load(Q + "v24_even.json")
for run in ([0,1,2,3,6], [16,17,18,19,20], [16,17,18,19], [0,1,2,3]): print("even weeks", [x+1 for x in run], classes([W[i] for i in run]))
