"""Which of the 14 scoring patterns survive for each (f, F)? usage: patterns.py f F seatfile"""
import sys
from collections import Counter
from jobs import *
f,F=int(sys.argv[1]),int(sys.argv[2]);h=Counter();n=0
for l in open(sys.argv[3]):
    wk,s,O,js=jobs(f,F,l.strip());P,ph,tr,part,cp,inn=used(wk);odd=max(w[0]for w in wk)
    for sel,mp,tk,where in js:
        p=Counter(part)
        for pk,pt,q,tt,z,sub,nt,hh in sel:
            for x in sub:p[x[0]]+=1
            if hh:p[hh]+=2
            ph2=0
        if tk:p[tk]+=2
        paths=ph+2*mp+2*sum(x[2]for x in sel)
        k=''.join(sorted(p.elements(),key='S4CPD'.index))
        c=[i for i,(a,b,cc,pp)in enumerate(PT)if (1 if a==12 else 2 if a==15 else 0)==odd and b==paths and Counter(pp)==p];assert len(c)==1;h[c[0]]+=1;n+=1
print(f,F,'shapes',n,{('pairs %d paths %d tri %d '%PT[k][:3])+PT[k][3]:v for k,v in sorted(h.items())})
