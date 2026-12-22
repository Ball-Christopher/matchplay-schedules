"""Choose the scoring couples for fixed groups by CP-SAT. usage: score.py groupsfile a1 a2 a3 [seconds] [out.json]; groupsfile in dump.py's format."""
import sys,json,itertools,collections
from ortools.sat.python import cp_model
from iso_rd import rd
def solve(V,W,mix,secs=60):
    m=cp_model.CpModel();by=collections.defaultdict(list);deg={}
    for t,w in enumerate(W):
        for g in w:
            for p in g:deg[p,t]=[]
            for a,b in itertools.combinations(sorted(g),2):
                x=m.NewBoolVar('');by[a,b].append((t,x));deg[a,t].append(x);deg[b,t].append(x)
    for c in itertools.combinations(range(1,V+1),2):
        if c not in by:return 'missing',None
        m.AddExactlyOne([x for _,x in by[c]])
    for p in range(1,V+1):
        I=[]
        for t in range(len(W)):
            i=[m.NewBoolVar('') for _ in range(3)];m.AddExactlyOne(i);m.Add(sum(deg[p,t])==i[0]+2*i[1]+3*i[2]);I.append(i)
        for k in range(3):m.Add(sum(i[k] for i in I)==mix[k])
    s=cp_model.CpSolver();s.parameters.num_workers=2;s.parameters.max_time_in_seconds=secs
    r=s.Solve(m)
    if r not in(cp_model.OPTIMAL,cp_model.FEASIBLE):return s.StatusName(r),None
    return 'ok',{(c,t) for c in by for t,x in by[c] if s.Value(x)}
if __name__=='__main__':
    V,W=rd(sys.argv[1]);r,S=solve(V,W,tuple(map(int,sys.argv[2:5])),float(sys.argv[5]) if len(sys.argv)>5 else 60);print(sys.argv[1],r)
    if S and len(sys.argv)>6:json.dump({'players':V,'weeks':[[{'group':g,'scored':[list(c) for c in itertools.combinations(sorted(g),2) if (c,t) in S]} for g in w] for t,w in enumerate(W)]},open(sys.argv[6],'w'))
