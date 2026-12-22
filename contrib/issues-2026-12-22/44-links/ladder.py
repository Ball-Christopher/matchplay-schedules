"""Work down the full_key order one target at a time with sa.c.  ladder.py ID..."""
import subprocess,sys,os,json,time
from math import comb
os.environ["VECLIB_MAXIMUM_THREADS"]="1"
HERE=os.path.dirname(os.path.abspath(__file__));W=os.path.join(HERE,"work")
def run(M,K,B,seed,T,lo,hi,S,H,mode,T0,T1,init=None):
    a=[os.path.join(HERE,"sa")]+[str(x) for x in (M,K,B,seed,T,lo,hi,S,H,mode,T0,T1)]
    if init is not None:
        f=os.path.join(W,f"init_{M}_{K}_{B}_{os.getpid()}.txt");open(f,"w").write(" ".join(map(str,init)));a.append(f)
    h,p=subprocess.run(a,capture_output=True,text=True,check=True).stdout.split("|")
    h=h.split();return dict(viol=int(h[0]),ssum=int(h[1]),sover=int(h[2]),lam=float(h[3]),walk=[int(x) for x in h[4:7]],P=[int(x) for x in p.split()])
def main(sid,scale):
    M,K,B=[int(x[1:]) for x in sid.split("_")];n=M*K
    C=comb(M,2);tot=n*comb(B,2);cp=n*(n-1)//2;tgt=-(-M*K*K*comb(B,2)//cp)
    log=open(os.path.join(W,sid+".log"),"a")
    def say(*a):print(sid,*a,file=log,flush=True)
    def feas(lo,hi,S,H):
        for s in range(1,4):
            r=run(M,K,B,s,25*scale,lo,hi,S,H,0,6,.3);say("target",lo,hi,S,H,"seed",s,"viol",r["viol"],r["ssum"],r["sover"],r["lam"])
            if r["viol"]==0:return r
    def first(opts):
        for o in opts:
            r=feas(*o)
            if r:return o,r
    lv=[(lo,lo+sp,9,9) for lo in range(tot//C,-1,-1) for sp in range(0,4) if lo*C<=tot<=(lo+sp)*C]
    (lo,hi,_,_),r=first(lv)
    (_,_,S,_),r=first([(lo,hi,s,9) for s in range(1,6)])
    (_,_,_,H),r=first([(lo,hi,S,h) for h in range(tgt,9)])
    say("TARGET",lo,hi,S,H)
    best=r;k=lambda r:(r["viol"],r["ssum"],r["sover"],-r["lam"])
    for s in range(11,15):
        r=run(M,K,B,s,90*scale,lo,hi,S,H,0,6,.2);say("long",s,r["viol"],r["ssum"],r["sover"],r["lam"],r["walk"])
        if k(r)<k(best):best=r
    for s in (21,22):
        r=run(M,K,B,s,45*scale,lo,hi,S,H,1,.1,.002,best["P"]);say("lam",r["viol"],r["ssum"],r["sover"],r["lam"])
        if k(r)<k(best):best=r
    for s in (31,32):
        r=run(M,K,B,s,30*scale,lo,hi,S,H,2,20,1,best["P"]);say("walk",r["viol"],r["ssum"],r["sover"],r["lam"],r["walk"])
        if (k(r),r["walk"])<(k(best),best["walk"]):best=r
    best["target"]=[lo,hi,S,H];json.dump(best,open(os.path.join(W,sid+".json"),"w"));say("DONE",best["ssum"],best["sover"],best["lam"],best["walk"])
if __name__=="__main__":
    for i in sys.argv[2:]:main(i,float(sys.argv[1]))
