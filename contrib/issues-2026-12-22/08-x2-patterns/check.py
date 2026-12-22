"""Independent check of draws/: reads only the weeks (shares no code with the search).  python3 check.py"""
import json,re,sys
from collections import Counter
from pathlib import Path
here=Path(__file__).resolve().parent; root=here.parents[2]; ok=True
for f,name,best in (('3way-v18_x2','3way/v18',10),('3way-v30_x2','3way/v30',21)):
    d=json.loads((here/'draws'/(f+'.json')).read_text()); W=d['weeks']; k=d['group']; v=d['players']; L=v//k; T=len(W); n=T//2
    one=json.loads((root/(name+'.json')).read_text())['weeks']; tw=[json.loads(x) for x in re.findall(r'^\s*(\[[0-9, ]+\]),\s*$',(here/'draws'/(f+'.toml')).read_text(),re.M)]
    C=[[(min(x,y),max(x,y)) for g in range(0,v,k) for i,x in enumerate(w[g:g+k]) for y in w[g:g+k][:i]] for w in W]
    def r(cs,m,lo,hi): c=Counter(cs); return len(c)==m and lo<=min(c.values()) and max(c.values())<=hi
    pairs=v*(v-1)//2; blocks=1; seen=set()
    for c in C:
        if seen&set(c): blocks+=1; seen=set()
        seen|=set(c)
    G=[{frozenset(w[g:g+k]) for g in range(0,v,k)} for w in W]
    t={'round 1 unchanged, positions included':W[:n]==one,'toml equals json':tw==W,'weeks are permutations':all(sorted(w)==list(range(1,v+1)) for w in W),
       'couples 2 a round, 4 in all':r(sum(C[:n],[]),pairs,2,2) and r(sum(C[n:],[]),pairs,2,2),
       'season lanes exact':r([(x,i//k) for w in W for i,x in enumerate(w)],v*L,T//L,-(-T//L)),
       'season positions even':r([(x,i%k) for w in W for i,x in enumerate(w)],v*k,T//k,-(-T//k)),
       'no trio twice':len(set().union(*G))==T*L,f'patterns {blocks}':blocks<best or blocks==20}
    print(f,t); ok&=all(t.values())
sys.exit(not ok)
