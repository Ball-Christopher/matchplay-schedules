"""Every scored measure, from the file alone. usage: compare.py files..."""
import json,sys
from collections import Counter
from itertools import combinations
print('| File | Mix | Lane pairs | Off | Visits out | Most visits | Same-lane moves (worst bowler) | Repeated groups | Repeated trios | Position spread | Lane pairs crossed per move | Couples most often together |\n|---|---|--:|--:|--:|--:|---|--:|--:|--:|--:|--:|')
for f in sys.argv[1:]:
    d=json.load(open(f)); v=d['players']; W=d['weeks']; R=len(W); G=max(x['lane'] for w in W for x in w); B=range(1,v+1)
    at=[{p:x['lane'] for x in w for p in x['group']} for w in W]; assert all(set(a)==set(B) for a in at)
    sc=Counter(tuple(sorted(e)) for w in W for x in w for e in x['scored']); tog=Counter(e for w in W for x in w for e in combinations(sorted(x['group']),2))
    assert set(sc)==set(combinations(B,2)) and set(sc.values())=={1} and sum(sc.values())==len(tog)
    mix={tuple(sorted(Counter(sum(p in e for x in w for e in x['scored']) for w in W).items())) for p in B}; assert len(mix)==1
    lo,hi=R//G,-(-R//G); V={p:Counter(a[p] for a in at) for p in B}; out={p:sum(max(0,V[p][l]-hi,lo-V[p][l]) for l in range(1,G+1)) for p in B}
    st={p:sum(a[p]==b[p] for a,b in zip(at,at[1:])) for p in B}; pos=Counter((p,len(x['group']),i) for w in W for x in w for i,p in enumerate(x['group']))
    sp=max(max(c)-min(c) for p in B for n in (2,3,4) for c in [[pos[p,n,i] for i in range(n)]])
    gr=Counter(tuple(sorted(x['group'])) for w in W for x in w); t3=Counter(t for g in gr for t in combinations(g,3))
    print('|',' | '.join(map(str,[f.split('/')[-1],'/'.join(str(dict(next(iter(mix))).get(i,0)) for i in (1,2,3)),G,sum(x>0 for x in out.values()),sum(out.values()),max(max(c.values()) for c in V.values()),f'{sum(st.values())} ({max(st.values())})',sum(n-1 for n in gr.values()),sum(n>1 for n in t3.values()),sp,'%.2f'%(sum(abs(a[p]-b[p]) for a,b in zip(at,at[1:]) for p in B)/v/(R-1)),max(tog.values())])),'|')
