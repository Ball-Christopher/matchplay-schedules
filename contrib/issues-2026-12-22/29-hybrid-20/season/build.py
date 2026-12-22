"""Two-meeting season for 20 bowlers from two copies of a one-meeting round with exact lanes. The second copy gets new names and lane pairs so that
no bowler doubles up on the same lane pair in both rounds (then 16 weeks are exact too) and no group is repeated. Week order: exact path search
in both rounds and over the join, fewest same-lane moves first, then least walking. usage: build.py round.json out.json tries seed"""
import sys,json,os,random
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../../../../tools');from positions import assign
src,dst,tries=sys.argv[1],sys.argv[2],int(sys.argv[3]);rnd=random.Random(int(sys.argv[4]));d=json.load(open(src));n=d['lane_pairs'];W=d['weeks'];BIG=10**6
gr=lambda e:[] if not e else e['wrapped'] if isinstance(e,dict) else [e]
def lanes(W): return [{p:L for L,e in enumerate(w) for g in gr(e) for p in g} for w in W]
def twice(l): return {p:{L for L in range(n) if sum(x[p]==L for x in l)==2} for p in range(1,21)}
def cost(a,b): return sum(BIG*(a[p]==b[p])+abs(a[p]-b[p]) for p in a)
def paths(l,fwd):
    """best cost of a path through all 8 weeks ending (fwd) or starting (not fwd) at each week"""
    C=[[cost(a,b) for b in l] for a in l];D={(1<<i,i):(0,(i,)) for i in range(8)}
    for m in range(1,256):
        for i in range(8):
            if (m,i) in D:
                v,o=D[m,i]
                for j in range(8):
                    if not m>>j&1:
                        k=(m|1<<j,j);t=(v+C[i][j],o+(j,))
                        if k not in D or t<D[k]: D[k]=t
    return [(D[255,i][0],D[255,i][1] if fwd else D[255,i][1][::-1]) for i in range(8)]
A=lanes(W);ta=twice(A);GA={frozenset(g) for w in W for e in w for g in gr(e)};pa=paths(A,True);best=None;ok=0
def matching(adj):
    m={}
    def aug(p,s):
        for q in adj[p]:
            if q in s: continue
            s.add(q)
            if q not in m or aug(m[q],s): m[q]=p;return True
        return False
    return m if all(aug(p,set()) for p in rnd.sample(list(adj),20)) else None   # slot in the round -> bowler
for t in range(tries):
    s=list(range(n));rnd.shuffle(s);adj={p:rnd.sample([q for q in range(1,21) if not {s[L] for L in ta[q]}&ta[p]],k=sum(not {s[L] for L in ta[q]}&ta[p] for q in range(1,21))) for p in range(1,21)}
    m=matching(adj)
    if m is None: continue
    B=[]
    for w in W:
        r=[None]*n
        for L,e in enumerate(w):
            if e: x=[[m[p] for p in g] for g in gr(e)];r[s[L]]=x[0] if len(x)==1 else {'wrapped':x}
        B.append(r)
    if any(frozenset(g) in GA for w in B for e in w for g in gr(e)): continue
    ok+=1;b=lanes(B);pb=paths(b,False);v=min((pa[i][0]+cost(A[i],b[j])+pb[j][0],i,j) for i in range(8) for j in range(8))
    if best is None or v[0]<best[0]: best=(v[0],json.loads(json.dumps([W[i] for i in pa[v[1]][1]]+[B[j] for j in pb[v[2]][1]])))
v,S=best
for k in (2,3,4):
    it=[g for w in S for e in w for g in gr(e) if len(g)==k];q=assign([[list(g) for e in w for g in gr(e) if len(g)==k] for w in S],k)
    for g,h in zip(it,[x for y in q for x in y]): assert sorted(g)==sorted(h);g[:]=h
rel='contrib/issues-2026-12-22/29-hybrid-20/'+os.path.basename(src)
json.dump({'players':20,'lane_pairs':n,'lambda':2,'blocks':[8,8],'rounds':[rel,rel],'method':'Two copies of the one-meeting round (`rounds`), the second with new names and lane pairs so that lanes are exact over the season and within each round and no group is repeated. Week order by exact path search over both rounds and the join (season/build.py). Positions by equitable edge-colouring (tools/positions.py).','weeks':S},open(dst,'w'))
print('usable joins',ok,'of',tries,'| same-lane moves',v//BIG,'walk',v%BIG)
