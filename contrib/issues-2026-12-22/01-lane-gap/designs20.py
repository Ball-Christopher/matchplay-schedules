"""Write the designs of the Z_5 family of contrib/pattern-lanes-2026-12-13/fours (no repeated foursome), after two controls."""
import json,itertools,sys
sys.path.insert(0,'../../prefix-2026-12-12');sys.dont_write_bytecode=True
from exhaustive import revised; from search import WEEKS
N=5
def line(wk): return ' '.join(str(sum(1<<p for p in g)) for w in wk for g in w)
open('control20.txt','w').write('\n'.join(line([[[p-1 for p in g] for g in w] for w in d]) for d in (WEEKS,revised()))+'\n')
def dev(w): return [[[(p//N)*N+(p%N+h)%N for p in g] for g in w] for h in range(N)]
slopes=[[[N*i+(h+s*i)%N for i in range(4)] for h in range(N)] for s in range(1,N)]
weeks=[tuple(map(tuple,w)) for w in json.load(open('../../pattern-lanes-2026-12-13/fours/bw20.json'))]
mixed=lambda w:frozenset((p//N,q//N,(q-p)%N) for g in w for p,q in itertools.combinations(sorted(g),2) if p//N!=q//N)
nz=frozenset((i,j,d) for i in range(4) for j in range(i+1,4) for d in range(1,N))
cand=[(w,nz-m) for w in weeks for m in [mixed(w)] if all((i,j,0) in m for i in range(4) for j in range(i+1,4))]
by={}
for w,m in cand: by.setdefault(m,[]).append(w)
n=t=0
with open('designs20.txt','w') as f:
    for (a,ma),(b,mb) in itertools.combinations(cand,2):
        if ma&mb: continue
        for c in by.get(nz-ma-mb,[]):
            if c>b:
                t+=1; flat=dev(a)+dev(b)+dev(c)+slopes
                if len({frozenset(g) for w in flat for g in w})<95: continue
                n+=1; f.write(line(flat)+'\n')
print(t,'triples',n,'without a repeated foursome')
