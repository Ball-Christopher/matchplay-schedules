"""Reduce the runs in ham.txt to inequivalent ones and list every perfectly even lane layout of each.
Bowlers (x,i), x in Z3xZ3 written 0-8, layer i. Normal form: unmet couples are difference 0 on 0-1,1-2,2-3 and 1 on 3-0.
A layout: lane l[g] for base group g (week t: lane l[g]+t), lane c+x for the transversal group with index x.
Even means every bowler visits every lane pair once or twice in the 11 weeks.
Writes runs.json: [{base,T1,T2,layouts:[[l0..l8,c1,c2],...]}]"""
import json, itertools, sys
sub=[[((a//3-b//3)%3)*3+(a-b)%3 for b in range(9)] for a in range(9)]
add=[[((a//3+b//3)%3)*3+(a+b)%3 for b in range(9)] for a in range(9)]
GL=[]
for p in range(1,9):
    for q in range(1,9):                      # images of (0,1)=1 and (1,0)=3
        m=[0]*9
        for u in range(3):
            for v in range(3):
                z=0
                for _ in range(u): z=add[z][q]
                for _ in range(v): z=add[z][p]
                m[3*u+v]=z
        if len(set(m))==9: GL.append(m)
assert len(GL)==48
def tcanon(base):                             # base week up to the 9 translations
    return min(tuple(sorted(tuple(sorted(9*(p//9)+add[p%9][t] for p in g)) for g in base)) for t in range(9))
DI=[tuple((r+k*s)%4 for k in range(4)) for r in range(4) for s in (1,-1)]
def images(base,T,L):
    d={}
    for i,j,x in L: d[i,j]=x; d[j,i]=sub[0][x]
    for o in DI:                              # new layer k is old layer o[k]
        s=0
        for k in range(4): s=add[s][d[o[k],o[(k+1)%4]]]
        b=[0]*4
        for k in range(3): b[k+1]=add[b[k]][d[o[k],o[k+1]]]    # subtract b[k] from new layer k
        inv={o[k]:k for k in range(4)}
        for m in GL:
            if m[s]!=1: continue
            f=lambda p:9*inv[p//9]+m[sub[p%9][b[inv[p//9]]]]
            nb=tcanon([[f(p) for p in g] for g in base])
            nT=[]
            for t in T:
                q=[None]*4
                for i in range(4): y=f(9*i+t[i]); q[y//9]=y%9
                nT.append(tuple(sub[y][q[0]] for y in q))
            yield nb,tuple(sorted(nT))
def layouts(base,T):
    out=[]
    ly=[[(p//9,p%9) for p in g] for g in base]
    for c1 in range(9):
        for c2 in range(9):
            cnt=[[0]*9 for _ in range(4)]
            for i in range(4): cnt[i][sub[c1][T[0][i]]]+=1; cnt[i][sub[c2][T[1][i]]]+=1
            if max(map(max,cnt))>2: continue
            miss=[sum(c==0 for c in cnt[i]) for i in range(4)]; left=[9]*4
            l=[0]*9
            def rec(g,used):
                if g==9: out.append(l[:]+[c1,c2]); return
                for v in ([0] if g==0 else range(9)):
                    if used>>v&1: continue
                    ok=True;done=[]
                    for i,y in ly[g]:
                        z=sub[v][y];done.append((i,z)); cnt[i][z]+=1; left[i]-=1
                        if cnt[i][z]==1: miss[i]-=1
                        if cnt[i][z]>2 or miss[i]>left[i]: ok=False
                    if ok: l[g]=v; rec(g+1,used|1<<v)
                    for i,z in done:
                        cnt[i][z]-=1; left[i]+=1
                        if cnt[i][z]==0: miss[i]+=1
            rec(0,0)
    return out
seen={};runs=[]
for line in open(sys.argv[1] if len(sys.argv)>1 else 'ham.txt'):
    a,t1,t2,b=line.split('|'); L=[(int(x[0]),int(x[1]),int(x[2])) for x in a.split()]
    b=list(map(int,b.split())); base=[b[i:i+4] for i in range(0,36,4)]
    T=[tuple(map(int,t.split())) for t in (t1,t2)]
    key=min(images(base,T,L))
    if key in seen: seen[key]+=1; continue
    seen[key]=1
    nb,nT=key; lay=layouts(nb,nT); runs.append(dict(base=nb,T=nT,layouts=lay)); print(len(runs),'layouts',len(lay),flush=True)
print('classes',len(seen),sorted(seen.values()))
json.dump(runs,open('runs.json','w'))
