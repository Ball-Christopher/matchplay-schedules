"""Shared helpers (from 41-takeovers/run.py): call ./fast on a draw, seat it, keep the best in work/best.json."""
import json,os,sys,subprocess,fcntl
H=os.path.dirname(os.path.abspath(__file__));Q=os.path.realpath(H+"/../../../qualifying");sys.path.insert(0,Q)
import model
SCH={s["id"]:s for s in json.load(open(Q+"/schemes.json"))["schemes"]}
NESTED={"M8_K4_B10","M8_K4_B11","M8_K4_B12","M10_K4_B10","M10_K4_B11","M10_K5_B7","M10_K5_B8"};SKIP=NESTED|{"M8_K4_B6"}
os.makedirs(H+"/work",exist_ok=True);BEST=H+"/best.json"
def zero(d):return [[[x-1 for x in p] for p in b] for b in d]
def key(d):
    r=model.evaluate(d);r["links"]=model.links(d);return (tuple(r["score"]),model.full_key(r)),r
GATE=json.load(open(H+"/gate.json")) if os.path.exists(H+"/gate.json") else {}
def load():return json.load(open(BEST)) if os.path.exists(BEST) else {}
def current(i):
    b=load().get(i);return zero(SCH[i]["draw"]) if b is None else b["draw"]
def save(i,d,tag):
    if i in SKIP:return False
    kd,r=key(d);st,qr=GATE[i]
    if r["walk"]["stays"]>st or r["walk"]["quick_returns"]>qr:return False
    with open(H+"/work/lock","w") as l:
        fcntl.flock(l,fcntl.LOCK_EX);b=load();old,_=key(zero(SCH[i]["draw"]) if i not in b else b[i]["draw"])
        if not kd<old:return False
        b[i]=dict(draw=d,how=tag);t=BEST+".tmp";json.dump(b,open(t,"w"));os.replace(t,BEST)
    return True
def fast(i,d,secs,mode,seed,sym=0,wl=0.0,caps=None,env=None):
    s=SCH[i];M,K,B=s["M"],s["K"],s["B"];st,qr=GATE[i]
    inp=" ".join(map(str,caps or key(d)[0][0]))+"\n"+" ".join(str(x) for b in d for p in b for x in p)
    for z in range(3):
        o=subprocess.run(["nice","-n","10",H+"/share42fast",*map(str,(M,K,B,seed,secs,mode,st,qr,wl,sym))],input=inp,capture_output=True,text=True,env={**os.environ,**(env or {})})
        if o.stdout:break
        print('fast failed',i,secs,mode,seed,env,o.returncode,o.stderr[:200],flush=True)
    L=o.stdout.split("\n");k=list(map(int,L[0].split()));v=[list(map(int,L[1+b].split())) for b in range(B)]
    return k,[[r[p*K:p*K+K] for p in range(M)] for r in v],o.stderr.strip()
def best_order(i,d,lim=10**8):
    s=SCH[i];P=[[next(p for p,g in enumerate(b) if x in g) for x in range(s["M"]*s["K"])] for b in d]
    o=subprocess.run(["nice","-n","10",H+"/share42order",*map(str,(s["M"],s["K"],s["B"],*GATE[i],lim))],input=" ".join(str(x) for r in P for x in r),capture_output=True,text=True).stdout.strip()
    return o,[d[t] for t in map(int,o.split("|")[1].split())]
