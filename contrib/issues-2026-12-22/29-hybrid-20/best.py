"""Every exact lane laying of a grouping on N lane pairs with exactly w wraps, and of those the one with fewest same-lane moves over all week orders
(exact path search), then balanced positions. usage: best.py line N w out.json "method" < groupings"""
import sys,json,os,itertools
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../../../tools');from positions import assign
ln,N,wr=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);l=sys.stdin.read().split('\n')[ln-1][:167].split('|');R=8
W=[[tuple(p for p in range(20) if r[p]==c) for c in sorted(set(r))] for r in l]
pairs=[(w,a,b) for w in range(8) for a,b in itertools.combinations(range(len(W[w])),2) if len(W[w][a])==len(W[w][b])==2]
sols=[]
for ch in itertools.combinations(pairs,wr):
    if len({(w,x) for w,a,b in ch for x in (a,b)})<2*wr: continue
    X=[[(g,) for g in w] for w in W]
    for w,a,b in ch: X[w].append((W[w][a],W[w][b]))
    for w,a,b in ch:
        for q in (a,b): X[w].remove((W[w][q],))
    if max(map(len,X))>N: continue
    G=[(w,e) for w in range(8) for e in X[w]];mk=[sum(1<<p for g in e for p in g) for _,e in G];byw=[[i for i,(w,_) in enumerate(G) if w==t] for t in range(8)];S=[]
    def rec(w,o,t,s):
        if bin((1<<20)-1&~o).count('1')>4*(8-w): return
        if w==8: S.append(s);return
        for i in byw[w]:
            if not mk[i]&t: rec(w+1,o|mk[i],t|o&mk[i],s|1<<i)
        if len(byw[w])<N: rec(w+1,o,t,s)
    rec(0,0,0,0)
    def cov(un,L,c):
        if not un:
            if len(c)==N or len(c)<N and False: sols.append((G,list(c)))
            return
        if len(c)==N or not L: return
        b=min((i for i in range(len(G)) if un>>i&1),key=lambda i:sum(x>>i&1 for x in L))
        for x in L:
            if x>>b&1: cov(un&~x,[y for y in L if not x&y],c+[x])
    cov((1<<len(G))-1,S,[])
print('exact layings',len(sols));bst=None
for G,c in sols:
    lane={}
    for L,x in enumerate(c):
        for i,(w,e) in enumerate(G):
            if x>>i&1:
                for g in e:
                    for p in g: lane[w,p]=L
    C=[[sum(lane[a,p]==lane[b,p] for p in range(20)) for b in range(8)] for a in range(8)]
    D={(1<<i,i):(0,(i,)) for i in range(8)}
    for m in range(1,256):
        for i in range(8):
            if (m,i) in D:
                v,o=D[m,i]
                for j in range(8):
                    if not m>>j&1:
                        k=(m|1<<j,j);n=(v+C[i][j],o+(j,))
                        if k not in D or n[0]<D[k][0]: D[k]=n
    v,o=min(D[255,i] for i in range(8))
    if bst is None or v<bst[0]: bst=(v,o,G,c)
v,o,G,c=bst;out=[]
for w in o:
    row=[]
    for x in c:
        e=[list(map(list,e)) for i,(t,e) in enumerate(G) if t==w and x>>i&1];row.append([] if not e else e[0])
    out.append(row)
for k in (2,3,4):
    it=[g for r in out for e in r for g in e if len(g)==k];q=assign([[[p+1 for p in g] for e in r for g in e if len(g)==k] for r in out],k)
    for g,h in zip(it,[x for y in q for x in y]): assert sorted(p+1 for p in g)==sorted(h);g[:]=h
wk=[[None if not e else e[0] if len(e)==1 else {'wrapped':e} for e in r] for r in out]
json.dump({'players':20,'lane_pairs':N,'mix_2_3_4':[1,3,4],'wrapped':wr,'method':sys.argv[5],'weeks':wk},open(sys.argv[4],'w'));print('fewest same-lane moves',v,'week order',o)
