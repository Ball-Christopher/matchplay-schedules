"""Independent check from the weeks alone.  usage: verify.py file.json ... (library format)"""
import json,sys
from itertools import combinations
from collections import Counter
def check(f):
    d=json.load(open(f)); W=d['weeks']; n=d['players']; L=n//4; T=len(W)
    c=Counter(); g=Counter(); lane=[Counter() for _ in range(n+1)]; pos=[Counter() for _ in range(n+1)]
    met=[]; run=set(); pats=[]; start=0; gapw=[]; spread=[]; posgap=0; prev=None; same=0; walk=0; cons=0; last=set(); gapsum=0
    for t,w in enumerate(W):
        assert sorted(w)==list(range(1,n+1)),(f,t)
        at={}; now=set()
        for l in range(L):
            q=w[4*l:4*l+4]; g[tuple(sorted(q))]+=1
            for p,x in enumerate(q): lane[x][l]+=1; pos[x][p]+=1; at[x]=l
            now|=set(combinations(sorted(q),2))
        c.update(now)
        if now&run: pats.append(t-start); start=t; run=set()
        run|=now; cons+=len(now&last); last=now
        spread.append(max(c[p] for p in combinations(range(1,n+1),2))-min(c[p] for p in combinations(range(1,n+1),2)))
        G=[max(lane[x][l] for l in range(L))-min(lane[x][l] for l in range(L)) for x in range(1,n+1)]
        gapw.append(sum(v>2 for v in G)); peak=max(G) if t==0 else max(peak,max(G)); gapsum+=sum(max(0,v-2) for v in G)
        posgap=max(posgap,max(max(pos[x][p] for p in range(4))-min(pos[x][p] for p in range(4)) for x in range(1,n+1)))
        if prev: same+=sum(prev[x]==at[x] for x in at); walk+=sum(abs(prev[x]-at[x]) for x in at)
        prev=at
    pats.append(T-start)
    # lane excess in the greedy patterns
    exc=0; i=0
    for b in pats:
        for x in range(1,n+1):
            k=Counter(w.index(x)//4 for w in W[i:i+b]); exc+=sum(max(0,k[l]-(-(-b//L)))+max(0,b//L-k[l]) for l in range(L))
        i+=b
    off=sum(any(not T//L<=lane[x][l]<=-(-T//L) for l in range(L)) for x in range(1,n+1))
    return {'couples meet':sorted(set(c.values())),'peak spread':max(spread),'weeks at 2+':sum(s>=2 for s in spread),'oil patterns':len(pats),'pattern lengths':pats,'peak lane gap':peak,
     'weeks gap 3+':sum(v>0 for v in gapw),'bowler-weeks gap 3+':sum(gapw),'bowlers off season lanes':off,'repeated foursomes':sum(v-1 for v in g.values()),
     'positions season':max(pos[x][p] for x in range(1,n+1) for p in range(4))-min(pos[x][p] for x in range(1,n+1) for p in range(4)),'peak position gap':posgap,
     'same lane next week':same,'consecutive-week couples':cons,'mean walk':round(walk/(n*(T-1)),2),'pattern lane excess':exc}
if __name__=='__main__':
    R=[check(f) for f in sys.argv[1:]]
    for k in R[0]: print(f'{k:28s}',*(f'{str(r[k]):>18s}' for r in R))
