"""Two rounds from a pool of round lines: round 2 is a symmetric image (x -> m x + b_i, layers permuted, lanes moved by m and a
shift), short weeks first, so that the four short weeks form one clash-free run with no lane pair twice, no foursome comes back,
and no bowler's short lane pair is the same in both rounds. usage: join2.py POOL1 POOL2 SEED COUNT PREFIX"""
import sys,random
from itertools import combinations
from expand import expand,check,A
S=[[((a//3-b//3)%3)*3+(a-b)%3 for b in range(9)] for a in range(9)]
GL=[]
for p in range(1,9):
    for q in range(1,9):
        m=[0]*9
        for x in range(9):
            z=0
            for _ in range(x//3): z=A[z][p]
            for _ in range(x%3): z=A[z][q]
            m[x]=z
        if len(set(m))==9: GL.append(m)
def main():
    good,good2=([p for p in map(expand,open(f)) if check(p[1],[11,11,11,2],3)['rep']==0] for f in sys.argv[1:3]); random.seed(int(sys.argv[3])); want=int(sys.argv[4]); done=0; tried=0; st=[0]*4
    print('rounds without repeats',len(good),len(good2))
    short=lambda W:[next(l for l in range(9) if sum(p in w[l] for w in W)==3) for p in range(1,37)]
    while done<want:
        tried+=1; o1,W1=random.choice(good); o2,W2=random.choice(good2)
        m=random.choice(GL); b=[random.randrange(9) for _ in range(4)]; s=random.sample(range(4),4); c=random.randrange(9)
        f=lambda p:9*s[(p-1)//9]+A[m[(p-1)%9]][b[(p-1)//9]]+1
        def im(w):
            r=[None]*9
            for l,g in enumerate(w): r[A[m[l]][c]]=[f(p) for p in g]
            return r
        sh=[im(w) for w in W2[33:]]; e1={frozenset(x) for w in W1[33:] for g in w for x in combinations(g,2)}
        if any(frozenset(x) in e1 for w in sh for g in w for x in combinations(g,2)): continue
        st[0]+=1; F=W1[33:]+sh; pos=[{p:l for l,g in enumerate(w) for p in g} for w in F]
        if any(len({q[p] for q in pos})<4 for p in range(1,37)): continue
        st[1]+=1; R2=[im(w) for w in W2]; 
        if any(x==y for x,y in zip(short(W1),short(R2))): continue
        st[2]+=1; G1={frozenset(g) for w in W1 for g in w}
        if any(frozenset(g) in G1 for w in R2 for g in w): continue
        W=W1+R2[33:]+R2[:33]; r=check(W,[11,11,11,4,11,11,11],6); assert r['lane_values']==[7,8] and r['rep']==0
        print(done,tried,st,o1,o2,r,flush=True)
        with open(f'{sys.argv[5]}{done}.txt','w') as h:
            for w in W: print(*[p for g in w for p in g],file=h)
        done+=1
main()
