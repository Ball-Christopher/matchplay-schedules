"""write links/*.json from work/best.json"""
from run import *
import shutil
os.makedirs(H+"/links",exist_ok=True)
for i,b in load().items():
    first=[x for p in b["draw"][0] for x in p];r={a:k+1 for k,a in enumerate(first)};d=[[[r[x] for x in p] for p in blk] for blk in b["draw"]]
    old=key(zero(SCH[i]["draw"]))[0];new,q=key(zero(d))
    assert new<old and q["walk"]["stays"]<=gate(SCH[i])[0] and q["walk"]["quick_returns"]<=gate(SCH[i])[1]
    json.dump({"id":i,"draw":d,"source":"contrib/issues-2026-12-22/41-takeovers"},open(f"{H}/links/{i}.json","w"))
