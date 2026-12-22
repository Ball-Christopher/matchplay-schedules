"""Every measure the library scores, recounted from seats alone. usage: measure.py file.json ..."""
import json,sys
from collections import Counter
from itertools import combinations
def measure(W,blocks=None):
    v=len(W[0]);L=v//4;B=len(W);P=range(1,v+1);r={}
    assert all(sorted(w)==list(P) for w in W)
    met=Counter({c:0 for c in combinations(P,2)});lane={p:[0]*L for p in P};pos={p:[0]*4 for p in P};g4=Counter()
    sp=[];gap=[];hi=0;posgap=0;E=[];at=[]
    for w in W:
        e=set();a={}
        for l in range(L):
            g=w[4*l:4*l+4];g4[frozenset(g)]+=1;e|={c for c in combinations(sorted(g),2)}
            for q,p in enumerate(g):lane[p][l]+=1;pos[p][q]+=1;a[p]=l
        met.update(e);E.append(e);at.append(a);sp.append(max(met.values())-min(met.values()))
        G=[max(x)-min(x) for x in lane.values()];gap.append(max(G));hi+=sum(x>2 for x in G);posgap=max(posgap,max(max(x)-min(x) for x in pos.values()))
    r['meet']=sorted(set(met.values()));r['repeated foursomes']=sum(c-1 for c in g4.values());r['lane bowlers off']=sum(max(x)-min(x)>1 for x in lane.values())
    r['peak spread']=max(sp);r['weeks at spread 2+']=sum(x>1 for x in sp);r['peak lane gap']=max(gap);r['weeks at gap 3+']=sum(x>2 for x in gap);r['bowler-weeks at gap 3+']=hi;r['peak position gap']=posgap
    r['same lane next week']=sum(at[t][p]==at[t-1][p] for t in range(1,B) for p in P);r['couples in consecutive weeks']=sum(len(E[t]&E[t-1]) for t in range(1,B))
    r['mean walk']=round(sum(abs(at[t][p]-at[t-1][p]) for t in range(1,B) for p in P)/v/(B-1),3)
    gb=[0];cur=set()
    for e in E:
        if e&cur:cur=set();gb.append(0)
        cur|=e;gb[-1]+=1
    r['patterns (greedy)']=gb; bl=blocks or gb
    ex=0;i=0
    for b in bl:
        for p in P:
            c=Counter(a[p] for a in at[i:i+b]);ex+=sum(max(0,c[l]- -(-b//L))+max(0,b//L-c[l]) for l in range(L))
        i+=b
    r['lane excess in patterns']=ex;return r
if __name__=='__main__':
    R=[]
    for f in sys.argv[1:]:
        W=json.load(open(f))['weeks'];R.append(measure(W))
    for k in R[0]:print(f'{k:32}',*(str(r[k]) for r in R),sep=' | ')
