"""relay.py SECONDS [ids]: lanes and block order for the groups of every draw we hold (new, published, archived results folders tied on
the ten fields); W workers. Gains are saved."""
from sweep import *
import glob
def cands(i):
    out=[];cur=current(i);best=key(cur)[0];ds=[cur,zero(SCH[i]["draw"])]
    for f in("opt","astra","walk","succession","sharing","links"):
        p=f"{Q}/results/{f}/{i}.json"
        if os.path.exists(p):
            d=json.load(open(p))["draw"];z=min(x for b in d for g in b for x in g);ds.append([[[x-z for x in g] for g in b] for b in d])
    seen=set()
    for d in ds:
        if key(d)[0][0]>best[0]:continue
        s=frozenset(frozenset(frozenset(g) for g in b) for b in d)
        if s in seen:continue
        seen.add(s);out.append(d)
    return out
def work(a):
    i,secs=a;s=SCH[i];M,K,B=s["M"],s["K"],s["B"];res=[]
    for d in cands(i):
        inp=" ".join(str(x) for b in d for g in b for x in g)
        L=subprocess.run(["nice","-n","10",H+"/relay",*map(str,(M,K,B,1,secs,*gate(s)))],input=inp,capture_output=True,text=True).stdout.split("\n");ok=False
        if len(L)>B+1:
            v=[list(map(int,l.split())) for l in L[1:B+1]];ok=save(i,[[r[p*K:p*K+K] for p in range(M)] for r in v],"relay.c")
        res.append(L[0]+(" SAVED" if ok else ""))
    return i,res
if __name__=="__main__":
    ids=sys.argv[2:] or [i for i in SCH if SCH[i]["B"]>=5 and i not in NESTED and SCH[i]["K"]>2]
    with Pool(int(os.environ.get("W","1"))) as p:
        for i,r in p.imap_unordered(work,[(i,float(sys.argv[1])) for i in ids]):print(i,"\n   ".join(r),flush=True)
