"""Keep the true rounds (every couple exactly three times), count them up to renaming, and find the library's oil round among them."""
import glob,json,pynauty
from itertools import combinations
from collections import Counter,defaultdict
def cert(g):
    ad={}
    for w in range(23):
        ad[162+w]=[185+min(w//6,3)]
        for j in range(6): ad[24+6*w+j]=[x for x in range(24) if g[6*w+j]>>x&1]+[162+w]
    return pynauty.certificate(pynauty.Graph(189,adjacency_dict=ad,vertex_coloring=[set(range(24)),set(range(24,162)),set(range(162,185)),set(range(185,189))]))
def ok(g):
    c=Counter(p for m in g for p in combinations([x for x in range(24) if m>>x&1],2)); return len(c)==276 and set(c.values())=={3}
S={}
for fn in sorted(glob.glob('v?_*.txt')):
    n=0
    for l in open(fn):
        r=list(map(int,l.split()))
        if ok(r[2:]): n+=1; S.setdefault(cert(r[2:]),(r[0],r[1],fn,l))
    print(fn,n,flush=True)
print('rounds up to renaming',len(S),'by (repeated foursomes, fourth pattern kept by sigma):',sorted(Counter(v[:2] for v in S.values()).items()))
W=json.load(open('/Users/chris/Documents/projects/League/schedules/4way/v24_oil.json'))['weeks']
o=[sum(1<<(x-1) for x in W[t][4*l:4*l+4]) for t in [*range(6),*range(11,23),*range(6,11)] for l in range(6)]
c=cert(o); print('library oil round found:',S[c][:3] if c in S else None)
open('rounds.txt','w').writelines(v[3] for v in sorted(S.values()))
