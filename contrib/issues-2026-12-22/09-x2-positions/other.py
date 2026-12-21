"""The same one-second renaming for the other two-round files whose gap is 2 (not part of the issue)."""
import json
from rename import *; from finish import finish
(H/"other").mkdir(exist_ok=True)
for f in "3way/v18_x2 3way/v18_oil_x2 3way/v24_x2 3way/v24_oil_x2 3way/v30_x2 3way/v30_oil_x2 3way/v36_x2 4way/v20_oil_x2 4way/v24_x2 4way/v24_oil_x2 4way/v32_oil_x2 4way/v36_x2 4way/v36_oil_x2".split():
    d, A, B, k, v, miss = load(f); r1 = {frozenset(g) for w in A for g in w}; rep = sum(frozenset(g) in r1 for w in B for g in w)
    st, s, t = solve(A, B, miss, k, v, limits(A, B, v), 40, repeats=rep or True); print(f, "repeats allowed", rep, st, round(t, 1), flush=True)
    if s:
        e = {"players": v, "group": k, "lambda": d["lambda"], "weeks": finish(f, A+[[tuple(s[p] for p in g) for g in w] for w in B])}
        if d.get("blocks"): e["blocks"] = d["blocks"]
        json.dump(e, open(H/"other"/(f.replace("/", "_")+".json"), "w"))
