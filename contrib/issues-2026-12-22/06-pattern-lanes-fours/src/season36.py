"""Pick lane shifts for each triple of match36 so season lanes are exact.
Transversal week m (8 of them, m != 0 in GF(9)): group z = {(i, z + m*a_i)} on lane z + lam(m).
Bowler (i,y) then has offset lam(m) - m*a_i, distinct over m <=> each lane at most once; d_i = the one missed.
usage: season36.py trips.txt out.jsonl"""
import sys, json, itertools
from collections import Counter
add=[[ (x%3+y%3)%3+3*((x//3+y//3)%3) for y in range(9)] for x in range(9)]
neg=[(-x%3)%3+3*((-(x//3))%3) for x in range(9)]
sub=lambda x,y: add[x][neg[y]]
def mul(a,b):  # GF(9)=Z3[i], i^2=-1
    p,q,r,s=a%3,a//3,b%3,b//3; return (p*r-q*s)%3+3*((p*s+q*r)%3)
D={}
def lamsets(a):
    res={}
    lam=[0]*9
    def rec(m,used):
        if m==9:
            t=tuple(next(o for o in range(9) if not used[i]>>o&1) for i in range(4)); res.setdefault(t,tuple(lam[1:])); return
        for l in range(9):
            o=[sub(l,mul(m,a[i])) for i in range(4)]
            if all(not used[i]>>o[i]&1 for i in range(4)):
                lam[m]=l; rec(m+1,[used[i]|1<<o[i] for i in range(4)])
    rec(1,[0]*4); return res
for a in itertools.combinations(range(1,9),3):
    for t,l in lamsets((0,)+a).items(): D.setdefault(t,[]).append(((0,)+a,l))
if __name__=="__main__":
    # permuting layers of a: any ordered a allowed
    DD={}
    for t,v in D.items():
        for p in itertools.permutations(range(4)):
            tt=tuple(t[p[i]] for i in range(4)); DD.setdefault(tt,(tuple(v[0][0][p[i]] for i in range(4)),v[0][1]))
    print("attainable missing-offset tuples",len(DD))
    n=ok=0; best=Counter()
    with open(sys.argv[2],"w") as f:
        for line in open(sys.argv[1]):
            r=list(map(int,line.split())); tot=r[0]; P=[r[1+36*p:37+36*p] for p in range(3)]; n+=1
            V=[[Counter(sub(P[p][9*i+x],x) for x in range(9)) for i in range(4)] for p in range(3)]
            got=False
            for t2 in range(9):
                for t3 in range(9):
                    ch=[]
                    for i in range(4):
                        T=[V[0][i][o]+V[1][i][sub(o,t2)]+V[2][i][sub(o,t3)] for o in range(9)]
                        s=[d for d in range(9) if sorted(T[o]+(o!=d) for o in range(9))==[3]+[4]*8]
                        ch.append(s)
                    if all(ch):
                        for t in itertools.product(*ch):
                            if t in DD:
                                a,l=DD[t]; f.write(json.dumps({"oct":tot,"base":P,"shift":[0,t2,t3],"a":a,"lam":l,"miss":t})+"\n"); got=True
            ok+=got; best[tot]+=got
    print("triples",n,"season exact",ok,dict(best))
