"""Rough expected number of 20-bowler groupings (up to renaming) if weeks were drawn at random. Week shapes with at most 7 groups, 50 groups in all.
Trivial group: count(labelled weeks) x P(190 couples once) x P(mix) / (20! 8!)."""
from math import lgamma,log,exp,pi,comb
import itertools
L=lambda n:lgamma(n+1)/log(10)
sh=[(0,0,5),(0,4,2),(1,2,3),(2,0,4),(3,2,2),(2,4,1),(4,0,3),(1,6,0)]
def wk(s): return L(20)-s[0]*L(2)-s[1]*L(3)-s[2]*L(4)-sum(L(x) for x in s)
tot=0
for c in itertools.combinations_with_replacement(range(8),8):
    S=[sh[i] for i in c]
    if [sum(x[j] for x in S) for j in range(3)]!=[10,20,20]: continue
    a=sum(wk(s) for s in S)+L(8)-sum(L(c.count(i)) for i in set(c))
    # couples: week w covers e_w distinct couples out of 190; treat weeks as random e_w-subsets
    e=[s[0]+3*s[1]+6*s[2] for s in S];lp=0;left=190
    for x in e: lp+=(L(left)-L(x)-L(left-x))-(L(190)-L(x)-L(190-x));left-=x
    # mix: given exact couples each bowler is on 0/5/3, 1/3/4 or 2/1/5; multinomial weights from per-week formats, then condition on totals (small correction ignored)
    pr={}
    def poly(S):
        d={(0,0,0):1.0}
        for s in S:
            n={}
            for k,v in d.items():
                for j,z in enumerate((2,3,4)):
                    q=s[j]*z/20
                    if q: t=list(k);t[j]+=1;t=tuple(t);n[t]=n.get(t,0)+v*q
            d=n
        return d
    d=poly(S);g=[d.get(x,0) for x in ((0,5,3),(1,3,4),(2,1,5))];
    if not g[1]: continue
    m=20*log(g[1]/sum(g))/log(10)
    v=a+lp+m-L(20)-L(8);tot+=10**v
    if v>-14: print(S,'log10 %.1f'%v)
print('total log10 %.1f'%(log(tot)/log(10)))
