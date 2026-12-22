"""Write the two-round and vacancy files. build.py vac | build.py x2 V LINEFILE"""
import json,sys,os
from pathlib import Path
from collections import Counter
from itertools import combinations,accumulate
H=Path(__file__).resolve().parents[1]; sys.path[:0]=[str(H/'src'),str(H.parents[1]/'15-v36-x2/src')]
from finish import colour
HOW='contrib/issues-2026-12-22/12-exact-and-even'
END="# Groups of 4 in lane-pair order from first_lane up; within a group: left lane 1st, right lane 1st, left lane 2nd, right lane 2nd."
def save(name,W,V,B,rounds,head,note,vac=None):
    L=V//4; real=[p for p in range(1,V+1) if p!=vac]; cs=list(combinations(real,2)); met=Counter(); ps=[]; T=len(W)
    for w in W:
        met.update(c for i in range(0,V,4) for c in combinations(sorted(w[i:i+4]),2)); x=[met[c] for c in cs]; ps.append(max(x)-min(x))
    lc={p:[sum(w.index(p)//4==l for w in W) for l in range(L)] for p in real}; pc={p:[sum(w.index(p)%4==q for w in W) for q in range(4)] for p in real}
    assert set(met[c] for c in cs)=={3*rounds} and all(max(c)-min(c)<2 for c in [*lc.values(),*pc.values()])
    st=[0]+list(accumulate(B)); assert st[-1]==T
    for a,b in zip(st,st[1:]): assert max(Counter(c for w in W[a:b] for i in range(0,V,4) for c in combinations(sorted(w[i:i+4]),2)).values())==1
    d=dict(players=V,group=4,rounds=rounds); d['lambda']=3
    d.update(weeks=W,blocks=B,block_repeats=0,lane_balance_exact=True,lane_off_bowlers=0,lane_counts={str(p):lc[p] for p in real},position_counts={str(p):pc[p] for p in real},prefix_spread=ps,method=note)
    h=head+[f"# Oil-pattern blocks (consecutive weeks): {' + '.join(map(str,B))} = {T} weeks; no couple meets twice on one pattern."]+[f"#   block {i+1}: weeks {st[i]+1}-{st[i+1]}" for i in range(len(B))]
    if vac: d['vacant']=vac
    else: h.append(f"# Lane pairs: exact (floor/ceil for every bowler); positions balanced. Worst prefix spread {max(ps[:-1])}.")
    if rounds==2:
        g=lambda w:{frozenset(w[i:i+4]) for i in range(0,V,4)}; r1=set().union(*map(g,W[:V-1])); rep=sum(len(g(w)&r1) for w in W[V-1:]); d['repeated_groups']=rep; h.append(f"# Groups from round 1 that bowl together again in round 2: {rep}.")
    h+=['# '+note,END]; json.dump(d,open(H/f'{name}.json','w')); (H/f'{name}.toml').write_text('\n'.join(h)+'\n[schedule]\nweeks = [\n'+''.join('  '+json.dumps(w)+',\n' for w in W)+']\n'); print(name,B)
if sys.argv[1]=='vac':
    for V,p in ((36,7),(24,4)):
        d=json.load(open(H.parent/f'v{V}_oil.json')); s=lambda x:V if x==p else p if x==V else x
        save(f'v{V}_vacant',[[s(x) for x in w] for w in d['weeks']],V,d['blocks'],1,[f"# {V-1} players, 4 per lane pair (one slot empty each week: player {V}), every couple meets 3 time(s);","# lane pairs exact; empty slot rotates over the lane pairs; positions balanced."],
          f"v{V}_oil of 22 December 2026 ({HOW}) with bowler {p} made the empty slot, renumbered to {V}.",V)
else:
    V=int(sys.argv[2]); n=list(map(int,open(sys.argv[3]).read().split()))[8:]; R2=[n[V*i:V*i+V] for i in range(V-1)]; d=json.load(open(H.parent/f'v{V}_oil.json')); W=d['weeks'][:]
    miss={p:({0,1,2,3}-{w.index(p)%4 for w in W[(V-1)//4*4:]}).pop() for p in range(1,V+1)}
    W.append([p for i in range(0,V,4) for p in sorted(R2[0][i:i+4],key=miss.get)])
    for t in range(1,V-1,4):
        c=colour([w[i:i+4] for w in R2[t:t+4] for i in range(0,V,4)]); W+=[[p for g in c[i:i+V//4] for p in g] for i in range(0,len(c),V//4)]
    rev=sys.argv[4]=='rev'; B=d['blocks']; C=B[::-1] if rev else B; B=B[:-1]+[B[-1]+C[0]]+C[1:] if V==36 else B+C
    save(f'v{V}_oil_x2',W,V,B,2,[f"# {V} players, 4 per lane pair, {2*V-2} weeks (two rounds): every couple meets exactly 6 times (3 per round).",f"# Weeks 1-{V-1} are v{V}_oil unchanged."],
      f"Round 1 is v{V}_oil of 22 December 2026 ({HOW}). Round 2 is round 1"+(" with its weeks in reverse order," if rev else " with")+" its bowlers and lane pairs renamed so that lanes stay exact over both rounds and no foursome comes back"+(", and the two short ends make one four-week pattern." if V==36 else "."))
