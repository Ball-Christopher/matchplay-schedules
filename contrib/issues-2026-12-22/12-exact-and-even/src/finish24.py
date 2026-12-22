"""orderg output -> least walk -> positions -> ../v24_oil.json/.toml. usage: finish24.py ORDERED.txt"""
import sys,os,random,json
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'../../15-v36-x2/src')); import finish
from collections import Counter
from itertools import combinations,accumulate
T=open(sys.argv[1]).read().split('\n'); B=[int(x) for x in T[0].split()[6:]]; W=[list(map(int,l.split())) for l in T[1:24]]; V=24;L=6
at=[{p:i//4 for i,p in enumerate(w)} for w in W]; M=Counter((a[p],b[p]) for a,b in zip(at,at[1:]) for p in a)
q=min(__import__('itertools').permutations(range(L)),key=lambda q:sum(n*abs(q[i]-q[j]) for (i,j),n in M.items()))
X=[]
for w in W:
    r=[None]*L
    for l in range(L): r[q[l]]=w[4*l:4*l+4]
    X.append(r)
# positions: every four weeks a bowler takes each position once (last three weeks: three different ones)
out=[]
for t in range(0,23,4):
    r=finish.colour([g for w in X[t:t+4] for g in w]); out+=[[p for g in r[i:i+L] for p in g] for i in range(0,len(r),L)]
W=out; P=range(1,V+1); met=Counter(); ps=[]
for w in W:
    met.update(c for i in range(0,V,4) for c in combinations(sorted(w[i:i+4]),2)); x=[met[c] for c in combinations(P,2)]; ps.append(max(x)-min(x))
lc={p:[sum(w.index(p)//4==l for w in W) for l in range(L)] for p in P}; assert set(met.values())=={3} and all(max(c)-min(c)<=1 for c in lc.values())
note="Groups: one of the eight rounds without a repeated foursome from contrib/issues-2026-12-22/02-best-24. Lanes: complete search over lanes that follow the round's order-3 symmetry (contrib/issues-2026-12-22/12-exact-and-even)."
d=dict(players=24,group=4,rounds=1); d['lambda']=3
d.update(weeks=W,blocks=B,block_repeats=0,lane_balance_exact=True,lane_off_bowlers=0,lane_counts={str(p):lc[p] for p in P},position_counts={str(p):[sum(w.index(p)%4==k for w in W) for k in range(4)] for p in P},prefix_spread=ps,method=note)
st=[0]+list(accumulate(B)); h=["# 24 players, 4 per lane pair, 23 weeks: every couple meets exactly 3 times.",f"# Oil-pattern blocks (consecutive weeks): {' + '.join(map(str,B))} = 23 weeks; no couple meets twice on one pattern. No foursome repeats."]+[f"#   block {i+1}: weeks {st[i]+1}-{st[i+1]}" for i in range(4)]+[f"# Lane pairs: exact (floor/ceil for every bowler); positions balanced. Worst prefix spread {max(ps[:-1])}.","# "+note,"# Groups of 4 in lane-pair order; within a group: left lane 1st, right lane 1st, left lane 2nd, right lane 2nd."]
os.chdir(H); json.dump(d,open('../v24_oil.json','w')); open('../v24_oil.toml','w').write('\n'.join(h)+'\n[schedule]\nweeks = [\n'+''.join('  '+json.dumps(w)+',\n' for w in W)+']\n'); print(B)
