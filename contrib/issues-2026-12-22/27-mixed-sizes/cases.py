"""Counting for a symmetry of order two of a 26-bowler 1/0/8 season (weeks go to weeks). Prints what survives; the README has the reasons.
f fixed bowlers, m = (26-f)/2 swapped couples, F fixed weeks. Fixed foursomes hold 4, 2 or 0 fixed bowlers (q4, q2, q0); s = doubles that swap."""
import itertools
def q4max(f):  # foursomes of fixed bowlers only: couples used once, no doubles couple, so at most (f-2)//3 for each bowler
    if f<8: return 0                        # needs four different doubles couples
    if f==8:                                # one bowler from each of four doubles couples: words of four bits sharing at most one place
        W=list(range(16)); far=lambda a,b:bin(a^b).count('1')>=3
        return max(k for k in range(1,5) if any(all(far(a,b) for a,b in itertools.combinations(c,2)) for c in itertools.combinations(W,k)))
    return f*((f-2)//3)//4
print('fixed bowlers'); alive=[]
for f in range(0,26,2):
    m=(26-f)//2; need=f*(f-2)//2; ok=[]
    for q4 in range(q4max(f)+1):
        q2=need-6*q4
        if q2<0 or q2>m: continue
        # fixed-moving couples outside the q2 groups come three at a time with three moving couples each
        if f*(26-f)-4*q2>(26-f)*(25-f)//2-m: continue
        ok.append((q4,q2))
    print(' ',f,ok or 'impossible'); alive+= [f] if ok else []
# f=2: the fixed couple's week is the only fixed week. f=4: exactly three fixed weeks (README).
prof=[(5,)+(1,)*8,(3,3)+(1,)*7]
def fixedweek(cols,d):   # ways (s,q) for a fixed week with `cols` swapped couples to place and d doubles: s fixed doubles, q fixed foursomes
    return {(s,q) for s in range(d%2,d+1,2) for q in range(cols//2+1) if (cols-d-2*q)>=0 and (cols-d-2*q)%4==0}   # (d-s)/2 moved pairs use d-s columns
def cases(F,special,total):   # special: per fixed week (columns left, doubles already placed)
    out=[]
    for p in prof:
        for fixed in set(itertools.permutations(p,F)):
            rest=list(p); [rest.remove(x) for x in fixed]
            if any(rest.count(x)%2 for x in set(rest)): continue
            opts=[fixedweek(c,d-a) if d>=a else set() for (c,a),d in zip(special,fixed)]
            S={(0,0)}
            for o in opts: S={(a+x,b+y) for a,b in S for x,y in o}
            S=[x for x in S if x[0]+2*x[1]==total]
            if S: out.append((fixed,'moving '+str(sorted(rest,reverse=True)),sorted(S)))
    return sorted(set((tuple(sorted(a,reverse=True)) if len(set(special))==1 else a,b,tuple(c)) for a,b,c in out),reverse=True)
for name,F,sp,tot in [('f=4',3,[(11,2),(9,0),(9,0)],7),('f=2',1,[(12,1)],12)]+[(f'f=0 F={F}',F,[(13,0)]*F,13) for F in (1,3,5,7,9)]:
    print(name); [print('   doubles in fixed weeks',a,b,'(fixed doubles, fixed foursomes)',c) for a,b,c in cases(F,sp,tot)]
