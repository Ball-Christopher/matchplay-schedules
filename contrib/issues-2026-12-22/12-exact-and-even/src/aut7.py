import json,itertools,collections
D=json.load(open('../../../hybrid/tools/uniform/check017/packing24/seven.json'))
def auts(W):
    B=[frozenset(x-1 for x in g) for w in W for g in w]; wk={b:i//6 for i,b in enumerate(B)}
    at=[[b for b in B if p in b] for p in range(24)]
    met=[[None]*24 for _ in range(24)]
    for b in B:
        for x in b:
            for y in b:
                if x!=y: met[x][y]=b
    inv=[]
    res=[]
    def ext(m,used):
        # propagate: pick unmapped point with most mapped mates
        if len(m)==24:
            if all(frozenset(m[x] for x in b) in wk for b in B): res.append([m[i] for i in range(24)])
            return
        best=None
        for p in range(24):
            if p in m: continue
            c=set(range(24))-used
            for q in m:
                b=met[p][q]
                if b is None: c={r for r in c if met[r][m[q]] is None}
                else:
                    bb=met  # images in the same foursome
                    c={r for r in c if met[r][m[q]] is not None}
                    for z in b:
                        if z in m and z!=q: c={r for r in c if r in met[m[z]][m[q]]} if met[m[z]][m[q]] else set()
            if best is None or len(c)<len(best[1]): best=(p,c)
            if not c:return
        p,c=best
        for r in c: ext({**m,p:r},used|{r})
    ext({},set())
    return res,wk,B
if __name__=='__main__':
    for d in D:
        r,wk,B=auts(d['fours']); print(d['automorphisms'],len(r))
        T=collections.Counter()
        for a in r:
            c=[];s=set()
            for i in range(24):
                if i not in s:
                    k=0;j=i
                    while j not in s:s.add(j);j=a[j];k+=1
                    c.append(k)
            wp=[wk[frozenset(a[x] for x in B[6*w])] for w in range(7)]
            T[tuple(sorted(collections.Counter(c).items())),sum(wp[i]==i for i in range(7))]+=1
        for k,v in T.items(): print('  cycles',k[0],'weeks kept',k[1],'elements',v)
