"""36 in fours, four patterns kept: lanes move only with an order-3 translation subgroup H (week w+h, group g+h, lane l+h).
Every week's lanes are otherwise free. Hard rules: lane gap <= 2 after every week, season lanes 3 or 4.
Weeks inside a block run coset by coset of H. usage: sub36.py published|library seed limit order [ub]"""
import sys,random,json,time
sys.dont_write_bytecode=True
sys.path.insert(0,'../../prefix-2026-12-13')
from ortools.sat.python import cp_model
from join36 import *
from repair36 import viol
def groups_of(src,rng):
    if src=='published':
        from build import cycle_block,faces
        bl=[cycle_block(c,faces()) for c in ((0,3,1,2),(0,2,3,1),(0,1,2,3))]
    else:
        E=load(['lib.txt'])
        bl=[realise(rng.choice(E),(rng.choice(dihedral(c)),rng.choice(Ls),rng.randrange(9),rng.randrange(9))) for c in CY]
    return bl+[transversal()]
def tr(g,h): return frozenset(9*(p//9)+add(p%9,h) for p in g)
def build(bl,order,H,rng):
    m=cp_model.CpModel();sched=[]      # list of (groups, var[g][l])
    cos=[];left=set(range(9))
    while left:
        c=min(left);k=[add(c,h) for h in H];cos.append(k);left-=set(k)
    for ch in order:
        if ch!='T':
            b=[[frozenset(g) for g in w] for w in bl[int(ch)]]      # week index = translation
            rng.shuffle(cos)
            for k in cos:
                base=b[k[0]];x=[[m.new_bool_var('') for l in range(9)] for g in range(9)]
                for i in range(9):m.add_exactly_one(x[i]);m.add_exactly_one(x[g][i] for g in range(9))
                for h in H:
                    w=b[add(k[0],h)];assert {tr(g,h) for g in base}==set(w)
                    sched.append(([tr(g,h) for g in base],[[x[g][sub(l,h)] for l in range(9)] for g in range(9)]))
        else:
            T=[[frozenset(g) for g in w] for w in bl[3]];rng.shuffle(T)
            for w in T:
                x=[[None]*9 for _ in range(9)]
                for g in range(9):
                    for l in range(9):
                        if x[g][l] is None:
                            v=m.new_bool_var('')
                            for h in H:x[w.index(tr(w[g],h))][add(l,h)]=v
                for i in range(9):m.add_exactly_one(x[i]);m.add_exactly_one(x[g][i] for g in range(9))
                sched.append((w,x))
    return m,sched
def solve(bl,order,H,rng,limit,cap=2,log=False,exact=True):
    m,sc=build(bl,order,H,rng);wh=[{p:g for g,gr in enumerate(w) for p in gr} for w,_ in sc]
    for p in range(36):
        cum=[[] for _ in range(9)]
        for t,(w,x) in enumerate(sc):
            for l in range(9):cum[l].append(x[wh[t][p]][l])
            if t==len(sc)-1:
                if exact and p%9 in (0,1,2,3,4,5,6,7,8):
                    for l in range(9):m.add_linear_constraint(sum(cum[l]),3,4)
            elif t>=cap:
                b=m.new_int_var(max(0,-(-(t+1-8*cap)//9)),(t+1)//9,'')
                for l in range(9):m.add(sum(cum[l])>=b);m.add(sum(cum[l])<=b+cap)
    s=cp_model.CpSolver();s.parameters.num_workers=2;s.parameters.max_time_in_seconds=limit;s.parameters.random_seed=rng.randrange(10**6);s.parameters.log_search_progress=log
    r=s.solve(m);st=s.status_name(r)
    if r not in(2,4):return st,None,s
    return st,[[sorted(w[next(g for g in range(9) if s.value(x[g][l]))]) for l in range(9)] for w,x in sc],s
if __name__=='__main__':
    src,seed,limit,order=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),sys.argv[4];cap=int(sys.argv[5]) if len(sys.argv)>5 else 2
    rng=random.Random(seed);H=rng.choice([(0,1,2),(0,3,6),(0,4,8),(0,5,7)]);bl=groups_of(src,rng);t=time.time()
    st,W,s=solve(bl,order,H,rng,limit,cap);print(src,seed,order,'H',H,'cap',cap,st,round(time.time()-t,1),'conflicts',s.num_conflicts,flush=True)
    if W:
        v,o=viol(W);print('gap excess',sum(v),'lanes off',o,'meet',meets([W]))
        json.dump([[[p+1 for p in g] for g in w] for w in W],open('raw36_sub_cap%d_%s_%d.json'%(cap,src,seed),'w'))
