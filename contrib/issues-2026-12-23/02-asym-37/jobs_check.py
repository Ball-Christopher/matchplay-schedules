"""Second count of the jobs, sharing only the seating reader with jobs.py: every week's possible shapes are listed blindly, added up as
polynomials (paths, stars, 4-paths, cycles, paws, diamonds, own matches), and only the totals of a whole season are tested.
usage: jobs_check.py f F seatfile"""
import sys,itertools
from collections import Counter
from jobs import parse
f,F=int(sys.argv[1]),int(sys.argv[2]);s=(37-f)//2;O=(13-F)//2
PAT={(12,5,10):['SD'],(12,6,9):['PD'],(13,1,12):['SSS'],(13,2,11):['SSP'],(13,3,10):['S4D','SPP'],(13,4,9):['SCD','4PD','PPP','SDDD'],(13,5,8):['CPD','PDDD'],(15,2,11):['SD'],(15,3,10):['PD']}
GOAL={0:set(),1:set(),2:set()}
for(a,b,c),l in PAT.items():
    for p in l:GOAL[{13:0,12:1,15:2}[a]].add((b,)+tuple(p.count(k)for k in'S4CPD'))
MAX=[max(g[i]for v in GOAL.values()for g in v)for i in range(6)]
add=lambda u,v:tuple(x+y for x,y in zip(u,v))
small=lambda t:all(x<=m for x,m in zip(t,MAX))and t[6]<=s
def conv(A,B):
    C=Counter()
    for x,p in A.items():
        for y,q in B.items():
            t=add(x,y)
            if small(t):C[t]+=p*q
    return C
def u(**k):return tuple(k.get(n,0)for n in('h','S','q','C','P','D','own'))
KEPT4=[u(own=2),u(D=1,own=1),u(C=1),u(C=1,own=2),u(q=1,own=1)]          # both own; one own missing; two kinds of cycle; path on four
TWIN4=[u(),u(S=2),u(P=2),u(D=2),u(q=2),u(C=2)]
def multi(types,n):                                                       # multisets of n components
    C=Counter()
    for c in itertools.combinations_with_replacement(range(len(types)),n):
        t=u()
        for i in c:t=add(t,types[i])
        if small(t):C[t]+=1
    return C
memo={}
def week(p,t,m):                                                          # what is left of a fixed week: pairs, trios, fours of movers only
    if(p,t,m)in memo:return memo[p,t,m]
    R=Counter()
    if t%2==0:
        for a in range(p+1):
            if(p-a)%2:continue
            for z in range(m+1):
                if(m-z)%2:continue
                R.update(conv(conv(Counter({u(own=a):1}),multi([u(),u(h=2)],t//2)),conv(multi(KEPT4,z),multi(TWIN4,(m-z)//2))))
    memo[p,t,m]=R;return R
# swapped weeks: each fixed bowler's four has one of four shapes, the trio two, the 8-f fours of movers six
W=Counter()
for sh in itertools.product([u(),u(S=2),u(P=2),u(D=2)],repeat=f):
    if sum(x!=u()for x in sh)>2:continue
    t=u()
    for x in sh:t=add(t,x)
    if small(t):W[t]+=1
W=conv(conv(W,multi([u(),u(h=2)],1)),multi(TWIN4,8-f))
M=[Counter({u():1})]+[Counter()for _ in range(O)]                         # multisets of O swapped weeks
for t,c in W.items():
    for _ in range(c):
        N=[Counter(x)for x in M]
        for n in range(1,O+1):
            for k in range(1,n+1):
                tk=tuple(x*k for x in t)
                for y,q in M[n-k].items():
                    z=add(y,tk)
                    if small(z):N[n][z]+=q
        M=N
tot=alive=0;done={}                                                     # seatings with the same totals week by week give the same count
for l in open(sys.argv[3]):
    wk=parse(l.strip());odd=max(w[0]for w in wk);W5=[]
    for sh,cs in wk:
        P,T,Q=[(1,1,8),(0,3,7),(3,1,7)][sh];b=u()
        for t,v,g in cs:
            if t=='P':P-=1
            elif t in'TC':T-=1
            else:Q-=1
            if t=='T'and g>=0:b=add(b,u(h=1))
            if t=='C':b=add(b,u(h=1)if g else u(own=1))
            if t=='R':b=add(b,[u(own=1),u(own=1,D=1),u(D=1),u(own=1,P=1),u(own=1,P=1),u(S=1),u(S=1),u(C=1)][g])
            if t=='Q':
                e=bin(g).count('1');d=[bin(g&k).count('1')for k in(0b001011,0b010101,0b100110,0b111000)]
                b=add(b,{6:u(),5:u(D=1),4:u(P=1)if 1 in d else u(C=1),3:u(S=1)if 3 in d else u(q=1)}[e])
        W5.append((b,P,T,Q))
    key=(odd,tuple(sorted(W5)))
    if key not in done:
        n=0;A=Counter({u():1})
        for b,P,T,Q in key[1]:A=conv(conv(A,Counter({b:1})),week(P,T,Q))
        for x,p in A.items():
            for y,q in M[O].items():
                z=add(x,y)
                if z[6]==s and z[:6]in GOAL[odd]:n+=p*q
        done[key]=n
    n=done[key]
    tot+=n;alive+=n>0
print(f,F,'seatings with a job',alive,'jobs',tot)
