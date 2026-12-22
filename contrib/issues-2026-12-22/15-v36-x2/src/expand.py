"""Line of round -> 35 weeks (groups of bowlers 1-36 in lane order), 11+11+11+2."""
A=[[((a//3+b//3)%3)*3+(a+b)%3 for b in range(9)] for a in range(9)]
def trans(t,c): # offsets t, lane index+c
    w=[None]*9
    for x in range(9): w[A[x][c]]=[9*i+A[x][t[i]]+1 for i in range(4)]
    return w
def expand(line):
    s=line.split('|'); off=int(s[0]); v2=[0]+list(map(int,s[1].split())); c3,c4=map(int,s[2].split()); W=[]
    for r in s[3:6]:
        a=list(map(int,r.split())); base=[a[5*i:5*i+5] for i in range(9)]; T=[a[45+5*z:50+5*z] for z in range(2)]
        for t in range(9):
            w=[None]*9
            for *g,l in base: w[A[l][t]]=[9*(p//9)+A[p%9][t]+1 for p in g]
            W.append(w)
        for T_ in T: W.append(trans(T_[:4],T_[4]))
    W.append(trans([0]*4,c3)); W.append(trans(v2,c4))
    return off,W
def check(W,B,lam):
    from itertools import combinations; from collections import Counter
    m=Counter(tuple(sorted(c)) for w in W for g in w for c in combinations(g,2)); assert len(m)==630 and set(m.values())=={lam},Counter(m.values())
    a=0;exc=0
    for b in B:
        c=Counter(frozenset(e) for w in W[a:a+b] for g in w for e in combinations(g,2)); assert max(c.values())==1
        for p in range(1,37):
            q=Counter(l for w in W[a:a+b] for l,g in enumerate(w) if p in g); exc+=sum(max(0,q[l]-(-(-b//9)))+max(0,b//9-q[l]) for l in range(9))
        a+=b
    la=[[sum(p in w[l] for w in W) for l in range(9)] for p in range(1,37)]
    assert all(sorted(p for g in w for p in g)==list(range(1,37)) for w in W)
    rep=sum(x-1 for x in Counter(frozenset(g) for w in W for g in w).values())
    return dict(lane_values=sorted({x for r in la for x in r}),off=exc,rep=rep)
if __name__=='__main__':
    import sys
    for l in open(sys.argv[1]):
        o,W=expand(l); print(o,check(W,[11,11,11,2],3))
