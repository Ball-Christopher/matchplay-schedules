"""Steps 1 and 2a: every renumbering, then every admissible block order. run_orders.py MAXPERMS -> work/orders.json"""
from common import *
from concurrent.futures import ThreadPoolExecutor
import time
src=json.load(open(H+"/work/best.json")) if len(sys.argv)>2 else {}
def one(i):
    s=SCH[i];d=src[i]["draw"] if i in src else zero(s["draw"]);r=full(d);t=time.time();w=r["walk"];c=r["succession"]
    p=subprocess.run(["nice","-n","10",H+"/work/walk43orders",*map(str,(s["M"],s["K"],s["B"],w["stays"],w["quick_returns"],c["succ_max"],c["succ_sum"],sys.argv[1]))],input=flat(d),capture_output=True,text=True)
    L=[list(map(int,l.split())) for l in p.stdout.strip().split("\n")];a=L[0]
    d1=renum(d,L[1]);d2=renum([d[t] for t in L[2]],L[3]);r1,r2=full(d1),full(d2)
    assert list(wk(r1))==a[:3] and list(wk(r2))==a[3:6] and high(r1)==high(r),i
    assert all(x<=y for x,y in zip(high(r2),high(r))),i
    o=dict(before=wk(r),renum=wk(r1),order=wk(r2),orders=a[6],complete=bool(a[7]),perms=a[8],d1=d1,d2=d2)
    print(i,o["before"],o["renum"],o["order"],"orders",a[6],"complete" if a[7] else "CUT","%.0fs"%(time.time()-t),flush=True);return i,o
if __name__=="__main__":
    with ThreadPoolExecutor(4) as ex:R=dict(ex.map(one,IDS))
    json.dump(R,open(H+("/work/orders2.json" if src else "/work/orders.json"),"w"))
    print(len(R),"sizes; better by renumbering",sum(tuple(o["renum"])<tuple(o["before"]) for o in R.values()),"by order too",sum(tuple(o["order"])<tuple(o["before"]) for o in R.values()),"orders complete",sum(o["complete"] for o in R.values()))
