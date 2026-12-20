"""Score every published qualifying draw on the link measures (model.links)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../qualifying"))
import model
S = json.load(open(os.path.join(HERE, "../../qualifying/schemes.json")))["schemes"]
rows = []
for s in S:
    d = [[[x - 1 for x in pr] for pr in blk] for blk in s["draw"]]
    c = model.links(d)
    rows.append({"id": s["id"], "M": s["M"], "K": s["K"], "B": s["B"], **c})
json.dump(rows, open(os.path.join(HERE, "library_links.json"), "w"), indent=0)
multi = [r for r in rows if r["B"] >= 2]
split = [r for r in multi if r["groups"] > 1]
unl = [r for r in multi if r["unlinked"] > 0]
# a draw can link every two pairs only if bowlers x C(B,2) >= C(M,2) (with B <= M)
from math import comb
possible = [r for r in unl if r["M"] * r["K"] * comb(min(r["B"], r["M"]), 2) >= comb(r["M"], 2)]
print(f"{len(multi)} draws with 2+ blocks; {len(split)} split into groups; {len(unl)} with unlinked pairs, "
      f"{len(possible)} of which could link every two pairs by counting")
print("split:", [r["id"] for r in split])
print("unlinked but linkable by counting:", [(r["id"], r["unlinked"]) for r in possible])
print("unlinked and not linkable by counting:", [r["id"] for r in unl if r not in possible])
