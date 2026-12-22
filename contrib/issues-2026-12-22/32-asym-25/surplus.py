"""All surplus graphs E (couples meeting more than once, with multiplicity) an exact 1/1/7
scoring allows, with every involution preserving E, up to isomorphism.
Star: triangle xyz + edge ab + 2 disjoint path edges. Paw: r-s, r-t + ab + 3 disjoint path edges.
Bowlers with their 1-night in it (x,y,z,ends / r,ends) are distinct; a,b are never s,t.
Vertices are labelled 'f' (fixed) or swapped in pairs. cases() -> list of (profile, nfix, npairs, edges)
with fixed vertices 0..nfix-1 and swapped couples (nfix+2i, nfix+2i+1)."""
import itertools
from collections import Counter
def graphs():
    out={}
    for prof in('star','paw'):
        if prof=='star':
            base=[(0,1),(0,2),(1,2),(3,4),(5,6)];n=7;bad=set();Vs=[(base,n)]
        else:
            Vs=[]  # r=0, ends 1..6; s,t among ends or new
            P=[(1,2),(3,4),(5,6)]
            for s,t in itertools.combinations(range(1,9),2): Vs.append((P+[(0,s),(0,t)],9,{s,t}))
        for V in Vs:
            b,n=V[0],V[1];bad=V[2] if len(V)>2 else set()
            for a,c in itertools.combinations(range(n+2),2):
                if a in bad or c in bad:continue
                E=b+[(a,c)];out.setdefault(canon(E),prof if canon(E) not in out else out[canon(E)]);
                if out[canon(E)]!=prof:out[canon(E)]='both'
    return out
def norm(E):
    vs=sorted({v for e in E for v in e});m={v:i for i,v in enumerate(vs)};return[tuple(sorted((m[a],m[b])))for a,b in E],len(vs)
_c={}
def canon(E,col=None):
    E,n=norm(E) if col is None else (E,len(col))
    key=(tuple(sorted(E)),tuple(col) if col else None)
    if key in _c:return _c[key]
    c=Counter(E);adj=[[0]*n for _ in range(n)]
    for (a,b),k in c.items():adj[a][b]=adj[b][a]=k
    inv=[(sum(adj[v]),0 if col is None else col[v]) for v in range(n)]
    for _ in range(3):inv=[(inv[v],tuple(sorted((inv[u],adj[v][u])for u in range(n)if adj[v][u])))for v in range(n)]
    cl={}
    for v in range(n):cl.setdefault(repr(inv[v]),[]).append(v)
    best=None
    for ps in itertools.product(*[itertools.permutations(cl[k])for k in sorted(cl)]):
        o=[v for p in ps for v in p];pos={v:i for i,v in enumerate(o)}
        t=tuple(sorted(tuple(sorted((pos[a],pos[b])))for a,b in E))
        if best is None or t<best:best=t
    _c[key]=best;return best
def involutions(E):
    n=max(max(e)for e in E)+1;c=Counter(E)
    def rec(m):
        free=[v for v in range(n) if v not in m]
        if not free:
            if Counter(tuple(sorted((m[a],m[b])))for a,b in E)==c:yield dict(m)
            return
        v=free[0]
        for u in free:m[v]=u;m[u]=v;yield from rec(m);m.pop(v,None);m.pop(u,None)
    yield from rec({})
def cases():
    res=[]
    for E,prof in graphs().items():
        seen=set();E=list(E)
        for s in involutions(E):
            # canonical: union of edges and marked swap edges, brute force over class-preserving relabelling
            n=len(s);k=min((lambda p:(tuple(sorted(tuple(sorted((p[a],p[b])))for a,b in E)),tuple(p[s[q[i]]]for i in range(n))))({v:i for i,v in enumerate(q)}) for q in autos(E,n))
            if k in seen:continue
            seen.add(k)
            fx=[v for v in range(n)if s[v]==v];o=fx[:]
            for v in range(n):
                if s[v]>v:o+=[v,s[v]]
            pos={v:i for i,v in enumerate(o)}
            res.append((prof,len(fx),(n-len(fx))//2,sorted(tuple(sorted((pos[a],pos[b])))for a,b in E)))
    return res
_a={}
def autos(E,n):
    k=tuple(E)
    if k not in _a:
        c=Counter(E);adj=[[c.get((min(a,b),max(a,b)),0)for b in range(n)]for a in range(n)];L=[]
        def rec(q):
            i=len(q)
            if i==n:L.append(tuple(q));return
            for v in range(n):
                if v not in q and all(adj[v][q[j]]==adj[i][j]for j in range(i)):q.append(v);rec(q);q.pop()
        rec([]);_a[k]=L
    return _a[k]
def place(f,c):
    """give the case's vertices real numbers when f fixed bowlers; None if they don't fit"""
    prof,nf,np,E=c
    if nf>f or 2*np>25-f:return None
    m=lambda v:v if v<nf else f+v-nf
    return[tuple(sorted((m(a),m(b))))for a,b in E]
if __name__=='__main__':
    g=graphs();print(len(g),'graphs',Counter(g.values()));c=cases();print(len(c),'with involution');print(Counter(x[1]for x in c))
