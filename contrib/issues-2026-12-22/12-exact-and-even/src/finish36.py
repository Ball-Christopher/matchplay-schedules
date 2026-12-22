"""order36 lines -> best season -> least walk -> positions -> ../v36_oil.json/.toml. usage: finish36.py ORDERED.txt"""
import sys,os,random,subprocess,json
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'../../15-v36-x2/src')); import finish
from collections import Counter
L=sorted((list(map(float,l.split()[:6])),list(map(int,l.split()[6:]))) for l in open(sys.argv[1])); out=[]; best=None
for h,v in L:
    if (h[1],h[2])!=(0,0) or h[4]>L[0][0][4]+1: continue
    W=[v[36*i:36*i+36] for i in range(35)]
    if max(Counter(frozenset(w[i:i+4]) for w in W for i in range(0,36,4)).values())>1: print('repeat, skipped');continue
    at=[{p:i//4 for i,p in enumerate(w)} for w in W]; M=[[0]*9 for _ in range(9)]
    for a,b in zip(at,at[1:]):
        for p in a: M[a[p]][b[p]]+=1
    c=lambda q:sum(M[i][j]*abs(q[i]-q[j]) for i in range(9) for j in range(9)); random.seed(1)
    for _ in range(200):
        q=random.sample(range(9),9); s=c(q); go=True
        while go:
            go=False
            for i in range(9):
                for j in range(i):
                    q[i],q[j]=q[j],q[i]; u=c(q)
                    if u<s: s=u; go=True
                    else: q[i],q[j]=q[j],q[i]
        if best is None or (h[4],s)<best[:2]: best=(h[4],s,q[:],W)
print('spread sum',best[0],'walk',best[1]/(36*34))
W=[]
for w in best[3]:
    r=[None]*9
    for l in range(9): r[best[2][l]]=w[4*l:4*l+4]
    W.append([p for g in r for p in g])
for t in range(0,35,4):
    r=finish.colour([w[i:i+4] for w in W[t:t+4] for i in range(0,36,4)]); out+=[[p for g in r[i:i+9] for p in g] for i in range(0,len(r),9)]
os.chdir(H)
finish.write(out,'v36_oil',[11,11,11,2],1,"Bowlers are four layers of Z3xZ3 and the lane pairs move with the nine translations. Each 11-week pattern is three week-orbits, each kept by three translations, plus two transversal weeks; two more transversal weeks finish the round. Every bowler plays every lane pair once or twice in each long pattern and never twice in the last (contrib/issues-2026-12-22/12-exact-and-even).")
