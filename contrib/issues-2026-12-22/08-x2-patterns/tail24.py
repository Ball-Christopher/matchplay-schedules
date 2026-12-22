"""4way/v24: which weeks can follow round 1's last block without a clash, and how many at once?"""
import sys,itertools
from blocks import load,cuts,pr
R='/Users/chris/Documents/projects/League/schedules/'
def weeks_avoiding(used,v,k):
    adj={x:{y for y in range(1,v+1) if y!=x and (min(x,y),max(x,y)) not in used} for x in range(1,v+1)}
    by={x:[] for x in adj}
    ng=0
    for g in itertools.combinations(range(1,v+1),k):
        if all(b in adj[a] for a,b in itertools.combinations(g,2)):
            ng+=1; by[g[0]].append(frozenset(g))   # indexed by smallest member
    out=[]
    def rec(left,cur):
        if not left: out.append(tuple(cur));return
        for g in by[min(left)]:
            if g<=left: rec(left-g,cur+[g])
    rec(frozenset(adj),[])
    return ng,out
def most(ws):
    P=[pr(w) for w in ws]; best=[0,[]]
    def rec(c,cur):
        if len(cur)>best[0]: best[:]=[len(cur),cur]
        for j,i in enumerate(c):
            rec([z for z in c[j+1:] if not P[z]&P[i]],cur+[i])
    rec(list(range(len(ws))),[])
    return best
if __name__=='__main__':
    for f in ['4way/v24.json','4way/v24_oil.json']:
        W=load(R+f,4); c=cuts(W)
        for t in sorted({c[-1],max(1,c[-1]-2),2}):
            T=W[-t:]; used=set().union(*map(pr,T))
            ng,ws=weeks_avoiding(used,24,4)
            print(f,'tail',t,'groups free',ng,'weeks free',len(ws),flush=True)
            if len(ws)<3000: print('   most clash-free together',most(ws)[0],flush=True)
