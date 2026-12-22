"""4w16 without relying on the plane of order 4 being unique: any two weeks form a 4x4 board (a group of one meets each group of the other once),
the other three weeks are mutually orthogonal Latin squares. Lists every such set of three; writes each for all16."""
from itertools import permutations, combinations
S=[]
def rec(rows):
    if len(rows)==4: S.append(tuple(rows));return
    for p in permutations(range(4)):
        if all(p[c]!=r[c] for r in rows for c in range(4)): rec(rows+[p])
rec([(0,1,2,3)])
orth=lambda a,b:len({(a[r][c],b[r][c]) for r in range(4) for c in range(4)})==16
T=[t for t in combinations(S,3) if all(orth(a,b) for a,b in combinations(t,2))]
print(len(S),'squares',len(T),'sets of three')
for i,t in enumerate(T):
    W=[[4*r+c+1 for r in range(4) for c in range(4)],[4*r+c+1 for c in range(4) for r in range(4)]]+[[4*r+s[r].index(x)+1 for x in range(4) for r in range(4)] for s in t]
    open(f'tmp/mols{i}.txt','w').write('\n'.join(' '.join(map(str,w)) for w in W))
