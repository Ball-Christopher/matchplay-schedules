"""Shared helpers: call ./sa on a draw, add seats if they were ignored, keep the best in work/best.json."""
import json,os,sys,subprocess,fcntl
H=os.path.dirname(os.path.abspath(__file__));Q=os.path.realpath(H+"/../../../qualifying");sys.path.insert(0,Q)
import model
SCH={s["id"]:s for s in json.load(open(Q+"/schemes.json"))["schemes"]}
NESTED={"M8_K4_B10","M8_K4_B11","M8_K4_B12","M10_K4_B10","M10_K4_B11","M10_K5_B7","M10_K5_B8"}
os.makedirs(H+"/work",exist_ok=True);BEST=H+"/work/best.json"
def zero(d):return [[[x-1 for x in p] for p in b] for b in d]
def key(d):
    r=model.evaluate(d);r["links"]=model.links(d);return (tuple(r["score"]),model.full_key(r)),r
GATE=json.load(open(H+"/gate.json"))   # what build_schemes.py allows (gate.py)
def gate(s):return tuple(GATE[s["id"]])
def load():
    return json.load(open(BEST)) if os.path.exists(BEST) else {}
def current(i):
    b=load().get(i);return zero(SCH[i]["draw"]) if b is None else b["draw"]
def save(i,d,tag):
    """keep d if it beats the stored best and the library on (ten fields, full_key) within the stay/return limits"""
    kd,r=key(d);st,qr=gate(SCH[i])
    if r["walk"]["stays"]>st or r["walk"]["quick_returns"]>qr:return False
    with open(H+"/work/lock","w") as l:
        fcntl.flock(l,fcntl.LOCK_EX);b=load();old,_=key(zero(SCH[i]["draw"]) if i not in b else b[i]["draw"])
        if not kd<old:return False
        b[i]=dict(draw=d,how=tag);t=BEST+".tmp";json.dump(b,open(t,"w"));os.replace(t,BEST)
    return True
def sa(i,d,secs,mode,seed,sym=0,wl=0.25,caps=None,gt=None,prog="sa"):
    s=SCH[i];M,K,B=s["M"],s["K"],s["B"];st,qr=gt or gate(s)
    inp=" ".join(map(str,caps or key(d)[0][0]))+"\n"+" ".join(str(x) for b in d for p in b for x in p)
    o=subprocess.run(["nice","-n","10",H+"/"+prog,*map(str,(M,K,B,seed,secs,mode,st,qr)+((sym,wl) if prog=="sa" else (wl,sym)))],input=inp,capture_output=True,text=True)
    L=o.stdout.split("\n");k=list(map(int,L[0].split()));v=[list(map(int,L[1+b].split())) for b in range(B)]
    return k,[[r[p*K:p*K+K] for p in range(M)] for r in v],o.stderr.strip()
