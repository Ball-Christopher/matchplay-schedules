"""Step 2b. run_walk.py SECONDS SEED T0lo T0hi [ids] : anneal every size from its best draw so far; keeps gains in work/best.json."""
from common import *
from concurrent.futures import ThreadPoolExecutor
import threading
BEST=H+"/work/best.json";lock=threading.Lock()
best=json.load(open(BEST)) if os.path.exists(BEST) else {}
OLD={i:full(zero(SCH[i]["draw"])) for i in IDS}
def cur(i):return best[i]["draw"] if i in best else zero(SCH[i]["draw"])
def lbs(i):return SCH[i]["walk_lower_bound"]
def put(i,d,how):
    with lock:
        r=full(d)
        if dominates(r,OLD[i]) and wk(r)<wk(full(cur(i))):
            best[i]=dict(draw=d,how=(best[i]["how"]+", " if i in best else "")+how);json.dump(best,open(BEST+".tmp","w"));os.replace(BEST+".tmp",BEST);return True
    return False
def anneal(i,secs,seed,Ta,Tb,fg,prog="walk43",env=None):
    s=SCH[i];d=cur(i);r=full(d);l=r["links"];sc=r["succession"];sh=r["sharing"];w=r["walk"];b=lbs(i)
    a=(s["M"],s["K"],s["B"],seed,secs,fg,w["stays"],w["quick_returns"],Ta,Tb,b["worst_walk"],b["longest_move"],b["total_walk"],sc["succ_sum"],sh["share_over"],sc["succ_max"],sh["share_max"],l["min_link"] if s["B"]<s["M"] else 0,l["max_link"] if s["B"]<s["M"] else 999,l["unlinked"],l["lambda2"])
    p=subprocess.run(["nice","-n","10",H+"/work/"+prog,*map(str,a)],input=" ".join(map(str,r["score"]))+"\n"+flat(d),capture_output=True,text=True,env={**os.environ,**(env or {})})
    L=p.stdout.strip().split("\n")
    if p.returncode:return None,p.stderr
    K=s["K"];v=[list(map(int,x.split())) for x in L[1:]];return [[x[q*K:q*K+K] for q in range(s["M"])] for x in v],p.stderr
def job(i,secs,seed,Ta,Tb):
    b=lbs(i);out=[]
    for fg in (1,0):
        a=wk(full(cur(i)))
        if a[0]==b["worst_walk"]+b["longest_move"] and a[1]==b["worst_walk"] and a[2]==b["total_walk"]:out.append("at bound");break
        d,e=anneal(i,secs*(.3 if fg else .7),seed+fg,Ta,Tb,fg)
        if d is None:out.append(e);continue
        put(i,d,"groups moved" if fg else "bowlers swapped");out.append(e.strip().split("\n")[-1])
    print(i,wk(OLD[i]),"->",wk(full(cur(i))),"bound",tuple(b.values()),out,flush=True)
if __name__=="__main__":
    secs,seed,Ta,Tb=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]);ids=sys.argv[5:] or IDS
    if not best and os.path.exists(H+"/work/orders.json"):
        for i,o in json.load(open(H+"/work/orders.json")).items():
            if tuple(o["renum"])<tuple(o["before"]):put(i,o["d1"],"renumbered")
            put(i,o["d2"],"blocks reordered")
    with ThreadPoolExecutor(int(os.environ.get("WK","4"))) as ex:list(ex.map(lambda i:job(i,secs,seed,Ta,Tb),ids))
    print("improved",len(best))
