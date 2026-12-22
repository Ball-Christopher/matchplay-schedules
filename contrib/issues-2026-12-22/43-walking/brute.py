"""Slow check of orders.cpp's block-order claim, on the published draws with up to 6 pairs and 5 blocks: every block order scored with
check.py, those no worse on takeovers, stays and quick returns kept, and each given every renumbering.
  uv run -q --with numpy python brute.py"""
import json
from itertools import permutations
from check import H,Q,score,best_names
S={s["id"]:s for s in json.load(open(Q+"/schemes.json"))["schemes"]};R=json.load(open(H+"/results.json"));n=0
for i,z in R.items():
    s=S[i];d=s["draw"]
    if s["M"]>6 or s["B"]>5:continue
    o=score(d);b=(999,);c=0
    for q in permutations(range(s["B"])):
        if q[0]>q[-1]:continue
        e=[d[t] for t in q];w=score(e)
        if all(w[k]<=o[k] for k in ("succ_max","succ_sum","stays","quick_returns")):c+=1;b=min(b,best_names(e))
    assert b==tuple(z["published_best_order"]),(i,b,z);n+=1
print(n,"sizes: every admissible block order and renumbering gives the same best walk as orders.cpp")
