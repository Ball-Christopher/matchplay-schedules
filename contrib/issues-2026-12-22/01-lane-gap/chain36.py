"""Random rounds for 36: three translated blocks whose doubled/missed lanes cancel (a>b, b>c, c>a in every layer) + 8 transversal weeks.
usage: chain36.py seed count out.txt"""
import sys,random
from collections import defaultdict
from join36 import *
seed,cnt,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];rng=random.Random(seed)
E=load(['lib.txt']);f=open(out,'w');n=tries=0
F=[]                                  # f with f(s)-js injective in s for every layer
def rt(s,fn,used):
    if s==9: F.append(fn);return
    for v in range(9):
        o=[sub(v,mul(j,s)) for j in range(4)]
        if all(o[j] not in used[j] for j in range(4)): rt(s+1,fn+[v],[used[j]|{o[j]} for j in range(4)])
rt(1,[],[set()]*4)
while n<cnt:
    tries+=1;e1=rng.choice(E);w1=[None]*9
    d1,m1=e1[2],e1[3]
    c2=[]
    for e2 in rng.sample(E,60):
        c2+=[(e2,i,l) for i,l in images(e2,CY[1],m1)]
    rng.shuffle(c2);got=0
    for e2,i2,l2 in c2[:40]:
        for e3 in rng.sample(E,250):
            for i3,l3 in images(e3,CY[2],l2):
                if tuple(l3)==tuple(d1):
                    b1=realise(e1,(CY[0],list(range(9)),0,0));fn=rng.choice(F)
                    T=[[[9*j+add(sub(l,fn[s-1]),mul(j,s)) for j in range(4)] for l in range(9)] for s in range(1,9)]
                    W=[b1,realise(e2,i2),realise(e3,i3),T];mt=meets(W)
                    if mt[0] and not mt[1] and gap_ok(W)[1]==1:
                        f.write(' '.join(str(p) for b in W for w in b for g in w for p in g)+'\n');n+=1;got+=1
            if got>=3:break
        if got>=3 or n>=cnt:break
    if tries%20==0:print(tries,len(c2),n,flush=True);f.flush()
    if tries>3000:break
print('F',len(F),'tries',tries,'made',n)
