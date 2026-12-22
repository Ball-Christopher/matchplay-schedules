"""polish.py SCALE ID...: start from every draw found so far that reaches the tightest target, then
low-temperature runs (takeover and sharing totals), lambda2 from several starts, then walking. Appends to work/final.json."""
import json,os,sys,re,fcntl
from ladder import run,W
def main(i,sc):
    M,K,B=[int(t[1:]) for t in i.split("_")];c=[]
    if os.path.exists(W+f"/{i}.json"):
        r=json.load(open(W+f"/{i}.json"));c.append((r["target"][2],r["target"][3],r["ssum"],r["sover"],-r["lam"],r["P"]));lo,hi=r["target"][:2]
    for l in open(W+"/sym.txt"):
        h,P=l.split("|");h=h.split()
        if h[0]==i and h[8]=="0":c.append((int(h[2]),int(h[4]),int(h[10]),int(h[12]),-float(h[14]),[int(x) for x in P.split()]))
    c.sort(key=lambda t:t[:5]);S,Hh=c[0][:2];pool=[(t[2],t[3],t[4],t[5]) for t in c if t[:2]==(S,Hh)][:3]
    log=open(W+"/polish.log","a");say=lambda *a:print(i,(S,Hh),*a,file=log,flush=True);say("start",[p[:3] for p in pool])
    def add(r):
        if r["viol"]==0:pool.append((r["ssum"],r["sover"],-r["lam"],r["P"]))
    for k,p in enumerate(pool[:3]):
        for T0 in(1.2,2.2):r=run(M,K,B,50+k,30*sc,lo,hi,S,Hh,0,T0,.3,p[3]);say("low",T0,r["viol"],r["ssum"],r["sover"],r["lam"]);add(r)
    for s in range(60,64):r=run(M,K,B,s,60*sc,lo,hi,S,Hh,0,4,.5);say("fresh",r["viol"],r["ssum"],r["sover"],r["lam"]);add(r)
    pool.sort(key=lambda p:p[:3]);top=[p for p in pool if p[:2]==pool[0][:2]][:4]
    for k in range(4):
        r=run(M,K,B,70+k,25*sc,lo,hi,S,Hh,1,[.05,.15,.3,.08][k],.003,top[k%len(top)][3]);say("lam",r["viol"],r["ssum"],r["sover"],r["lam"]);add(r)
    pool.sort(key=lambda p:p[:3]);b=pool[0];best=None
    for s in range(80,83):
        r=run(M,K,B,s,30*sc,lo,hi,S,Hh,2,[20,50,8][s-80],1,b[3]);say("walk",r["viol"],r["ssum"],r["sover"],r["lam"],r["walk"])
        q=(r["ssum"],r["sover"],-r["lam"],r["walk"])
        if r["viol"]==0 and (best is None or q<best[0]):best=(q,r["P"])
    with open(W+"/final.lock","w") as f:
        fcntl.flock(f,fcntl.LOCK_EX);fn=W+"/final.json";d=json.load(open(fn)) if os.path.exists(fn) else {}
        q=(S,Hh)+best[0]
        if i not in d or list(q)<d[i]["key"]:d[i]=dict(key=list(q),P=best[1]);json.dump(d,open(fn,"w"))
    say("FINAL",*best[0])
if __name__=="__main__":
    for i in sys.argv[2:]:main(i,float(sys.argv[1]))
