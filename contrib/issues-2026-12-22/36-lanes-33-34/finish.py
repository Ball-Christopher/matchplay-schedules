"""lanes + scored couples + best week order (exact dynamic program) + positions -> library JSON.
usage: finish.py groups.txt lane_solutions.txt a1 a2 a3 out.json "method" """
import sys,json,itertools,collections
from ortools.sat.python import cp_model
from iso_rd import rd
from score import solve
f,sf,a1,a2,a3,out,method=sys.argv[1:8];mix=(int(a1),int(a2),int(a3));V,W=rd(f);R=len(W);L=len(W[0]);H=[(t,g) for t,w in enumerate(W) for g in w]
r,S=solve(V,W,mix,300);print('scoring',r)
best=None
for line in open(sf):
    if not line.startswith('SOL'):continue
    la=[{} for _ in W]                                  # bowler -> lane
    for l,c in enumerate(line.split('|')[1:]):
        for i in map(int,c.split()):
            t,g=H[i]
            for p in g:la[t][p]=l
    M=[[sum(la[s][p]==la[t][p] for p in range(1,V+1)) for t in range(R)] for s in range(R)]
    D={(1<<t,t):(0,None) for t in range(R)}              # Held-Karp over sets of weeks
    for m in range(1,1<<R):
        for t in range(R):
            if (m,t) not in D:continue
            c=D[m,t][0]
            for u in range(R):
                if m>>u&1:continue
                k=(m|1<<u,u);x=c+M[t][u]
                if k not in D or x<D[k][0]:D[k]=(x,t)
    full=(1<<R)-1;t=min(range(R),key=lambda t:D[full,t][0]);cost=D[full,t][0];o=[];m=full
    while t is not None:o.append(t);p=D[m,t][1];m^=1<<t;t=p
    print('lane layout: least same-lane moves',cost)
    if best is None or cost<best[0]:best=(cost,o,la)
cost,o,la=best
m=cp_model.CpModel();x={};cnt=collections.defaultdict(list)
for i,(t,g) in enumerate(H):
    for p in g:
        for j in range(len(g)):x[i,p,j]=m.NewBoolVar('');cnt[p,len(g),j].append(x[i,p,j])
        m.AddExactlyOne([x[i,p,j] for j in range(len(g))])
    for j in range(len(g)):m.AddExactlyOne([x[i,p,j] for p in g])
for (p,k,j),v in cnt.items():n=len(v);m.Add(sum(v)>=n//k);m.Add(sum(v)<=-(-n//k))
s=cp_model.CpSolver();s.parameters.num_workers=2;s.parameters.max_time_in_seconds=120;print('positions',s.StatusName(s.Solve(m)))
Y=[]
for t in o:
    w=[]
    for i,(u,g) in enumerate(H):
        if u!=t:continue
        q=[next(p for p in g if s.Value(x[i,p,j])) for j in range(len(g))]
        w.append({'lane':la[t][g[0]]+1,'group':q,'scored':[list(c) for c in itertools.combinations(sorted(g),2) if (c,t) in S]})
    Y.append(sorted(w,key=lambda e:e['lane']))
d={'players':V,'weeks_count':R,'lane_pairs':L,'mix_1_2_3':list(mix),'lane_bowlers_off':0,'weeks':Y,'method':method}
open(out,'w').write(json.dumps(d));print(out,'same-lane moves',cost)
