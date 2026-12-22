"""share.py SECONDS ROUNDS ids: lower the worst sharing with the worst takeover gap, links and ten fields held.
fast.c in its FOC setting (only what is above the limits counts), bowling order ignored, then the order is put back
(annealing on the seats, then the solver), W workers. Gains go to work/best.json."""
from run import *
from ortools.sat.python import cp_model
from multiprocessing import Pool
import random
LB=json.load(open(H+"/work/lb.json")) if os.path.exists(H+"/work/lb.json") else {}
def order(d,caps,limit=60):
    """seats for the groups of d meeting the ten caps (each bowler's places and sides as even as the caps say)"""
    B,M,K=len(d),len(d[0]),len(d[0][0]);n=M*K;m=cp_model.CpModel();x={};pred=model.predecessor(K)
    for b,blk in enumerate(d):
        for g in blk:
            for a in g:
                for q in range(K):x[a,b,q]=m.NewBoolVar("")
                m.AddExactlyOne(x[a,b,q] for q in range(K))
            for q in range(K):m.AddExactlyOne(x[a,b,q] for a in g)
    sp,pp=caps[8],caps[9];lo=m.NewIntVar(0,B,"")
    for a in range(n):
        s=sum(x[a,b,q] for b in range(B) for q in range(0,K,2));m.Add(s>=lo);m.Add(s<=lo+sp)
        t=m.NewIntVar(0,B,"")
        for q in range(K):s=sum(x[a,b,q] for b in range(B));m.Add(s>=t);m.Add(s<=t+pp)
    if K>2 and caps[1]>1:
        meets={}
        for b,blk in enumerate(d):
            for g in blk:
                for a in g:
                    for c in g:
                        if a!=c:meets.setdefault((a,c),[]).append(b)
        fr=[];ur=[]
        F={}
        for (a,c),bs in meets.items():
            if len(bs)<2:continue
            for b in bs:
                f=m.NewBoolVar("");F[a,c,b]=f
                for q in range(1,K+1):m.AddImplication(x[a,b,q-1],x[c,b,pred[q]-1]).OnlyEnforceIf(f) if False else m.AddBoolOr([f,x[a,b,q-1].Not(),x[c,b,pred[q]-1].Not()])
            e=m.NewIntVar(0,B,"");t=sum(F[a,c,b] for b in bs);m.Add(e>=t-1);fr.append(e);m.Add(t<=caps[2])
        for (a,c),bs in meets.items():
            if a<c and len(bs)>1:
                e=m.NewIntVar(0,B,"");t=sum(F[a,c,b]+F[c,a,b] for b in bs);m.Add(e>=t-1);ur.append(e);m.Add(t<=caps[5])
        m.Add(sum(fr)<=caps[4]);m.Add(sum(ur)<=caps[6])
    s=cp_model.CpSolver();s.parameters.num_workers=1;s.parameters.max_time_in_seconds=limit
    if s.Solve(m) not in (cp_model.OPTIMAL,cp_model.FEASIBLE):return None
    out=[[[None]*K for _ in range(M)] for _ in range(B)]
    for b,blk in enumerate(d):
        for p,g in enumerate(blk):
            for a in g:
                for q in range(K):
                    if s.Value(x[a,b,q]):out[b][p][q]=a
    return out
def seat(i,d,caps,t):
    K=len(d[0][0]);note="cp"
    if K>2 and caps[1]>1:
        for seed in(1,2):
            k,q,e=fast(i,d,t,128,seed,caps=caps)
            if k[0]==0:return q,"seat"
        l=model.links(d);h=model.sharing(d);u=model.succession(d);lim=dict(FS=str(u["succ_max"]),FH=str(h["share_max"]))
        if len(d)<len(d[0]):lim|=dict(FLO=str(l["min_link"]),FHI=str(l["max_link"]))
        for seed in(3,4):
            k,q2,e=fast(i,q,3*t,0,seed,caps=caps,env=dict(FOC="1",B0=("0.4","0.25")[seed-3],B1="0.2",NC="2",**lim))
            if k[0]==0:return q2,"seat+free"
        note=f"faults {k[0]}"
        if t<8:return None,note
    return order(d,caps,60 if caps[1]==1 else 30),note
def ck(d):
    k,r=key(d);l,t,lam,w=k[1];return (*l[2:],*t,-lam)
def work(a):
    i,secs,rounds,sd=a;out=[];rn=random.Random(sd);fails=0;hard=SCH[i]['K']==3 and SCH[i]['score']['repeats']>0;h=SCH[i]["sharing"];n=0
    while fails<rounds and n<4*rounds and not os.path.exists(H+"/work/STOP"):
        n+=1;d=current(i);caps=list(key(d)[0][0]);old=ck(d)
        if old[3]<=max(h["share_target"],LB.get(i,0)):out.append("at bound");break
        t0,t1=rn.choice([(1,.2),(1.5,.3),(.7,.2),(1,.35)] if SCH[i]['K']<4 else [(.4,.2),(.6,.3),(.35,.35),(.5,.25),(1,.2)])
        whole=hard and rn.random()<.6                     # bowling order did not fit before: search with it included
        k,q,e=fast(i,d,secs*(1+whole),0 if whole else 2,rn.randrange(10**6),env=dict(FOC="1",B0=str(t0),B1=str(t1),NC=str(rn.choice([1,2,3]))))
        if k[0] or not (k[3],k[4])<(old[2],old[3]):fails+=1;continue
        if whole:s,note=q,"whole"
        else:s,note=seat(i,q,caps,max(3,secs/4))
        ok=s is not None and save(i,s,"fast.c FOC, then the bowling order")
 
        if s is not None and not ok:print("NOT KEPT",i,note,k,key(s)[0],key(s)[1]["walk"],"now",key(current(i))[0],flush=True)
        out.append(f"{old} -> {k[1:7]} {note} {'SAVED' if ok else 'no'}");fails=0 if ok else fails+1;hard=hard or s is None
    return i,h["share_target"],out,"fails %d"%fails
if __name__=="__main__":
    secs,rounds=float(sys.argv[1]),int(sys.argv[2]);ids=sys.argv[3:]
    with Pool(int(os.environ.get("W","1"))) as p:
        for i,t,o,f in p.imap_unordered(work,[(i,secs,rounds,int(os.environ.get("SD","1"))) for i in ids]):print(i,"even",t,f,*o,sep="\n   ",flush=True)
