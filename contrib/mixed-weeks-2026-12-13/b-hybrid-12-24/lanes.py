"""Exact lanes (hard) with fewest wrapped lanes, then balanced positions.
usage: lanes.py raw.json n out.json time_s method [soft]   raw = {"weeks":[[group..]..]}; soft = minimise bowlers off instead"""
import sys, json, os, itertools
from ortools.sat.python import cp_model
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','tools'))
from positions import assign
d=json.load(open(sys.argv[1]));W=d['weeks'];n=int(sys.argv[2]);tl=float(sys.argv[4]);soft=len(sys.argv)>6
v=max(p for w in W for g in w for p in g);R=len(W);lo,hi=R//n,-(-R//n)
m=cp_model.CpModel();y={};wr=[]
for w,wk in enumerate(W):
    for g in range(len(wk)):
        for L in range(n): y[w,g,L]=m.NewBoolVar('')
        m.AddExactlyOne(y[w,g,L] for L in range(n))
    for L in range(n):
        z=m.NewBoolVar('');wr.append(z)
        m.Add(sum((1 if len(g)==2 else 2)*y[w,i,L] for i,g in enumerate(wk))<=2)
        m.Add(sum(y[w,i,L] for i in range(len(wk)))<=1+z)
for i in range(len(W[0])):
    if len(W[0][i])>2 and i<n: m.Add(y[0,i,i]==1)
off=[]
for p in range(1,v+1):
    o=m.NewBoolVar('') if soft else None; off.append(o)
    for L in range(n):
        s=sum(y[w,i,L] for w in range(R) for i,g in enumerate(W[w]) if p in g)
        if soft: m.Add(s>=lo).OnlyEnforceIf(o.Not());m.Add(s<=hi).OnlyEnforceIf(o.Not())
        else: m.Add(s>=lo);m.Add(s<=hi)
m.Add(sum(wr)>=sum(max(0,len(w)-n) for w in W))
m.Minimize((100*sum(off) if soft else 0)+sum(wr))
s=cp_model.CpSolver();s.parameters.max_time_in_seconds=tl;s.parameters.num_workers=8
st=s.Solve(m);print(s.StatusName(st),'obj',s.ObjectiveValue() if st in(2,4) else None,'bound',s.BestObjectiveBound(),f'{s.WallTime():.0f}s')
if st not in(cp_model.OPTIMAL,cp_model.FEASIBLE): sys.exit(1)
P=[[list(g) for g in wk] for wk in W]
for k in (2,3,4):
    ix=[[i for i,g in enumerate(wk) if len(g)==k] for wk in W]
    o=assign([[W[w][i] for i in r] for w,r in enumerate(ix)],k)
    for w,r in enumerate(ix):
        for i,g in zip(r,o[w]):P[w][i]=g
out=[]
for w in range(R):
    row=[]
    for L in range(n):
        gs=[P[w][i] for i in range(len(W[w])) if s.Value(y[w,i,L])]
        row.append(None if not gs else gs[0] if len(gs)==1 else {'wrapped':gs})
    out.append(row)
mix=[sum(len(g)==k and 1 in g for w in W for g in w) for k in (2,3,4)]
D={'players':v,'lane_pairs':n,'mix_2_3_4':mix,'wrapped':sum(isinstance(e,dict) for w in out for e in w),'method':sys.argv[5],'weeks':out}
json.dump(D,open(sys.argv[3],'w'));print('wrote',sys.argv[3])
