"""Positive controls for routes.cpp: the published 28-bowler draw (63 foursomes, 9 weeks) with its own
involutions, and the same with one or two fixed bowlers deleted (27: a trio a week, 26: trios and a pair).
Finds involutions of the draw, then writes jobs whose blocks follow the involution's week structure.
control28.py <out prefix>"""
import json,itertools,sys
d=json.load(open('../../../4way/v28.json'))
W=[[tuple(sorted(w[i:i+4]))for i in range(0,28,4)]for w in d['weeks']]
m=min(min(g)for w in W for g in w);W=[[tuple(v-m for v in g)for g in w]for w in W]
bl={g:i for i,w in enumerate(W)for g in w};pair={}
for g in bl:
    for a,b in itertools.permutations(g,2):pair[a,b]=g
assert len(pair)==28*27
def extend(mp):
    # close a partial involution under 'image of a block is a block'
    ch=True
    while ch:
        ch=False
        for g in bl:
            k=[v for v in g if v in mp]
            if len(k)>=2:
                im={mp[v]for v in k}
                if len(im)<len(k):return None
                h=pair[tuple(sorted(im))[:2]]
                if not im<=set(h):return None
                r=[v for v in g if v not in mp];s=[v for v in h if v not in im]
                if len(r)==1:
                    if s[0]in mp and mp[s[0]]!=r[0]:return None
                    mp[r[0]]=s[0];mp[s[0]]=r[0];ch=True
    return mp
found={}
def rec(mp):
    mp=extend(dict(mp))
    if mp is None:return
    fr=[v for v in range(28)if v not in mp]
    if not fr:
        if all(tuple(sorted(mp[v]for v in g))in bl for g in bl) and any(mp[v]!=v for v in mp):
            wk=[{bl[tuple(sorted(mp[v]for v in g))]for g in w}for w in W];ok=all(len(x)==1 for x in wk)
            f=sum(mp[v]==v for v in mp);F=sum(x=={i}for i,x in enumerate(wk))
            found.setdefault((f,F if ok else'weeks broken'),[]).append(mp)
        return
    v=fr[0]
    for u in fr:rec({**mp,v:u,u:v})
rec({})
print({k:len(v)for k,v in found.items()},file=sys.stderr)
def job(mp,dele,name):
    fx=[v for v in range(28)if mp[v]==v and v not in dele];ix={v:i for i,v in enumerate(fx)};L=[];seen=set();n=0
    for i,w in enumerate(W):
        if i in seen:continue
        j=bl[tuple(sorted(mp[v]for v in w[0]))];seen|={i,j};b=[];done=set()
        for g in w:
            if g in done:continue
            h=tuple(sorted(mp[v]for v in g));g2=[v for v in g if v not in dele];mask=sum(1<<ix[v]for v in g2 if v in ix);mv=[v for v in g2 if v not in ix]
            if not mv:continue
            if i==j and h==g:b.append((len(mv)//2,2,mask,len(g2)))
            else:
                b.append((len(mv),1,mask,len(g2)))
                if i==j:done.add(h)
        b.sort();L.append((i==j,b))
    L.sort(key=lambda x:(not x[0],x[1]))
    N=(28-len(dele)-len(fx))//2;o=[f'JOB {name} {len(fx)} {sum(t for t,_ in L)} {N} 0 {len(L)}']
    o+=[f'{int(t)} {len(b)} '+'  '.join('%d %d %d %d'%x for x in b)for t,b in L]+['1','0'];return'\n'.join(o)
for (f,F),l in found.items():
    if F=='weeks broken':continue
    mp=l[0];fx=[v for v in mp if mp[v]==v]
    for k in(0,1,2):
        if k<=len(fx):open(f'{sys.argv[1]}_{f}_{F}_del{k}.txt','w').write(job(mp,fx[:k],2800+k)+'\n')
