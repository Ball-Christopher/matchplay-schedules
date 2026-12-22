"""Second check (CP-SAT) of joinlanes.py: fewest visits off in the shared 5+2-week pattern of a five-pattern 18, whatever the laning of the two joining weeks."""
import json
from ortools.sat.python import cp_model
W=json.load(open('draws/v18_oil_x2_5pat.json'))['weeks']; m=cp_model.CpModel(); x={(t,g,l):m.NewBoolVar('') for t in (17,18) for g in range(6) for l in range(6)}; o=[]
for t in (17,18):
    for a in range(6): m.AddExactlyOne(x[t,a,l] for l in range(6)); m.AddExactlyOne(x[t,g,a] for g in range(6))
for p in range(1,19):
    for l in range(6):
        c=sum(w.index(p)//3==l for w in W[12:17])+sum(x[t,W[t].index(p)//3,l] for t in (17,18)); a=m.NewIntVar(0,7,''); b=m.NewIntVar(0,7,''); m.Add(a>=c-2); m.Add(b>=1-c); o+=[a,b]
m.Minimize(sum(o)); s=cp_model.CpSolver(); s.parameters.num_workers=1; s.parameters.max_time_in_seconds=60; print(s.StatusName(s.Solve(m)),s.ObjectiveValue())
at=lambda ts:sum(max(0,c-(-(-len(ts)//6)))+max(0,len(ts)//6-c) for p in range(1,19) for l in range(6) for c in [sum(W[t].index(p)//3==l for t in ts)])
B=[range(0,7),range(7,12),range(12,19),range(19,26),range(26,34)]; print('visits off, pattern by pattern:',[at(b) for b in B])
