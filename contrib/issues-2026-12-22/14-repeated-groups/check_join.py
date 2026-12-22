"""Second, separate check of which weeks can join round 1's last pattern (24 and 30: why five patterns are impossible; 18: the unique pair).
CP-SAT on trios instead of the exact covers in join.py / pairs36.cpp.  Two disjoint weeks avoiding the pattern: is there one?  Controls:
the old library round 1s (last patterns of 6 and 6 weeks), whose five-pattern files prove the answer is yes."""
import json,time
from itertools import combinations
from ortools.sat.python import cp_model
def ask(W,v,tail,weeks,no=()):
    bad={frozenset(c) for w in W[len(W)-tail:] for i in range(0,v,3) for c in combinations(w[i:i+3],2)}
    T=[t for t in combinations(range(1,v+1),3) if not any(frozenset(c) in bad for c in combinations(t,2))]
    m=cp_model.CpModel(); x={(k,t):m.NewBoolVar('') for k in range(weeks) for t in T}
    for k in range(weeks):
        for p in range(1,v+1): m.AddExactlyOne([x[k,t] for t in T if p in t]) if any(p in t for t in T) else m.AddBoolOr([])
    by={}
    for t in T:
        for c in combinations(t,2): by.setdefault(c,[]).append(t)
    for c,ts in by.items(): m.AddAtMostOne(x[k,t] for k in range(weeks) for t in ts)
    for S in no: m.AddBoolOr([x[k,t].Not() for k,t in S])
    s=cp_model.CpSolver(); s.parameters.num_workers=1; s.parameters.max_time_in_seconds=100; r=s.Solve(m)
    return s.StatusName(r),len(T),[(k,t) for (k,t) in x if r in(2,4) and s.Value(x[k,t])],round(s.WallTime(),1)
if __name__=='__main__':
    for name,f,v,t in (('new','../05-pattern-lanes-trios/v18.json',18,5),('new','../05-pattern-lanes-trios/v24.json',24,7),('new','../05-pattern-lanes-trios/v30.json',30,10),('new','../05-pattern-lanes-trios/v36.json',36,12),('old control','../../../3way/v24_oil_x2.json',24,6),('old control','../../../3way/v30_oil_x2.json',30,6)):
        W=json.load(open(f))['weeks'][:v-1]
        for k in (1,2): r=ask(W,v,t,k); print(name,v,'weeks that can join together:',k,r[0],'free trios',r[1],r[3],'s',flush=True)
        if v==18:
            a=r[2]; no=[a,[(1-k,t) for k,t in a]]; print('   a second, different pair:',ask(W,v,t,2,no)[0])
    # 30, by hand: bowlers with no free trio at all
    W=json.load(open('../05-pattern-lanes-trios/v30.json'))['weeks'][19:]
    bad={frozenset(c) for w in W for i in range(0,30,3) for c in combinations(w[i:i+3],2)}
    T=[t for t in combinations(range(1,31),3) if not any(frozenset(c) in bad for c in combinations(t,2))]; print('30: bowlers in no free trio:',[p for p in range(1,31) if not any(p in t for t in T)])
