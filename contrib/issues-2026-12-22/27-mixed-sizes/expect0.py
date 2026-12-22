"""Rough expected number of one-meeting rounds with no symmetry, up to relabelling, if weeks were independent random fillings.
Edge disjointness by multinomials, corrected for the degree of every bowler. Order of magnitude only."""
import math
lf=lambda n:math.lgamma(n+1)
def est(v,weeks): # weeks: list of dict size->count
    E=v*(v-1)//2; ln=0; tot=0
    ln+=lf(E)
    R=len(weeks); degs=[]
    for w in weeks:
        e=sum(c*k*(k-1)//2 for k,c in w.items()); tot+=e
        ln+=lf(v)-sum(c*lf(k)+lf(c) for k,c in w.items())          # fillings
        ln-=lf(e); ln-=lf(E)-lf(e)-lf(E-e)                          # colour class / graphs with e edges
        lam=e/E                                                      # degrees: log prob of random e-edge graph having this degree list
        lam=2*e/(v*(v-1)); D=[k-1 for k,c in w.items() for _ in range(c*k)]
        q=sum(lf(v-1)-lf(d)-lf(v-1-d)+d*math.log(lam)+(v-1-d)*math.log(1-lam) for d in D)
        q+=0.5*math.log(2*math.pi*v*(v-1)*lam*(1-lam))/1             # conditioning on the degree sum (rough)
        ln-=q; degs.append((lam,D))
    # random edge colouring: probability of all the degree lists; bowlers' degree vectors use typical assignment
    # sum over bowlers of log multinomial, using the degrees the weeks give on average
    S=0
    for lam,D in degs:
        S+=sum(-lf(d)+d*math.log(lam) for d in D)
    S+=v*lf(v-1)
    # correction for degree sums fixed: (R-1)-dim gaussian
    cov=1
    S+=0.5*(R-1)*math.log(2*math.pi*v*(v-1))+0.5*sum(math.log(l) for l,_ in degs)
    ln+=S
    assert tot==E,(tot,E)
    ln-=lf(v)
    from collections import Counter
    for c in Counter(str(sorted(w.items())) for w in weeks).values(): ln-=lf(c)
    return ln/math.log(10)
if __name__=='__main__':
    print('16 in 5 fours (1 exists)',est(16,[{4:4}]*5))
    print('28 in 9 fours (exist)',est(28,[{4:7}]*9))
    print('15 trios 7 (7 exist)',est(15,[{3:5}]*7)); print('21 trios 10',est(21,[{3:7}]*10))
    print('18 NKTS',est(18,[{2:9}]+[{3:6}]*8))
    print('24 2/0/7 mixed? uniform',est(24,[{2:12}]*2+[{4:6}]*7))
    print('26 3,3,1^7',est(26,[{2:3,4:5}]*2+[{2:1,4:6}]*7)); print('26 5,1^8',est(26,[{2:5,4:4}]+[{2:1,4:6}]*8))
