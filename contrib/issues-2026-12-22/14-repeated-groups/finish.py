"""finish.py V PROBLEM RESULT.json NAME NOTE : positions for round 2, then draws/NAME.json and .toml in the library's format.
Round 1 is the new vV row for row. If the first week of round 2 gives every bowler the position they are owed, positions stay within 1 all
season (edge colouring, 09-x2-positions/finish.py); if not, CP-SAT keeps the gap at 2 for as few bowler-weeks as it can."""
import json,sys
from collections import Counter
from itertools import combinations,accumulate
sys.path.insert(0,'../09-x2-positions')
from finish import colour
D='../05-pattern-lanes-trios/'
def cpsat(W,n,v):
    from ortools.sat.python import cp_model
    T=len(W);m=cp_model.CpModel();z={};cost=[];lo,hi=T//3,-(-T//3);wh=[{p:i//3 for i,p in enumerate(w)} for w in W]
    for w in range(n,T):
        for p in range(1,v+1):
            for q in range(3): z[w,p,q]=m.NewBoolVar('')
            m.AddExactlyOne(z[w,p,q] for q in range(3))
        for l in range(v//3):
            for q in range(3): m.AddExactlyOne(z[w,p,q] for p in W[w][3*l:3*l+3])
    for p in range(1,v+1):
        run=[sum(W[t].index(p)%3==q for t in range(n)) for q in range(3)]
        for w in range(n,T):
            run=[run[q]+z[w,p,q] for q in range(3)]; b=m.NewBoolVar(''); cost.append(b)
            for q in range(3):
                for r in range(3):
                    if q!=r: m.Add(run[q]-run[r]<=1+b)
        for q in range(3): m.AddLinearConstraint(run[q],lo,hi)
    m.Minimize(sum(cost)); s=cp_model.CpSolver(); s.parameters.num_workers=2; s.parameters.max_time_in_seconds=60; st=s.Solve(m); assert st in(2,4)
    out=[]
    for w in range(n,T):
        r=[]
        for l in range(v//3):
            g=W[w][3*l:3*l+3]; r+=[next(p for p in g if s.Value(z[w,p,q])) for q in range(3)]
        out.append(r)
    return W[:n]+out,f'{s.StatusName(st)}, {int(s.ObjectiveValue())} bowler-weeks at gap 2'
def main():
    v=int(sys.argv[1]);prob,res,name,note=sys.argv[2:6];one=json.load(open(D+f'v{v}.json'))['weeks'];n=v-1;L=v//3;W=json.load(open(res));T=2*n;P=range(1,v+1)
    assert W[:n]==one and len(W)==T
    bl=list(map(int,open(prob).readline().split()))[3:]; B=[bl.count(i) for i in range(max(bl)+1)]
    pc={p:[sum(w.index(p)%3==q for w in one) for q in range(3)] for p in P}; owed={p:pc[p].index(min(pc[p])) for p in P}
    if all(len({owed[p] for p in W[n][i:i+3]})==3 for i in range(0,v,3)):
        first=[None]*v
        for i in range(0,v,3):
            for p in W[n][i:i+3]: first[i+owed[p]]=p
        out=W[:n]+[first]
        for t in range(n+1,T,3):
            r=colour([w[i:i+3] for w in W[t:t+3] for i in range(0,v,3)],3); out+=[[p for g in r[i:i+L] for p in g] for i in range(0,len(r),L)]
        how='within 1 all season'
    else: out,how=cpsat(W,n,v)
    assert all({frozenset(a[i:i+3]) for i in range(0,v,3)}=={frozenset(b[i:i+3]) for i in range(0,v,3)} and all(set(a[i:i+3])==set(b[i:i+3]) for i in range(0,v,3)) for a,b in zip(out,W))
    met=Counter();ps=[];cs=list(combinations(P,2));prs=[]
    for w in out:
        e=[c for i in range(0,v,3) for c in combinations(sorted(w[i:i+3]),2)]; prs.append(e); met.update(e); x=[met[c] for c in cs]; ps.append(max(x)-min(x))
    lc={p:[sum(w.index(p)//3==l for w in out) for l in range(L)] for p in P}; off=sum(max(c)-min(c)>1 for c in lc.values())
    a=0;br=0
    for b in B: c=Counter(e for w in prs[a:a+b] for e in w); br+=sum(x-1 for x in c.values()); a+=b
    r1={frozenset(w[i:i+3]) for w in out[:n] for i in range(0,v,3)}; rep=sum(frozenset(w[i:i+3]) in r1 for w in out[n:] for i in range(0,v,3))
    assert set(met.values())=={4} and br==0
    d=dict(players=v,group=3,rounds=2)
    d['lambda']=2; d.update(weeks=out,blocks=B,block_repeats=br,lane_balance_exact=off==0,lane_off_bowlers=off,lane_counts={str(p):lc[p] for p in P},
      position_counts={str(p):[sum(w.index(p)%3==q for w in out) for q in range(3)] for p in P},prefix_spread=ps,repeated_groups=rep,method=note)
    json.dump(d,open(f'draws/{name}.json','w'),indent=1); st=list(accumulate([0]+B))
    h=[f"# {v} players, 3 per lane pair, {T} weeks (two rounds): every couple meets exactly 4 times (2 per round).",f"# Weeks 1-{n} are v{v} of 22 December 2026 (contrib/issues-2026-12-22/05-pattern-lanes-trios) unchanged.",
       f"# Oil-pattern blocks (consecutive weeks): {' + '.join(map(str,B))} = {T} weeks; no couple meets twice on one pattern."]+[f"#   block {i+1}: weeks {st[i]+1}-{st[i+1]}" for i in range(len(B))]+[
       f"# Lane pairs: {'exact (floor/ceil for every bowler)' if off==0 else f'{off} bowler(s) off'}; positions balanced. Worst prefix spread {max(ps[:-1])}.",f"# Groups from round 1 that bowl together again in round 2: {rep}.","# "+note,
       "# Groups of 3 in lane-pair order from first_lane up; within a group: left lane 1st, right lane 1st, left lane 2nd."]
    open(f'draws/{name}.toml','w').write('\n'.join(h)+'\n[schedule]\nweeks = [\n'+''.join('  '+json.dumps(w)+',\n' for w in out)+']\n'); print(name,B,how,'lane off',off,'repeats',rep)
main()
