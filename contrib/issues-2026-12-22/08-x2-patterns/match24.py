"""Compare what every possible 6-week packing leaves unmet with the 13 graphs that 21 patterns would need.
Input all6.txt: one line per 6-week packing found by cliques6 (36 group masks).  Two tests, one of them without nauty."""
import json,itertools,collections,pynauty,numpy as np
from blocks import load,cuts,pr
R='/Users/chris/Documents/projects/League/schedules/'
K=set(itertools.combinations(range(1,25),2))
def cert(E):
    ad=collections.defaultdict(list)
    for a,b in E: ad[a-1].append(b-1)
    return pynauty.certificate(pynauty.Graph(24,adjacency_dict=ad))
def walks(E):
    M=np.zeros((24,24),dtype=np.int64)
    for a,b in E: M[a-1,b-1]=M[b-1,a-1]=1
    P=M@M; out=[]
    for _ in range(6): P=P@M; out.append(tuple(sorted(np.diag(P).tolist())))
    return tuple(out)                      # closed walks of length 3..8 at each bowler, sorted
C=json.load(open('cases24.json')); need=[C[i]['H'] for i in json.load(open('types24.json'))]
assert {cert(c['H']) for c in C}=={cert(H) for H in need}
nc={cert(H):i for i,H in enumerate(need)}; nw={}
for c in C: nw.setdefault(walks(c['H']),0)
got=collections.Counter(); wk=collections.Counter(); hitc=hitw=n=0
for line in open('all6.txt'):
    m=list(map(int,line.split())); assert len(m)==36
    W=[[[b+1 for b in range(24) if g>>b&1] for g in m[6*i:6*i+6]] for i in range(6)]
    assert all(sorted(x for g in w for x in g)==list(range(1,25)) for w in W)
    E=set().union(*map(pr,W)); assert len(E)==216
    H=K-E; c=cert(H); w=walks(H); n+=1; got[c]+=1; wk[w]+=1; hitc+=c in nc; hitw+=w in nw
print('six-week packings read',n,'| different leaves',len(got),'| leaves needed',len(nc))
print('matches by nauty certificate',hitc,'| matches by closed-walk counts',hitw)
ctl=[]
for f in ['4way/v24_oil.json','4way/v24_x2.json','4way/v24_oil_x2.json']:
    W=load(R+f,4); a=0
    for b in cuts(W):
        if b==6: ctl.append((f,a+1,K-set().union(*map(pr,W[a:a+6]))))
        a+=b
W7=load(R+'4way/v24.json',4)[-4:]+C[0]['A']
for d in range(7): ctl.append(('round 1 tail + A without week',d+1,K-set().union(*[pr(w) for i,w in enumerate(W7) if i!=d])))
print('controls: known 6-week packings whose leave is in the list (must be all):',sum(cert(H) in got for *_,H in ctl),'of',len(ctl),'| by walks',sum(walks(H) in wk for *_,H in ctl))
