"""Independent |Aut| and pairwise non-isomorphism for the 7-week classes: point-by-point backtracking on the
structure 'pair {p,q} is covered in week w', with the week permutation built along the way."""
import sys
def load(fn): return [[list(map(int,w)) for w in l.split()] for l in open(fn)]
def maps(P,Q):
    k=len(P); c=lambda X,p,q: next((i for i,w in enumerate(X) if w[p]==w[q]),-1)
    cp=[[c(P,p,q) if p!=q else -2 for q in range(24)] for p in range(24)]; cq=[[c(Q,p,q) if p!=q else -2 for q in range(24)] for p in range(24)]
    n=0; im=[]; 
    def rec(wm):
        nonlocal n
        p=len(im)
        if p==24: n+=1; return
        for y in range(24):
            if y in im: continue
            w=dict(wm); used=set(w.values()); ok=True
            for q in range(p):
                a,b=cp[p][q],cq[y][im[q]]
                if (a<0)!=(b<0): ok=False;break
                if a>=0:
                    if a in w:
                        if w[a]!=b: ok=False;break
                    elif b in used: ok=False;break
                    else: w[a]=b; used.add(b)
            if ok: im.append(y); rec(w); im.pop()
    rec({}); return n
X=load(sys.argv[1]); K=load(sys.argv[2])
for i,P in enumerate(X):
    print('class',i,'automorphisms',maps(P,P),'isomorphisms to other classes',[maps(P,Q) for j,Q in enumerate(X) if j!=i],'to known packing',maps(P,K[0]),flush=True)
