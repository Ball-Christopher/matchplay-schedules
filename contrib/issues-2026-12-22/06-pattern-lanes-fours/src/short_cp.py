"""Lanes of the 8 transversal weeks, free (not translation-symmetric), given the season room left by
the three long patterns.  usage: short_cp.py lb.jsonl secs_per_model total_secs out.jsonl seed"""
import sys,json,time,random
try: from ortools.sat.python import cp_model
except ImportError: pass
from season36 import add,sub
def designs():
    out=[]
    def g(m,cur,b,c,d,e,f):
        if m==9: out.append(cur); return
        for x in range(1,9):
            if x in b or x==m or sub(x,m) in d: continue
            for y in range(1,9):
                if y in c or y==m or y==x or sub(y,m) in e or sub(y,x) in f: continue
                g(m+1,cur+[(0,m,x,y)],b|{x},c|{y},d|{sub(x,m)},e|{sub(y,m)},f|{sub(y,x)})
    g(1,[],set(),set(),set(),set(),set()); return out
def solve(T,D,ub,secs,seed):
    m=cp_model.CpModel(); y={(w,z,l):m.NewBoolVar("") for w in range(8) for z in range(9) for l in range(9)}
    for w in range(8):
        for z in range(9): m.AddExactlyOne(y[w,z,l] for l in range(9))
        for l in range(9): m.AddExactlyOne(y[w,z,l] for z in range(9))
    ex=[]
    for i in range(4):
        for x in range(9):
            for l in range(9):
                cap=4-T[i][sub(l,x)]; t=[y[w,sub(x,D[w][i]),l] for w in range(8)]
                if cap==0: m.Add(sum(t)==0)
                elif cap==1: m.AddAtMostOne(t)
                else: e=m.NewIntVar(0,cap-1,""); m.Add(sum(t)<=1+e); ex.append(e)
    if ex: m.Add(sum(ex)<=ub); m.Minimize(sum(ex))
    s=cp_model.CpSolver(); s.parameters.num_workers=1; s.parameters.max_time_in_seconds=secs; s.parameters.random_seed=seed
    st=s.Solve(m); nm=s.StatusName(st)
    if nm in("OPTIMAL","FEASIBLE"): return nm,int(sum(s.Value(e) for e in ex)),[[next(l for l in range(9) if s.Value(y[w,z,l])) for z in range(9)] for w in range(8)]
    return nm,None,None
if __name__=="__main__":
    R=[json.loads(l) for l in open(sys.argv[1])]; sec=float(sys.argv[2]); tot=float(sys.argv[3]); seed=int(sys.argv[5]); random.seed(seed)
    DS=designs(); t0=time.time(); best={}; from collections import Counter; C=Counter()
    while time.time()-t0<tot:
        k=random.randrange(len(R)); u,o,lb,t,T,P=R[k]; D=random.choice(DS); ub=199-18*o  # beat or equal 198
        nm,e,lanes=solve(T,D,min(ub,best.get('b',999)-18*o-1),sec,seed); C[(o,lb,nm)]+=1
        if e is not None:
            v=18*o+e; best['b']=v; print(round(time.time()-t0),k,o,lb,nm,v,flush=True)
            open(sys.argv[4],"a").write(json.dumps(dict(total=v,k=k,shift=t,T=T,base=P,design=D,lanes=lanes))+"\n")
    print(dict(C))
