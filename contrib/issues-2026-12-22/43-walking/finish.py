"""Orders + renumberings on every improved draw until nothing changes, then draws/*.json and results.json. finish.py (4 processes)"""
from run_walk import *
import run_orders
from concurrent.futures import ThreadPoolExecutor
def build(d):
    first=[x for p in d[0] for x in p];rel={x:k+1 for k,x in enumerate(first)};return [[[rel[x] for x in p] for p in b] for b in d]
if __name__=="__main__":
    sys.argv[1:]=["60000000000","again"];done={};todo=sorted(best)
    for i,o in json.load(open(H+"/work/orders.json")).items():
        if i not in best:done[i]=o
    while todo:
        run_orders.src=best
        with ThreadPoolExecutor(4) as ex:R=dict(ex.map(run_orders.one,todo))
        nxt=[]
        for i,o in R.items():
            done[i]=o
            if tuple(o["order"])<wk(full(cur(i))):
                assert put(i,o["d2"],"blocks reordered"),i
                nxt.append(i)
        todo=nxt;print("again",todo,flush=True)
    base=json.load(open(H+"/work/orders.json"));res={}
    for f in os.listdir(H+"/draws"):os.remove(H+"/draws/"+f)
    for i in IDS:
        k=wk(full(cur(i)));o=done[i]
        res[i]=dict(before=base[i]["before"],renumbered=base[i]["renum"],published_best_order=base[i]["order"],after=k,after_renum_proved=tuple(o["renum"])==k,after_order_proved=tuple(o["order"])==k and o["complete"],block_orders=o["orders"])
        if i in best:
            res[i]["how"]=best[i]["how"]
            json.dump(dict(id=i,draw=build(best[i]["draw"]),source="contrib/issues-2026-12-22/43-walking: "+best[i]["how"]),open(f"{H}/draws/{i}.json","w"))
    json.dump(res,open(H+"/results.json","w"),indent=0)
    print(len(best),"draws; proved over renumberings",sum(r["after_renum_proved"] for r in res.values()),"and over block orders",sum(r["after_order_proved"] for r in res.values()),"of",len(res))
