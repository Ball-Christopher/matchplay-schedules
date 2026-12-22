"""usage: sweep.py SECONDS SEED0 PLAN [ids...]   (2 workers)
PLAN: auto = groups fixed where nobody meets twice (K>2), else everything moves;  sym = turned draws, all orders h | M;
      gen = everything moves; fix = groups fixed; noseat = everything moves, bowling order solved afterwards"""
from run import *
from ortools.sat.python import cp_model
from multiprocessing import Pool
def ck(d):
    r=model.evaluate(d);l=model.links(d);s,h,w=r["succession"],r["sharing"],r["walk"];u=r["B"]<r["M"]
    return [-l["min_link"] if u else 0,l["link_spread"] if u else 0,s["succ_max"],h["share_max"],s["succ_sum"],h["share_over"],-int(l["lambda2"]*1000+.5),
            w["worst_walk"]+w["longest_move"],w["worst_walk"],w["total_walk"]]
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
def seats(i,d,caps,limit=60):
    """bowling order: annealing on the seats first (fast), then the solver"""
    if d and len(d[0][0])>2 and caps[1]>1:
        for seed in(1,2):
            k,q,e=sa(i,d,limit/4,128,seed,caps=caps,prog="seat")
            if k[0]==0:return q
    return order(d,caps,limit/2)
def job(a):
    i,secs,mode,seed,sym=a;s=SCH[i];K=s["K"];cur=current(i);old=ck(cur);caps=list(key(cur)[0][0])
    try:
        k,d,e=sa(i,cur,secs,mode,seed,sym,prog='sa' if mode&1 else 'fast')
        note=""
        if mode&4 and k[0]==0 and k[1:7]<=old[:6]:   # symmetric find: polish it without the symmetry
            k,d,e=sa(i,d,secs/2,3 if caps[3]==0 else 2,seed,caps=caps,prog='sa' if caps[3]==0 else 'fast')
        if k[0] or not k[1:]<old:return i,mode,sym,old,k,"-"
        if mode&2 and K>1 and not (mode&1 and not mode&4 and False):
            d=seats(i,d,caps)
            if d is None:return i,mode,sym,old,k,"NO SEATS"
        return i,mode,sym,old,k,"SAVED" if save(i,d,f"sa mode {mode} sym {sym} seed {seed} {secs}s") else "rejected"
    except Exception as x:return i,mode,sym,old,None,"ERR %r"%x
def plan(name,ids,secs,seed):
    J=[]
    for i in ids:
        s=SCH[i];M,K,B=s["M"],s["K"],s["B"];cur=current(i);caps=key(cur)[0][0];norep=caps[3]==0
        ns=2 if K==2 or norep else 0
        if name=="auto":J.append((i,secs,1 if norep and K>2 else ns,seed,0))
        elif name=="gen":J.append((i,secs,ns,seed,0))
        elif name=="noseat":J.append((i,secs,2,seed,0))
        elif name=="fix":J.append((i,secs,1,seed,0))
        elif name=="sym":J+=[(i,secs,6,seed,h) for h in range(M,1,-1) if M%h==0]
    return J
if __name__=="__main__":
    secs,seed,name=float(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    ids=sys.argv[4:] or [i for i in SCH if SCH[i]["B"]>=5 and i not in NESTED]
    J=plan(name,ids,secs,seed)
    with Pool(int(os.environ.get('W','2'))) as p:
        for r in p.imap_unordered(job,J):print(*r,flush=True)
