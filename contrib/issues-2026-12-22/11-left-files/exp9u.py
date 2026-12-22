"""z9u output lines -> season text (36, 12 lane pairs, 12 weeks). usage: exp9u.py group out_prefix < z9u.txt"""
import sys
gr=int(sys.argv[1])
add=(lambda i,j:(i//3+j//3)%3*3+(i+j)%3) if gr else (lambda i,j:(i+j)%9)
sg=lambda x,k:x//9*9+add(x%9,k)
for n,l in enumerate(sys.stdin):
    v=list(map(int,l.split()));P=v[2:49]
    W=[[[sg(x,k) for x in P[4*i:4*i+4]] for i in range(9)] for k in range(9)]
    W+=[[[sg(x,k) for x in P[a:a+4]] for k in range(9)] for a in (36,40)]
    W.append([[sg(x,k) for x in P[44:47]] for k in range(9)]+[[sg(27+r,k) for k in (0,3,6)] for r in range(3)])
    m=set()
    for w in W:
        assert sorted(x for g in w for x in g)==list(range(36))
        for g in w:
            for a in g:
                for b in g:
                    if a<b: assert (a,b) not in m; m.add((a,b))
    assert len(m)==630
    f=open(f'{sys.argv[2]}{n}.txt','w');print(36,12,12,file=f)
    for w in W: print(len(w),*[y for g in w for y in [len(g)]+g],file=f)
