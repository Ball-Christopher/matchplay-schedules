"""Symmetry groups acting on the pairs (and on time by reversal) for six.c: work/g/M_name"""
import os,itertools
os.makedirs("work/g",exist_ok=True)
def close(gens,M):
    e=(0,tuple(range(M)));S=[e];seen={e}
    for a in S:
        for g in gens:
            c=(a[0]^g[0],tuple(g[1][x] for x in a[1]))
            if c not in seen:seen.add(c);S.append(c)
    return S
def cyc(M,L):
    p=list(range(M))
    for c in L:
        for a,b in zip(c,c[1:]+c[:1]):p[a]=b
    return tuple(p)
def w(M,name,gens):
    S=close(gens,M)
    if 4*M%len(S)==0:open(f"work/g/{M}_{name}","w").write("\n".join(" ".join(map(str,(r,*p))) for r,p in S)+"\n")
def blocks(M,h):return cyc(M,[list(range(i,i+h)) for i in range(0,M-h+1,h)])
for M in(4,6,7,8,9,10):
    I=tuple(range(M))
    for h in range(2,M+1):
        for f in range(M//h,0,-1):               # f cycles of length h, the rest fixed
            c=cyc(M,[list(range(i*h,i*h+h)) for i in range(f)]);w(M,f"c{h}x{f}",[(0,c)]);w(M,f"r{h}x{f}",[(1,c)])
            w(M,f"c{h}x{f}R",[(0,c),(1,I)])
    w(M,"R",[(1,I)])
for M,L in((8,[(0,1),(2,3),(4,5),(6,7)]),):
    a=cyc(8,[[0,1],[2,3],[4,5],[6,7]]);b=cyc(8,[[0,2],[1,3],[4,6],[5,7]]);c=cyc(8,[[0,4],[1,5],[2,6],[3,7]])
    w(8,"v4",[(0,a),(0,b)]);w(8,"v4r",[(0,a),(1,b)]);w(8,"e8",[(0,a),(0,b),(0,c)]);w(8,"e8r",[(0,a),(0,b),(1,c)])
a=blocks(10,5);b=cyc(10,[[0,5],[1,9],[2,8],[3,7],[4,6]]);w(10,"d5",[(0,a),(0,b)]);w(10,"d5r",[(0,a),(1,b)])
b=cyc(10,[[0,5],[1,6],[2,7],[3,8],[4,9]]);w(10,"z10r",[(0,a),(1,b)]);b=cyc(10,[[1,4],[2,3],[6,9],[7,8]]);w(10,"d5fr",[(0,a),(1,b)])
def P(M,s):return cyc(M,s)
a4=P(8,[[0,1,2,3],[4,5,6,7]])
# order 8 on 8 pairs, reversal in the outer half
w(8,"q8r",[(0,a4),(1,P(8,[[0,4,2,6],[1,7,3,5]]))]);w(8,"d8r",[(0,a4),(1,P(8,[[0,4],[1,7],[2,6],[3,5]]))]);w(8,"z4z2r",[(0,a4),(1,P(8,[[0,4],[1,5],[2,6],[3,7]]))])
# order 20 on 10 pairs (x->2x+b on two fives), order 16 on 8 pairs
f=P(10,[[0,5],[1,7,4,8],[2,9,3,6]]);w(10,"f20",[(0,blocks(10,5)),(0,f)]);w(10,"f20r",[(0,blocks(10,5)),(1,f)])

def norm(M,name,grp,gens):
    if len(gens)>60:return
    G=set(tuple(map(int,l.split())) for l in open(f"work/g/{M}_{grp}"));S=close(gens,M);T={(r,*p) for r,p in S}
    for r,p in S:
        inv=[0]*M
        for i,x in enumerate(p):inv[x]=i
        for g in G:assert (g[0],*(p[g[1:][inv[i]]] for i in range(M))) in G
    open(f"work/g/{name}","w").write("\n".join(" ".join(map(str,(*p,r))) if 0 else " ".join(map(str,(r,*p))) for r,p in S)+"\n");print(name,len(S))
I=tuple(range(10));R1=(1,I)
norm(10,"N10_c5x2","c5x2",[R1,(0,cyc(10,[[0,1,2,3,4]])),(0,cyc(10,[[5,6,7,8,9]])),(0,cyc(10,[[1,2,4,3],[6,7,9,8]])),(0,cyc(10,[[i,i+5] for i in range(5)]))])
norm(10,"N10_c5x2R","c5x2R",[R1,(0,cyc(10,[[0,1,2,3,4]])),(0,cyc(10,[[5,6,7,8,9]])),(0,cyc(10,[[1,2,4,3],[6,7,9,8]])),(0,cyc(10,[[i,i+5] for i in range(5)]))])
I8=tuple(range(8));R8=(1,I8)
n2=[R8]+[(0,cyc(8,[[i*2,i*2+1]])) for i in range(4)]+[(0,cyc(8,[[0,2],[1,3]])),(0,cyc(8,[[0,2,4,6],[1,3,5,7]]))]
norm(8,"N8_c2x4","c2x4",n2);norm(8,"N8_r2x4","r2x4",n2)
R9=(1,tuple(range(9)))
norm(9,"N9_c3x3","c3x3",[R9]+[(0,cyc(9,[[i*3,i*3+1,i*3+2]])) for i in range(3)]+[(0,cyc(9,[[0,3],[1,4],[2,5]])),(0,cyc(9,[[0,3,6],[1,4,7],[2,5,8]])),(0,cyc(9,[[1,2],[4,5],[7,8]]))])
def wreath(M,h,f,neg=True):
    g=[(1,tuple(range(M)))]+[(0,cyc(M,[list(range(i*h,i*h+h))])) for i in range(f)]
    if f>1:g+=[(0,cyc(M,[[i,i+h] for i in range(h)])),(0,cyc(M,[list(range(i,h*f,h)) for i in range(h)]))]
    if h>2:g+=[(0,cyc(M,[[i*h+j,i*h+h-j] for i in range(f) for j in range(1,(h+1)//2)]))]
    r=list(range(h*f,M))
    if len(r)>1:g+=[(0,cyc(M,[r])),(0,cyc(M,[r[:2]]))]
    return g
for M,L in((8,("c2x3","r2x3","r2x2","r2x1","c4x2","r4x2")),(10,("c2x5","r2x5","c2x4","r2x4","r2x3","c4x2","r4x2","c5x2")),(6,("c2x3","r2x3","c2x2","r2x2","r2x1","c3x2"))):
    for q in L:norm(M,f"N{M}_{q}" if q!="c5x2" else "N10_c5x2b",q,wreath(M,int(q[1]),int(q[3])))

for M,L in((8,("R",)),(10,("c2x3","r2x1","r2x2","r2x4","c5x1","R"))):
    for q in L:norm(M,f"N{M}_{q}",q,wreath(M,2,1) + ([(0,cyc(8,[list(range(8))]))] if q=="R" and M==8 else [(0,cyc(10,[list(range(10))]))] if q=="R" else []) if q=="R" else wreath(M,int(q[1]),int(q[3])))
