"""Season text is a valid one-meeting season? usage: chk.py files"""
import sys
from collections import Counter
for f in sys.argv[1:]:
    L=[list(map(int,l.split())) for l in open(f)];v,G,R=L[0];m=Counter();mix=[Counter() for _ in range(v)]
    for l in L[1:]:
        i=1;s=[]
        for _ in range(l[0]):
            g=l[i+1:i+1+l[i]];i+=1+l[i];s+=g
            for a in g: mix[a][len(g)]+=1
            for a in g:
                for b in g:
                    if a<b: m[a,b]+=1
        assert sorted(s)==list(range(v)),f
    assert len(m)==v*(v-1)//2 and set(m.values())=={1},f
    assert all(c==mix[0] for c in mix);print(f,'ok',dict(mix[0]),[l[0] for l in L[1:]])
