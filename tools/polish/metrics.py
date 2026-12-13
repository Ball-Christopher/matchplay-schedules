"""Metrics from docs/schedules.json style weeks."""
import json,sys
from itertools import combinations
from collections import Counter
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','docs','schedules.json')
def norm(s):
    W=[]
    for w in s['weeks']:
        if isinstance(w[0],int): k=s['k']; W.append([[w[i:i+k]] for i in range(0,len(w),k)])
        else: W.append(w)
    return W
def metrics(s):
    W=norm(s); v=s.get('vacant'); L=len(W[0]); nw=len(W)
    pos=[{x:l for l,c in enumerate(w) for g in c for x in (g['group'] if isinstance(g,dict) else g) if x!=v} for w in W]
    bow=sorted(set().union(*pos)); m={}
    m['stay']=sum(pos[t].get(x)==pos[t-1].get(x) and x in pos[t] for t in range(1,nw) for x in bow); m['bw']=len(bow)*(nw-1)
    B=s.get('blocks'); 
    if not B or len(B)<2 or max(B)==1 : B=None
    if B:
        exc=0;i=0;off=0
        for b in B:
            lo,hi=b//L,-(-b//L)
            for x in bow:
                c=Counter(p[x] for p in pos[i:i+b] if x in p); e=sum(max(0,c[l]-hi)+max(0,lo-c[l]) for l in range(L)); exc+=e; off+=e>0
            i+=b
        m['patt_exc']=exc; m['patt_off']=off; m['patt_tot']=len(B)*len(bow)
    g=Counter(tuple(sorted(x for x in (gg['group'] if isinstance(gg,dict) else gg) if x!=v)) for w in W for c in w for gg in c)
    m['rep3']=sum(c-1 for k,c in g.items() if len(k)>=3); m['rep2']=sum(c-1 for k,c in g.items() if len(k)==2)
    m['walk']=round(sum(abs(pos[t][x]-pos[t-1][x]) for t in range(1,nw) for x in bow if x in pos[t] and x in pos[t-1])/m['bw'],2)
    return m
if __name__=='__main__':
    for s in json.load(open(P)):
        m=metrics(s); print(s['id'],s['kind'],'b%d L%d W%d blocks %s'%(s['bowlers'],s['lanes'],len(s['weeks']),s.get('blocks')), ' '.join(f'{k}={v}' for k,v in m.items()))
