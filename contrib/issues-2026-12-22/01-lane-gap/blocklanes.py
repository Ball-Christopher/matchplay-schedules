"""Lanes for one 9-week block with free weekly permutations: bowler p visits lane D[p] exactly twice, the rest at most once
(so exactly one lane is skipped). D[p]=None: no lane doubled is prescribed, at most 2 visits and exactly one doubled."""
import sys,random,time
sys.dont_write_bytecode=True
from ortools.sat.python import cp_model
def lanes(block,D,limit,seed=1,log=False,perfect_ok=False):
    m=cp_model.CpModel();n=9
    x=[[[m.new_bool_var('') for l in range(n)] for g in range(n)] for w in block]
    for w in range(len(block)):
        for i in range(n): m.add_exactly_one(x[w][i]);m.add_exactly_one(x[w][g][i] for g in range(n))
    wh=[{p:g for g,gr in enumerate(w) for p in gr} for w in block]
    for p in range(36):
        for l in range(n):
            v=[x[w][wh[w][p]][l] for w in range(len(block))]
            if D[p]==-1: m.add(sum(v)<=2)
            elif D[p]==l:
                if perfect_ok: m.add(sum(v)<=2);m.add(sum(v)>=1)
                else: m.add(sum(v)==2)
            else: m.add_at_most_one(v)
    s=cp_model.CpSolver();s.parameters.num_workers=2;s.parameters.max_time_in_seconds=limit;s.parameters.random_seed=seed;s.parameters.log_search_progress=log
    r=s.solve(m);st=s.status_name(r)
    if r not in(2,4):return st,None,round(s.wall_time,1),s.num_conflicts
    return st,[[block[w][next(g for g in range(n) if s.value(x[w][g][l]))] for l in range(n)] for w in range(len(block))],round(s.wall_time,1),s.num_conflicts
if __name__=='__main__':
    sys.path.insert(0,'../../prefix-2026-12-13')
    from build import cycle_block,faces
    from join36 import load,realise,CY
    pub=[cycle_block(c,faces()) for c in ((0,3,1,2),(0,2,3,1),(0,1,2,3))]
    # control: the published doubled lanes must be solvable
    for b in pub:
        D=[next(l for l in range(9) if sum(p in w[l] for w in b)==2) for p in range(36)]
        r=lanes(b,D,60);print('control published D',r[0],r[2:],flush=True)
    for i,b in enumerate(pub):
        r=lanes(b,[p%9 for p in range(36)],60);print('published block',i,'common D',r[0],r[2:],flush=True)
