"""Greedy clash-free cuts for a list of files; k from name."""
import json,sys,itertools
from itertools import combinations
def pr(w,k=None):
    return {tuple(sorted(p)) for g in w for p in combinations(g,2)}
def cuts(W):
    out=[];seen=set();n=0
    for w in W:
        p=pr(w)
        if p&seen: out.append(n);seen=set();n=0
        seen|=p;n+=1
    return out+[n]
def load(f,k):
    d=json.load(open(f)); W=d['weeks'] if isinstance(d,dict) else d
    if isinstance(W[0],dict): W=[w.get('groups',w.get('lanes')) for w in W]
    if isinstance(W[0][0],int): W=[[w[i:i+k] for i in range(0,len(w),k)] for w in W]
    return W
if __name__=='__main__':
    R='/Users/chris/Documents/projects/League/schedules/'
    for n in ['3way/v18','3way/v30','4way/v24']:
        k=int(n[0])
        for f in [R+n+'.json',R+n+'_x2.json',R+n+'_oil.json',R+n+'_oil_x2.json']:
            W=load(f,k);c=cuts(W);print(f[len(R):],len(W),len(c),c)
