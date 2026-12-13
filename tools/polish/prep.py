"""Write one problem: id n L W spread0 gap0 | block id per week | round id per week | pinned per week | cells"""
import json,sys
from metrics import norm,P
def prob(s,blocks=None,pin=0,rnd=None):
    W=norm(s); v=s.get('vacant'); L=max(len(w) for w in W); n=s['slots']; B=blocks or s.get('blocks') or [len(W)]
    if len(B)>1 and B and s['kind'] in('single','x2') and max(B)<=0: B=[len(W)]
    bl=[i for i,b in enumerate(B) for _ in range(b)]; assert len(bl)==len(W)
    R=rnd or [len(W)]; rl=[i for i,b in enumerate(R) for _ in range(b)]; assert len(rl)==len(W)
    o=[s['id'],n,v or 0,L,len(W),*bl,*rl,*[int(i<pin) for i in range(len(W))]]
    for w in W:
        for l in range(L):
            c=w[l] if l<len(w) else []
            o.append(len(c))
            for g in c:
                m=g['group'] if isinstance(g,dict) else g; o+= [len(m),*m]
    return ' '.join(map(str,o))
if __name__=='__main__':
    S=json.load(open(P)); out=[]
    for s in S:
        if s['kind'] in('x2','oilx2'): continue
        rnd=None
        if s['kind'].startswith('season'): rnd=s['blocks']
        bl=s['blocks'] if s['kind'] in('oil','season2','season3') or s['id']=='3w12' else None
        if s['id'] in('4w20-even',): bl=[5,5,4,5]
        if s['id']=='4w36-even': bl=[9,9,9,8]
        out.append(prob(s,bl or [len(s['weeks'])],0,rnd))
    open('p1','w').write(f'{len(out)}\n'+'\n'.join(out)+'\n'); print(len(out))
