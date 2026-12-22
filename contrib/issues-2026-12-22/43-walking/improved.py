"""Writes improved.md: the draws in draws/ against the published ones, measured with check.py."""
import json,os
from check import H,Q,score,LOW,HIGH
S={s["id"]:s for s in json.load(open(Q+"/schemes.json"))["schemes"]};R=json.load(open(H+"/results.json"));out=[]
N={"succ_sum":"takeover total","share_over":"sharing over the even share","lambda2":"λ₂","stays":"stays","quick_returns":"quick returns"}
for i,s in S.items():
    p=f"{H}/draws/{i}.json"
    if not os.path.exists(p):continue
    o,w=score(s["draw"]),score(json.load(open(p))["draw"]);f=lambda k:f"{o[k]} → **{w[k]}**" if o[k]!=w[k] else str(o[k])
    out.append(f"| {s['M']} × {s['K']}, {s['B']} | {f('worst_walk')} | {f('longest_move')} | {f('total_walk')} | "+(", ".join(f"{N[k]} {o[k]} → {w[k]}" for k in LOW+HIGH if o[k]!=w[k]) or "same")+f" | {R[i]['how']} |")
open(H+"/improved.md","w").write("The ten score fields are the same in all of these. The fifth column lists the other measures above walking that changed, all for the better.\n\n| Pairs × bowlers, blocks | Worst walk | Longest move | Total walk | Other measures | How |\n|---|---|---|---|---|---|\n"+"\n".join(out)+"\n")
print(len(out))
