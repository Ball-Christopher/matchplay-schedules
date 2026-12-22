"""write links/*.json from work/best.json"""
from run import *
for i,b in load().items():
    assert i not in SKIP
    first=[x for p in b["draw"][0] for x in p];r={a:k+1 for k,a in enumerate(first)};d=[[[r[x] for x in p] for p in blk] for blk in b["draw"]]
    assert key(zero(d))[0]<key(zero(SCH[i]["draw"]))[0]
    json.dump({"id":i,"draw":d,"source":"contrib/issues-2026-12-22/42-sharing","how":b["how"]},open(f"{H}/links/{i}.json","w"))
