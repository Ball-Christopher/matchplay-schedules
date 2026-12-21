"""designs.txt: the five designs, then the library's 4w12, 4w12-vacant, 4w12-oil, 4w12-x2 round 2 (groups of each player, week by week)."""
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../..")
J = lambda p: json.load(open(os.path.join(R, p)))
D = [[["0123456789TE".index(c) for g in w for c in g] for w in d] for d in J("contrib/astra-2026-11-24/results/designs12.json")]
for f, s in (("v12", 0), ("v12_vacant", 0), ("v12_oil", 0), ("v12_x2", 11)):
    D.append([[x-1 for x in w] for w in J(f"4way/{f}.json")["weeks"][s:s+11]])
with open("designs.txt", "w") as h:
    print(len(D), file=h)
    for d in D:
        for w in d: print(*[w.index(x)//4 for x in range(12)], file=h)
