"""Positions (every bowler once in each position in every four weeks: edge colouring), then library JSON and TOML.
usage: finish.py WEEKS.txt NAME  -> ../NAME.json/.toml (70 weeks) ; with ROUND1NAME as third argument also the first 35 weeks."""
import json,sys
from collections import Counter
from itertools import combinations,accumulate
P=range(1,37)
def colour(groups,k=4):
    U,V={},[{} for _ in groups]
    for gi,g in enumerate(groups):
        for p in g:
            u=U.setdefault(p,{}); a=next(c for c in range(k) if c not in u); b=next(c for c in range(k) if c not in V[gi])
            if a!=b:
                path,node,side,c=[],gi,1,a
                while True:
                    n=(V[node] if side else U[node]).get(c)
                    if n is None: break
                    path.append((n,node,c) if side else (node,n,c)); node,side,c=n,1-side,a+b-c
                for q,h,c in path: del U[q][c],V[h][c]
                for q,h,c in path: U[q][a+b-c]=h; V[h][a+b-c]=q
            u[a]=gi; V[gi][a]=p
    return [[r[c] for c in range(k)] for r in V]
def write(W,name,B,rounds,note):
    T=len(W); met=Counter(); ps=[]; cs=list(combinations(P,2)); prs=[]
    for w in W:
        e=[c for i in range(0,36,4) for c in combinations(sorted(w[i:i+4]),2)]; prs.append(e); met.update(e); x=[met[c] for c in cs]; ps.append(max(x)-min(x))
    st=[0]+list(accumulate(B)); br=sum(sum(x-1 for x in Counter(e for w in prs[a:b] for e in w).values()) for a,b in zip(st,st[1:]))
    lc={p:[sum(w.index(p)//4==l for w in W) for l in range(9)] for p in P}; off=sum(max(c)-min(c)>1 for c in lc.values()); assert br==0 and off==0 and set(met.values())=={3*rounds}
    d=dict(players=36,group=4,rounds=rounds); d['lambda']=3
    d.update(weeks=W,blocks=B,block_repeats=br,lane_balance_exact=True,lane_off_bowlers=0,lane_counts={str(p):lc[p] for p in P},position_counts={str(p):[sum(w.index(p)%4==q for w in W) for q in range(4)] for p in P},prefix_spread=ps,method=note)
    h=[f"# 36 players, 4 per lane pair, {T} weeks"+(" (two rounds): every couple meets exactly 6 times (3 per round)." if rounds==2 else ": every couple meets exactly 3 times.")]
    h+=[f"# Oil-pattern blocks (consecutive weeks): {' + '.join(map(str,B))} = {T} weeks; no couple meets twice on one pattern."]+[f"#   block {i+1}: weeks {st[i]+1}-{st[i+1]}" for i in range(len(B))]
    h+=[f"# Lane pairs: exact (floor/ceil for every bowler); positions balanced. Worst prefix spread {max(ps[:-1])}."]
    if rounds==2:
        r1={frozenset(w[i:i+4]) for w in W[:35] for i in range(0,36,4)}; rep=sum(frozenset(w[i:i+4]) in r1 for w in W[35:] for i in range(0,36,4)); d['repeated_groups']=rep; h+=[f"# Groups from round 1 that bowl together again in round 2: {rep}."]
    h+=["# "+note,"# Groups of 4 in lane-pair order from first_lane up; within a group: left lane 1st, right lane 1st, left lane 2nd, right lane 2nd."]
    json.dump(d,open(f'../{name}.json','w')); open(f'../{name}.toml','w').write('\n'.join(h)+'\n[schedule]\nweeks = [\n'+''.join('  '+json.dumps(w)+',\n' for w in W)+']\n'); print(name,B)
if __name__=='__main__':
    W=[list(map(int,l.split())) for l in open(sys.argv[1])]; out=[]
    for t in range(0,70,4):
        r=colour([w[i:i+4] for w in W[t:t+4] for i in range(0,36,4)]); out+=[[p for g in r[i:i+9] for p in g] for i in range(0,len(r),9)]
    m="Bowlers are four layers of Z3xZ3. Each 11-week pattern is one base week moved by the nine translations, lanes included, plus two transversal weeks; two more transversal weeks finish the round (contrib/issues-2026-12-22/15-v36-x2)."
    write(out,sys.argv[2],[11,11,11,4,11,11,11],2,m+" Round 2 is built the same way with its two odd weeks first, so they share a pattern with round 1's last two.")
    if len(sys.argv)>3: write(out[:35],sys.argv[3],[11,11,11,2],1,m)
